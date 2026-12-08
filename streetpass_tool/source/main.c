/*
 * IE123 StreetPass Tool: 3DS homebrew (.3dsx) for Inazuma Eleven 1-2-3!! Endo Mamoru Densetsu
 * (title 00040000000BB800, Japanese).
 *
 * What it does to the save: Menu.sav is 24 bytes, six little-endian u32. The u32 at offset 8
 * is the "people passed" count. If it is below 45 (the highest threshold in the game's tier
 * table) this tool sets it to 48 (0x30). Nothing else is written. The game select screen then
 * raises the unlocked tiers (u32 at 12, 16, 20) itself.
 * It never writes u32 at 12/16/20 and never opens any ina*_save.dat for writing.
 *
 * Flow: probe SD and cartridge, open the save archive, require Menu.sav = 24 bytes, show the
 * six values, ask for A, back up every file to sdmc:/3ds/IE123_StreetPass_Tool/backups/<stamp>/
 * and read each back, write in place, flush, commit, read back and compare.
 * A restore menu puts a chosen backup back (only files whose size matches).
 * Every error prints "STOPPED: ..." and nothing further is written.
 *
 * Tested on Azahar (0 -> 48, then 27 popups, Menu.sav 0,0,48,9,9,8; backup, restore of Menu.sav only) and on
 * one original 3DS (installed game, unlock without backup, popups shown).
 */
#include <3ds.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdarg.h>
#include <time.h>
#include <errno.h>
#include <dirent.h>
#include <sys/stat.h>

#define TITLE_LOW    0x000BB800u
#define TITLE_HIGH   0x00040000u
#define MENU_FILE    "Menu.sav"
#define MENU_SIZE    24u
#define W2_OFF       8u          /* people passed count */
#define W2_NEW       0x30u       /* 48 */
#define W2_ENOUGH    45u         /* highest threshold in the tier table */
#define MAX_FILES    32
#define MAX_FILE     (1024u * 1024u)
#define MAX_BK       256
#define ROOT         "sdmc:/3ds/IE123_StreetPass_Tool"
#define BACKUPS      ROOT "/backups"
#define DONE_MARK    ".done"

static PrintConsole g_top, g_bot;
static FS_Archive g_arc;
static int g_arc_open;

typedef struct { char name[64]; u32 size; } Entry;
static Entry g_entries[MAX_FILES];
static int g_nentries;

static char g_bk[MAX_BK][24];
static int g_nbk;

/* ---------- screen helpers ---------- */

static void fail(const char *msg, u32 code)
{
    consoleSelect(&g_top);
    if (code) printf("\nSTOPPED: %s (code 0x%08lX)\n", msg, (unsigned long)code);
    else      printf("\nSTOPPED: %s\n", msg);
    printf("Nothing more was written to your save.\n");
}

static void prompt(const char *fmt, ...)
{
    va_list ap;
    consoleSelect(&g_bot);
    consoleClear();
    va_start(ap, fmt); vprintf(fmt, ap); va_end(ap);
    consoleSelect(&g_top);
}

/* returns the first key of mask that goes down; 0 if the app is asked to close */
static u32 wait_key(u32 mask)
{
    while (aptMainLoop()) {
        hidScanInput();
        u32 d = hidKeysDown() & mask;
        if (d) {
            for (u32 b = 1; b; b <<= 1) if (d & b) return b;
        }
        gfxFlushBuffers(); gfxSwapBuffers(); gspWaitForVBlank();
    }
    return 0;
}

/* ---------- file helpers ---------- */

static Result open_archive(FS_MediaType media, FS_Archive *out)
{
    u32 path[3] = { media, TITLE_LOW, TITLE_HIGH };
    return FSUSER_OpenArchive(out, ARCHIVE_USER_SAVEDATA, (FS_Path){ PATH_BINARY, 12, path });
}

static int probe(FS_MediaType media)
{
    FS_Archive a;
    if (R_FAILED(open_archive(media, &a))) return 0;
    FSUSER_CloseArchive(a);
    return 1;
}

static Result save_read(const char *name, u8 *buf, u32 want)
{
    Handle h; u32 got = 0; char p[80];
    snprintf(p, sizeof p, "/%s", name);
    Result r = FSUSER_OpenFile(&h, g_arc, fsMakePath(PATH_ASCII, p), FS_OPEN_READ, 0);
    if (R_FAILED(r)) return r;
    r = want ? FSFILE_Read(h, &got, 0, buf, want) : 0;
    FSFILE_Close(h);
    if (R_SUCCEEDED(r) && got != want) r = MAKERESULT(RL_PERMANENT, RS_INVALIDSTATE, RM_APPLICATION, RD_OUT_OF_RANGE);
    return r;
}

/* write len bytes at off into an existing save file (never extends: callers pass off+len <= size) */
static Result save_write(const char *name, u32 off, const u8 *buf, u32 len)
{
    Handle h; u32 put = 0; char p[80];
    snprintf(p, sizeof p, "/%s", name);
    Result r = FSUSER_OpenFile(&h, g_arc, fsMakePath(PATH_ASCII, p), FS_OPEN_READ | FS_OPEN_WRITE, 0);
    if (R_FAILED(r)) return r;
    r = FSFILE_Write(h, &put, off, buf, len, FS_WRITE_FLUSH);
    if (R_SUCCEEDED(r) && put != len) r = MAKERESULT(RL_PERMANENT, RS_INVALIDSTATE, RM_APPLICATION, RD_OUT_OF_RANGE);
    if (R_SUCCEEDED(r)) r = FSFILE_Flush(h);
    FSFILE_Close(h);
    return r;
}

static Result commit(void)
{
    return FSUSER_ControlArchive(g_arc, ARCHIVE_ACTION_COMMIT_SAVE_DATA, NULL, 0, NULL, 0);
}

static int sd_read(const char *path, u8 *buf, u32 size)
{
    FILE *f = fopen(path, "rb");
    if (!f) return -1;
    size_t n = size ? fread(buf, 1, size, f) : 0;
    fclose(f);
    return n == size ? 0 : -1;
}

static int sd_write(const char *path, const u8 *buf, u32 size)
{
    FILE *f = fopen(path, "wb");
    if (!f) return -1;
    size_t n = size ? fwrite(buf, 1, size, f) : 0;
    if (fflush(f) != 0) n = (size_t)-1;
    fclose(f);
    return n == size ? 0 : -1;
}

static int mk(const char *p) { return (mkdir(p, 0777) == 0 || errno == EEXIST) ? 0 : -1; }

static const Entry *find_entry(const char *name)
{
    for (int i = 0; i < g_nentries; i++)
        if (!strcmp(g_entries[i].name, name)) return &g_entries[i];
    return NULL;
}

static int plain_name(const char *n)
{
    size_t len = strlen(n);
    if (len == 0 || len > 60) return 0;
    for (size_t i = 0; i < len; i++) {
        unsigned char c = (unsigned char)n[i];
        if (c < 0x21 || c > 0x7E || c == '/' || c == '\\' || c == ':') return 0;
    }
    return 1;
}

static int list_files(void)
{
    Handle d; u32 n = 0;
    static FS_DirectoryEntry e[MAX_FILES];
    Result r = FSUSER_OpenDirectory(&d, g_arc, fsMakePath(PATH_ASCII, "/"));
    if (R_FAILED(r)) { fail("cannot list the save archive", r); return -1; }
    r = FSDIR_Read(d, &n, MAX_FILES, e);
    FSDIR_Close(d);
    if (R_FAILED(r)) { fail("cannot read the save directory", r); return -1; }
    if (n >= MAX_FILES) { fail("the save has more files than expected", 0); return -1; }
    g_nentries = 0;
    for (u32 i = 0; i < n; i++) {
        char nm[64]; int j = 0;
        if (e[i].attributes & FS_ATTRIBUTE_DIRECTORY) { fail("the save has a sub-directory; this tool only handles flat saves", 0); return -1; }
        for (; j < 62 && e[i].name[j]; j++) {
            if (e[i].name[j] > 0x7E) { fail("non-ASCII file name in the save", 0); return -1; }
            nm[j] = (char)e[i].name[j];
        }
        nm[j] = 0;
        if (!plain_name(nm)) { fail("unexpected file name in the save", 0); return -1; }
        if (e[i].fileSize > MAX_FILE) { fail("a save file is larger than expected", 0); return -1; }
        snprintf(g_entries[g_nentries].name, sizeof g_entries[0].name, "%s", nm);
        g_entries[g_nentries].size = (u32)e[i].fileSize;
        g_nentries++;
    }
    return 0;
}

/* copy every save file to a new backup folder, read each back from the SD card and compare */
static int backup_all(char *outdir, size_t outsz)
{
    time_t t = time(NULL); struct tm *tm = localtime(&t);
    char stamp[32];
    if (!tm) { fail("cannot read the clock for the backup folder name", 0); return -1; }
    strftime(stamp, sizeof stamp, "%Y%m%d_%H%M%S", tm);
    if (mk("sdmc:/3ds") || mk(ROOT) || mk(BACKUPS)) { fail("cannot create the backup folder on the SD card", 0); return -1; }
    snprintf(outdir, outsz, BACKUPS "/%s", stamp);
    if (mkdir(outdir, 0777) != 0) { fail("backup folder exists or cannot be made; not overwriting", (u32)errno); return -1; }

    for (int i = 0; i < g_nentries; i++) {
        u32 sz = g_entries[i].size;
        u8 *a = malloc(sz ? sz : 1), *b = malloc(sz ? sz : 1);
        char dst[320];
        snprintf(dst, sizeof dst, "%s/%s", outdir, g_entries[i].name);
        if (!a || !b) { free(a); free(b); fail("out of memory", 0); return -1; }
        Result r = save_read(g_entries[i].name, a, sz);
        if (R_FAILED(r)) { free(a); free(b); fail("cannot read a save file for the backup", r); return -1; }
        if (sd_write(dst, a, sz)) { free(a); free(b); fail("cannot write the backup file", 0); return -1; }
        if (sd_read(dst, b, sz) || memcmp(a, b, sz)) { free(a); free(b); fail("backup read-back differs", 0); return -1; }
        printf("  backed up %s\n", g_entries[i].name);
        free(a); free(b);
    }
    /* marker written last: the restore list only shows folders that have it */
    {
        char m[320];
        snprintf(m, sizeof m, "%s/" DONE_MARK, outdir);
        if (sd_write(m, (const u8 *)"ok", 2)) { fail("cannot write the backup completion marker", 0); return -1; }
    }
    return 0;
}

/* after a write: every save file except `skip` must still equal its backup */
static int verify_others(const char *dir, const char *skip)
{
    for (int i = 0; i < g_nentries; i++) {
        if (skip && !strcmp(g_entries[i].name, skip)) continue;
        u32 sz = g_entries[i].size;
        u8 *a = malloc(sz ? sz : 1), *b = malloc(sz ? sz : 1);
        char p[320];
        snprintf(p, sizeof p, "%s/%s", dir, g_entries[i].name);
        if (!a || !b) { free(a); free(b); fail("out of memory", 0); return -1; }
        Result r = save_read(g_entries[i].name, a, sz);
        if (R_FAILED(r) || sd_read(p, b, sz) || memcmp(a, b, sz)) {
            free(a); free(b);
            fail("a file that should be untouched differs from its backup", r);
            return -1;
        }
        free(a); free(b);
    }
    return 0;
}

static u32 rd32(const u8 *p) { u32 v; memcpy(&v, p, 4); return v; }

static void show_words(const u8 *m)
{
    printf("  People passed on StreetPass: %lu\n", (unsigned long)rd32(m + 8));
    printf("  Unlock levels reached:\n");
    printf("    Inazuma Eleven     %lu of 9\n", (unsigned long)rd32(m + 12));
    printf("    Inazuma Eleven 2   %lu of 9\n", (unsigned long)rd32(m + 16));
    printf("    Inazuma Eleven 3   %lu of 8\n", (unsigned long)rd32(m + 20));
}

/* ---------- screens ---------- */

static int explain(void)
{
    consoleSelect(&g_top);
    consoleClear();
    printf("IE123 StreetPass Tool\n");
    printf("for Inazuma Eleven 1-2-3!! (3DS)\n\n");
    printf("Some players in all three games are only\n");
    printf("unlocked by passing people on StreetPass.\n");
    printf("This tool unlocks all of them, so you can\n");
    printf("scout them (Search by Name too) without\n");
    printf("StreetPass. It backs up your save first\n");
    printf("unless you choose not to.\n\n");
    printf("Steps\n");
    printf("1. Close the game fully (HOME, then Close).\n");
    printf("2. Press A here, then Y to unlock.\n");
    printf("3. Exit this app and start the game.\n");
    printf("4. On the screen where you pick a game, a\n");
    printf("   \"Congratulations!\" message pops up again\n");
    printf("   and again (27 times on a new save).\n");
    printf("   Press A on each one until they stop.\n\n");
    printf("Each message names a chapter: those players\n");
    printf("turn up from that chapter on.\n");
    prompt("A = continue\nSTART = exit");
    return wait_key(KEY_A | KEY_START) == KEY_A;
}

static int cmp_desc(const void *a, const void *b) { return strcmp((const char *)b, (const char *)a); }

static int load_backups(void)
{
    DIR *d = opendir(BACKUPS);
    g_nbk = 0;
    if (!d) return -1;
    struct dirent *e;
    while ((e = readdir(d)) != NULL && g_nbk < MAX_BK) {
        if (e->d_name[0] == '.') continue;
        if (strlen(e->d_name) >= sizeof g_bk[0] || !plain_name(e->d_name)) continue;
        char p[320]; struct stat st;
        snprintf(p, sizeof p, BACKUPS "/%s", e->d_name);
        if (stat(p, &st) != 0 || !S_ISDIR(st.st_mode)) continue;
        snprintf(p, sizeof p, BACKUPS "/%s/" DONE_MARK, e->d_name);
        if (stat(p, &st) != 0) continue; /* incomplete backup */
        snprintf(g_bk[g_nbk++], sizeof g_bk[0], "%s", e->d_name);
    }
    closedir(d);
    qsort(g_bk, (size_t)g_nbk, sizeof g_bk[0], cmp_desc);
    return 0;
}

/* returns index into g_bk, or -1 on cancel */
static int choose_backup(void)
{
    int cur = 0, top = 0;
    const int rows = 20;
    prompt("Up/Down = move\nA = choose this backup\nB = cancel");
    for (;;) {
        consoleClear();
        printf("Backups (newest first), %d found\n\n", g_nbk);
        if (cur < top) top = cur;
        if (cur >= top + rows) top = cur - rows + 1;
        for (int i = top; i < g_nbk && i < top + rows; i++)
            printf("%c %s\n", i == cur ? '>' : ' ', g_bk[i]);
        u32 k = wait_key(KEY_A | KEY_B | KEY_DUP | KEY_DDOWN | KEY_START);
        if (k == KEY_DUP && cur > 0) cur--;
        else if (k == KEY_DDOWN && cur < g_nbk - 1) cur++;
        else if (k == KEY_A) return cur;
        else if (k == KEY_B || k == KEY_START || k == 0) return -1;
    }
}

/* ---------- actions ---------- */

static int do_patch(void)
{
    u8 menu[MENU_SIZE], after[MENU_SIZE];
    consoleSelect(&g_top);
    consoleClear();

    const Entry *me = find_entry(MENU_FILE);
    if (!me) { fail("Menu.sav not found in the save", 0); return -1; }
    if (me->size != MENU_SIZE) { fail("Menu.sav is not 24 bytes", 0); return -1; }
    Result r = save_read(MENU_FILE, menu, MENU_SIZE);
    if (R_FAILED(r)) { fail("cannot read Menu.sav", r); return -1; }
    printf("Your save right now:\n");
    show_words(menu);

    u32 w2 = rd32(menu + W2_OFF);
    int full = rd32(menu + 12) == 9 && rd32(menu + 16) == 9 && rd32(menu + 20) == 8;
    if (full) printf("\nEverything is already unlocked.\n");
    if (w2 >= W2_ENOUGH) {
        printf("\nYou have already passed enough people (%lu).\n", (unsigned long)w2);
        if (!full) printf("Start the game and go to the screen where\nyou pick a game to get the unlocks.\n");
        printf("Your save was not changed.\n");
        return 0;
    }
    if (full) { printf("Nothing to do. Your save was not changed.\n"); return 0; }

    printf("\nThis sets people passed to %u (45 unlocks\neverything). A backs up your save first.\nY skips the backup: nothing to put back later.\n", W2_NEW);
    prompt("Is the game closed?\nA = yes, back up and unlock\nY = yes, unlock without a backup\nB = cancel");
    u32 key = wait_key(KEY_A | KEY_Y | KEY_B);
    if (key != KEY_A && key != KEY_Y) { printf("Cancelled. Your save was not changed.\n"); return 0; }
    int with_backup = (key == KEY_A);

    char dir[320];
    dir[0] = 0;
    printf("\n");
    if (with_backup && backup_all(dir, sizeof dir)) return -1;

    u8 want[MENU_SIZE];
    memcpy(want, menu, MENU_SIZE);
    u32 nv = W2_NEW; memcpy(want + W2_OFF, &nv, 4);

    r = save_write(MENU_FILE, W2_OFF, (const u8 *)&nv, 4);
    if (R_FAILED(r)) { fail("write failed; restore from the backup if the game misbehaves", r); return -1; }
    r = commit();
    if (R_FAILED(r)) { fail("commit failed; the change may not be saved", r); return -1; }
    r = save_read(MENU_FILE, after, MENU_SIZE);
    if (R_FAILED(r)) { fail("cannot read back Menu.sav", r); return -1; }
    if (memcmp(after, want, MENU_SIZE)) { fail("read-back differs from what was intended; restore from the backup", 0); return -1; }
    if (with_backup && verify_others(dir, MENU_FILE)) return -1;

    consoleClear();
    printf("Done! Your save now:\n");
    show_words(after);
    printf("\nThe unlock levels go up when the game shows\nthe Congratulations messages.\n\n");
    printf("Next: press START to exit, start the game and\npress A on each Congratulations message.\n\n");
    if (with_backup) printf("Backup of your old save, if you need it, on\nthe SD card in 3ds/IE123_StreetPass_Tool/backups/\nfolder %s\n", strrchr(dir, '/') + 1);
    else             printf("No backup was made, as you chose.\n");
    return 0;
}

typedef struct { char name[64]; u32 size; int state; } Plan; /* state 0 ok, 1 size differs, 2 not in save */

static int do_restore(void)
{
    consoleSelect(&g_top);
    consoleClear();
    if (load_backups() || g_nbk == 0) { fail("no backups found in " BACKUPS, 0); return -1; }
    int sel = choose_backup();
    consoleSelect(&g_top);
    consoleClear();
    if (sel < 0) { printf("Cancelled. Nothing written.\n"); return 0; }

    char dir[320];
    snprintf(dir, sizeof dir, BACKUPS "/%s", g_bk[sel]);
    printf("Backup: %s\n\n", g_bk[sel]);

    static Plan plan[MAX_FILES];
    int np = 0, nok = 0, menu_ok = 0;
    DIR *d = opendir(dir);
    if (!d) { fail("cannot open the backup folder", (u32)errno); return -1; }
    struct dirent *e;
    while ((e = readdir(d)) != NULL) {
        if (e->d_name[0] == '.') continue;
        char p[320]; struct stat st;
        if (np >= MAX_FILES || !plain_name(e->d_name)) { closedir(d); fail("unexpected file in the backup folder", 0); return -1; }
        snprintf(p, sizeof p, "%s/%s", dir, e->d_name);
        if (stat(p, &st) != 0 || !S_ISREG(st.st_mode) || (u32)st.st_size > MAX_FILE) { closedir(d); fail("unexpected entry in the backup folder", 0); return -1; }
        snprintf(plan[np].name, sizeof plan[np].name, "%.60s", e->d_name);
        plan[np].size = (u32)st.st_size;
        const Entry *se = find_entry(e->d_name);
        plan[np].state = !se ? 2 : (se->size == plan[np].size ? 0 : 1);
        if (plan[np].state == 0) { nok++; if (!strcmp(e->d_name, MENU_FILE)) menu_ok = 1; }
        np++;
    }
    closedir(d);

    for (int i = 0; i < np; i++)
        printf("  %-18s %7lu  %s\n", plan[i].name, (unsigned long)plan[i].size,
               plan[i].state == 0 ? "ok" : plan[i].state == 1 ? "skipped (size differs)" : "skipped (not in save)");
    if (nok == 0) { fail("no file in this backup matches the save by name and size", 0); return -1; }

    printf("\nA puts every file back: game progress saved\nsince this backup is lost. Y puts back only the\nStreetPass count (Menu.sav) and keeps progress.\nYour save as it is now is backed up first.\n");
    if (menu_ok) prompt("Is the game closed?\nA = put all files back\nY = put back the count only\nB = cancel");
    else         prompt("Is the game closed?\nA = put all files back\nB = cancel");
    u32 k = wait_key(KEY_A | KEY_B | (menu_ok ? KEY_Y : 0));
    if (k != KEY_A && k != KEY_Y) { printf("Cancelled. Nothing written.\n"); return 0; }
    int only_menu = (k == KEY_Y);

    char pre[320];
    consoleClear();
    printf("Backing up the current save first:\n");
    if (backup_all(pre, sizeof pre)) return -1;
    printf("Pre-restore backup: %s\n\n", strrchr(pre, '/') + 1);

    int wrote = 0;
    for (int i = 0; i < np; i++) {
        if (plan[i].state != 0) continue;
        if (only_menu && strcmp(plan[i].name, MENU_FILE)) continue;
        u32 sz = plan[i].size;
        u8 *a = malloc(sz ? sz : 1), *b = malloc(sz ? sz : 1);
        char p[320];
        snprintf(p, sizeof p, "%s/%s", dir, plan[i].name);
        if (!a || !b) { free(a); free(b); fail("out of memory", 0); return -1; }
        if (sd_read(p, a, sz)) { free(a); free(b); fail("cannot read a backup file", 0); return -1; }
        Result r = save_read(plan[i].name, b, sz);
        if (R_FAILED(r)) { free(a); free(b); fail("cannot read the current save file", r); return -1; }
        if (!memcmp(a, b, sz)) { printf("  %-18s already identical, not written\n", plan[i].name); free(a); free(b); continue; }
        r = save_write(plan[i].name, 0, a, sz);
        free(a); free(b);
        if (R_FAILED(r)) { fail("write failed; the pre-restore backup holds the earlier state", r); return -1; }
        printf("  %-18s restored\n", plan[i].name);
        wrote++;
    }
    if (wrote) {
        Result r = commit();
        if (R_FAILED(r)) { fail("commit failed; the restore may not be saved", r); return -1; }
    }
    for (int i = 0; i < np; i++) {
        if (plan[i].state != 0) continue;
        if (only_menu && strcmp(plan[i].name, MENU_FILE)) continue;
        u32 sz = plan[i].size;
        u8 *a = malloc(sz ? sz : 1), *b = malloc(sz ? sz : 1);
        char p[320];
        snprintf(p, sizeof p, "%s/%s", dir, plan[i].name);
        if (!a || !b) { free(a); free(b); fail("out of memory", 0); return -1; }
        Result r = save_read(plan[i].name, b, sz);
        if (R_FAILED(r) || sd_read(p, a, sz) || memcmp(a, b, sz)) {
            free(a); free(b);
            fail("read-back after the restore differs from the backup", r);
            return -1;
        }
        free(a); free(b);
    }
    printf("\nDone. %d file(s) written, all matching files verified.\n", wrote);
    return 0;
}

int main(void)
{
    gfxInitDefault();
    consoleInit(GFX_TOP, &g_top);
    consoleInit(GFX_BOTTOM, &g_bot);
    consoleSelect(&g_top);
    fsInit();

    if (!explain()) goto done;
    consoleSelect(&g_top);
    consoleClear();

    int has_sd = probe(MEDIATYPE_SD), has_card = probe(MEDIATYPE_GAME_CARD);
    if (!has_sd && !has_card) { fail("no save found for the game. Start the game once and save, or insert the cartridge", 0); goto done; }
    FS_MediaType media = MEDIATYPE_SD;
    if (has_sd && has_card) {
        prompt("You have two saves.\nA = the installed (digital) game\nB = the cartridge");
        media = wait_key(KEY_A | KEY_B) == KEY_A ? MEDIATYPE_SD : MEDIATYPE_GAME_CARD;
    } else if (has_card) media = MEDIATYPE_GAME_CARD;
    printf("Found your save (%s).\n", media == MEDIATYPE_SD ? "installed game" : "cartridge");

    Result r = open_archive(media, &g_arc);
    if (R_FAILED(r)) { fail("cannot open the save archive", r); goto done; }
    g_arc_open = 1;
    if (list_files()) goto done;

    {
        const Entry *me = find_entry(MENU_FILE);
        if (!me) { fail("Menu.sav not found in the save", 0); goto done; }
        if (me->size != MENU_SIZE) { fail("Menu.sav is not 24 bytes", 0); goto done; }
    }

    prompt("Y = unlock\nX = put a backup back\nSTART = exit");
    u32 k = wait_key(KEY_Y | KEY_X | KEY_START);
    if (k == KEY_Y) do_patch();
    else if (k == KEY_X) do_restore();

done:
    if (g_arc_open) FSUSER_CloseArchive(g_arc);
    prompt("Press START to exit.");
    while (aptMainLoop()) {
        hidScanInput();
        if (hidKeysDown() & KEY_START) break;
        gfxFlushBuffers(); gfxSwapBuffers(); gspWaitForVBlank();
    }
    fsExit();
    gfxExit();
    return 0;
}
