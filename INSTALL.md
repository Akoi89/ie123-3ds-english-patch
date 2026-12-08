# Install guide

Full walkthroughs for the three routes. The short version, with the file names to download, is on the [front page](README.md). Sizes and SHA-256 hashes are on the [hashes page](HASHES.md). If something goes wrong, see [Troubleshooting](TROUBLESHOOTING.md).

## Before you start

This part is for Route 1 only, where you patch your own dump. Routes 2 and 3 need no dump and no decrypting.

The Route 1 patch is built against one specific file: an **encrypted** dump made with GodMode9, then **decrypted on your PC** with Batch CIA 3DS Decryptor. That's the only way that gives the right bytes.

- In GodMode9, build the CIA with **Build CIA (legit)**. Don't pick Build CIA (standard), because that one decrypts while it builds.
- GodMode9's own decrypt or trim gives you a file of exactly the right size with different bytes. The patch then fails with "target window checksum mismatch", and running the PC decryptor on that file afterwards doesn't fix it.
- A matching file size proves nothing. Only the hash of the encrypted dump does.

### Which game version you need

- The eShop version only. Cartridge dumps aren't supported in this build, on any route.
- Base game: **v2.5.0**, title ID 00040000000BB800. The encrypted CIA hash on the [hashes page](HASHES.md) is that version.
- Update: the **v1.4.0** update.
- Route 1 needs your own dumps of both, so the version matters most there. Routes 2 and 3 need no dump and no decrypting, but I only tried them on the same versions: Route 2 on base v2.5.0 with the v1.4.0 update installed, Route 3 on base v2.5.0 with the v1.4.0 update installed.
- Routes 2 and 3 need the v1.4.0 update installed. Anything other than v2.5.0 and v1.4.0 is untested.
- A different version is a different file. Route 1's patch tool refuses it with "target window checksum mismatch" and nothing usable comes out.

## Route 1: patch your dump (xdelta)

You patch your own dump on the PC, then play the result in Azahar or install it on a 3DS.

### What you need

- A Japanese 3DS with custom firmware and the eShop version of the game installed, to dump it, or your own dump from one.
- Your own encrypted dumps of the base game (v2.5.0) and of the v1.4.0 update.
- GodMode9 on the console. Batch CIA 3DS Decryptor and xdelta3 on the PC. xdelta3 is on its [official releases page](https://github.com/jmacd/xdelta/releases): on Windows get `xdelta3-3.2.2-windows-x86_64.zip` (I used 3.2.0, and any 3.x should work). It runs from a terminal, so unzip it and run the commands below from that folder.
- Room on the PC: about 6 GB for one base patch run (source, patch and output together), plus the original dump if you keep it.
- Somewhere to play it: the Azahar emulator, or a 3DS (see Installing on a 3DS console, below).

### Choose your patch

There are two variants. **English voices is the default.** The Japanese-voice variant keeps the original voices, the original credits song and the original credits length.

| Variant | Base game patch | Update patch |
|---|---|---|
| English voices (default) | IE123_EN_base.xdelta | IE123_EN_update.xdelta |
| Japanese voices | IE123_EN_base_jpvoices.xdelta | IE123_EN_update_jpvoices.xdelta |

- Use the update patch that matches your base patch. English base with English update, Japanese base with Japanese update.
- The English HOME Manual is inside the base game patch. There's no separate manual file.
- Build 2.1 changed only the update patches: in builds 1 and 2 a real 3DS skipped the patched update and ran the patched base on its own. If you already made your patched base from build 2, you don't need to redo it: apply the new update patch to your original v1.4.0 update dump.

### Apply the patch

1. On the console, dump the base game and the v1.4.0 update with GodMode9 as **encrypted CIAs** (Build CIA (legit)). Copy them to the PC.
2. Check the encrypted base CIA's size and SHA-256 against the [hashes page](HASHES.md). If both match, you're set. If only the hash differs, it may just be the ticket part of the dump, which can differ between consoles; carry on, because the patch tool refuses a wrong file and the output hash in step 6 is the real check.
3. Put the base CIA in the Batch CIA 3DS Decryptor folder and run `Batch CIA 3DS Decryptor.bat`. It writes `<name>-decrypted.cci`, 1,914,769,408 bytes. You can skip decrypting the update: its patch works on the encrypted dump straight from GodMode9 (if you decrypt it anyway, it comes out as `<name> (Patch)-decrypted.cia`, 9,855,936 bytes, and that works too).
4. Apply the base patch:

   ```
   xdelta3.exe -d -s <decrypted base .cci> IE123_EN_base.xdelta <output .cci>
   ```

5. Apply the update patch the same way, to the update CIA:

   ```
   xdelta3.exe -d -s <update .cia> IE123_EN_update.xdelta <output .cia>
   ```

   For the Japanese-voice variant, use IE123_EN_base_jpvoices.xdelta and IE123_EN_update_jpvoices.xdelta instead.

6. Check each output's size and SHA-256 against the [hashes page](HASHES.md).
7. In Azahar, install the patched update `.cia` (File, Install CIA), then open the patched `.cci`. For a 3DS, see the next section.

### Installing on a 3DS console

This route hasn't been tried on a real 3DS with build 2.1 yet. One tester installed it with build 2, but the console skipped the update then (see the build 2.1 note above). I checked every file it makes on the PC, so please tell me how it goes.

You need a 3DS with Luma3DS and FBI (the usual 3ds.hacks.guide setup), and about 8 GB free on the PC for this part. The patched game won't run without Luma3DS.

A 3DS can't install the patched base `.cci`, so it gets turned into a `.cia` first, with two tools that are already in your Batch CIA 3DS Decryptor folder:

1. Copy the patched `.cci` into the Batch CIA 3DS Decryptor folder (the one with `decrypt.exe` and `makerom.exe`) and rename it to `ie123.cci`.
2. Open a Command Prompt in that folder (click the folder's address bar, type `cmd`, press Enter) and run:

   ```
   echo | .\decrypt.exe ie123.cci
   ```

   This doesn't change the file. It splits it into `ie123.Main.ncch` and `ie123.Manual.ncch`.
3. In the same window run:

   ```
   .\makerom.exe -f cia -ignoresign -target p -ver 2128 -o ie123-installable.cia -i ie123.Main.ncch:0:0 -i ie123.Manual.ncch:1:1
   ```

   Two "Failed to sign header" warnings are normal. You should get `ie123-installable.cia`, about 2.6 GB. Its hash is different every time you build it, even from the same files, because makerom puts a random ID in it, so there's no hash to check here; the `.cci` hash in step 6 above is the last check.
4. Delete `ie123.Main.ncch` and `ie123.Manual.ncch`.
5. The patched update is already a `.cia`, so it needs nothing.
6. Copy both `.cia` files to the SD card, for example into a folder called `cia`.
7. If the Japanese game is already installed, back up its save with Checkpoint now. FBI deletes the installed game before it installs the new one, and that can remove your save.
8. Open FBI, go to that folder, pick the base game `.cia` and choose "Install CIA". When it's done, do the same with the update `.cia`. Base first, then the update. You don't need to remove the Japanese game yourself; FBI replaces it.
9. If you backed up a save in step 7, restore it with Checkpoint before you start the game.

## Route 2: install-over update CIA

One update file carries the patched game files and has a newer version number (v1.5.0) than the v1.4.0 update, so it installs over your Japanese game the way an update does. In Azahar you install it with Install CIA; on a 3DS you install it with FBI. You don't need a dump of the base game, and nothing gets decrypted or patched on a PC.

### What you need

- The Japanese game already installed, base v2.5.0 and the v1.4.0 update (the eShop version, same as Route 1). The base game has to be installed as a title, not just sitting as a file. To check on a 3DS, open FBI, go to Titles (not SD) and find the game. Highlight each of its entries and read the Title ID and Version on the top screen. The base game is 00040000000BB800. The update is 0004000E000BB800 and should say 1088 (1.4.0). If there's no update entry, or its version is lower, install Nintendo's v1.4.0 update first.
- On a 3DS: Luma3DS (the usual 3ds.hacks.guide setup) and FBI. The file isn't signed by Nintendo, so a console without custom firmware won't install it.
- In Azahar: the Install CIA command.
- About 2.7 GB free on the SD card (or the Azahar drive). The `.cia` itself is 2.64 GB.
- Something that opens `.7z` files: 7-Zip, or File Explorer on Windows 11. GitHub doesn't take files over 2 GB, so the `.cia` comes packed in a `.7z` of about 1.9 GB. Unpacking it needs about 2.7 GB more on the PC.
- One download, depending on the voices you want. Each `.7z` holds one `.cia`: `IE123_EN_update_v1.5.0.7z` (English voices, the default) or `IE123_EN_update_v1.5.0_jpvoices.7z` (Japanese voices). Their sizes and SHA-256 hashes, and those of the `.cia` inside each, are on the [hashes page](HASHES.md).

Both are the same update (title 0004000E000BB800, version 1.5.0). The text, menus and pictures are the same in both. Only the voice and music files differ.

Build 2.1: the update in builds 1 and 2 carried a revision number that a real 3DS didn't accept, so the console skipped it and ran the Japanese game. Azahar doesn't check this, so my tests missed it. Build 2.1 raises that number. If you installed build 1 or 2, install the new `.cia` over the old one.

### Install it

1. Unpack the `.7z` on your PC. FBI can't install the `.7z` itself, or a download link to it. Check the `.cia`'s size and SHA-256 against the hashes page (the PowerShell commands are on the [hashes page](HASHES.md#checking-a-file-in-windows-powershell)).
2. If you have any Luma `code.ips` or game-patching folder for this game on the SD card (from Route 3 or an older test), remove it first. It would change the same files.
3. If you're on a console, back up your save with Checkpoint first. It's a precaution: I tried this on Azahar and on one original 3DS (installed there with Custom Install, not FBI), and I haven't seen how FBI treats the save.
4. Azahar: File, Install CIA, and pick the file. 3DS: copy it to the SD card (a folder called `cia` works), open FBI, find it and choose "Install CIA". Install it as an update, over the game you already have. You don't need to remove anything yourself.
5. Start the game from the normal game icon. There's no new icon for the update.

### How to tell it worked

The title screens are in English: New Game, Continue, and Multiplayer (Connect in Inazuma Eleven 3). In the games I tried (Inazuma Eleven 1 and 2, and Team Ogre Attacks) the field screens, the menus and the Items popup in Inazuma Eleven 2 ("Special Moves" fits inside its box) all showed English. The game select screen comes first and says `Test  2` in the bottom right corner with this build. If it still says Ver.1.1, the console is running the Japanese game and the update isn't in use. On a 3DS, highlight the update entry in FBI's Titles (Title ID 0004000E000BB800): its version on the top screen should say 1104 (1.5.0). If you still see はじめから / つづきから, or there's no update entry, or it still says 1088 (1.4.0), the patch didn't apply: tell me on the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues) which route you used, which device (for example New 3DS, Old 3DS, 2DS or Azahar), and what FBI or Azahar said at the end of the install.

### Going back

The update only adds to the Japanese game, and the game's save belongs to the base title, not to the update. To go back, install your own v1.4.0 update `.cia` over it. When I put v1.4.0 back in Azahar the game was Japanese again, with the same save. I haven't tried going back with FBI on a real 3DS, and I haven't tried switching between the English-voice and Japanese-voice files by installing one over the other, so if you want to change voices later, tell me how it went.

### What I checked and what I didn't

Checked in Azahar, for both the English-voice and the Japanese-voice file: the file's contents against the build, all three games booting to English (Inazuma Eleven 1 and 2, and the Ogre game), the Task line and Items popup in Inazuma Eleven 2 showing whole, and the saves staying the same after each boot. One note: after I booted the Ogre game from the Azahar game-select screen, the select screen's own file (`Menu.sav`) had changed, because it remembers which game you picked last. The Ogre save itself was the same.

Checked on a real 3DS (my own original 3DS, the English-voices file of build 2.1): the game select in English with `Test  2`, the Inazuma Eleven 1 title screen and save-slot screen in English, and Inazuma Eleven 1 as far as the clubroom with English text and English voices. Nothing further was tried there.

Not checked: the Japanese-voice file, Inazuma Eleven 2 and 3 and anything later in Inazuma Eleven 1 on a real 3DS, installing it through Azahar's Install CIA menu (I put the files into Azahar's folders directly when testing), a cartridge copy, and, on Azahar, listening to the voices and the title music (I only had the screen there). Whether HOME shows the English extra-data icon after this install is also unchecked.

## Route 3: Luma pack

Luma3DS can load replacement game files from the SD card in place of the ones inside the game (Luma calls this game patching). This pack is a folder of those files. You copy it to the SD card and Luma3DS uses it when the game starts. Nothing is installed and your game isn't modified.

**For now this route is for Azahar only.** On a real 3DS it crashes, for example when you start a new Inazuma Eleven 1 game: Luma writes its own file-redirect code into the same spare space in the game code that my code patch uses. I haven't fixed it in build 2.1. An old Route 3 folder left on the SD card crashes Routes 1 and 2 the same way, so delete it before you switch.

### What you need

- A 3DS with Luma3DS and the Japanese game (base v2.5.0, the eShop version) installed, with the v1.4.0 update.
- About 2.4 GB free on the SD card for English voices, 2.0 GB for Japanese voices (the unzipped sizes are in the table).
- One choice to make: the voices.

| Voices | Pack | Files | Unzipped size (bytes) |
|---|---|---:|---:|
| English (default) | IE123_EN_luma_with_update.zip | 1,233 | 2,436,140,748 |
| Japanese | IE123_EN_luma_with_update_jpvoices.zip | 8 | 2,021,708,412 |

The pack is built for the game code in the v1.4.0 update, so it won't work properly without the update. To check on a 3DS, open FBI, go to Titles (not SD), find the game and highlight each of its entries. One should show Title ID 0004000E000BB800 and Version 1088 (1.4.0) on the top screen. If there's no update entry, or its version is lower, install Nintendo's v1.4.0 update first. The English pack has far more files because the English voices are loose sound files; the Japanese pack keeps the voices that are already in your game. The zip sizes and hashes are on the [hashes page](HASHES.md).

### Install it

1. Check the zip's size and SHA-256 against the [hashes page](HASHES.md).
2. Don't use this together with Route 2. If you installed the Route 2 update, don't add this pack, and if you want Route 2 later, remove this pack first.
3. Unzip the pack onto the SD card, so the files end up in `SD:\luma\titles\00040000000BB800\` (a `code.ips` file and a `romfs` folder inside). Merge it with the `luma` folder that's already there; don't replace the whole folder. If an older English test pack for this game is already in that folder, delete it first.
4. In Luma3DS, turn on "Enable game patching". Hold Select while the console boots to open the Luma configuration, tick it and save.
5. Start the game from its normal icon.

### How to tell it worked

English title menu (New Game, Continue, and Multiplayer, or Connect in Inazuma Eleven 3), English field screens and menus. If the game is still Japanese, check three things: game patching is on, the folder name is exactly `00040000000BB800`, and the v1.4.0 update is installed. Then tell me on the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues).

### Going back

Delete the folder `SD:\luma\titles\00040000000BB800`. The game goes back to Japanese and nothing else changes.

### What I checked and what I didn't

Checked in Azahar, with the same folder layout Luma uses: the pack on a game with the v1.4.0 update, for both English and Japanese voices. In both, all three games reached English title screens, the Inazuma Eleven 2 Task line, Items popup and Special Moves names showed whole, and Azahar's log showed every file in the pack being picked up (and, for the Japanese pack, no sound files being replaced). I couldn't judge the voices themselves, only the screen.

On a real 3DS with real Luma3DS this route crashes (see the note at the top of this section). I also couldn't confirm which game-ID folder Luma uses when the update is installed, or that it replaces the update's own files. If it doesn't, the update pack would show English text but miss a few fixes, or do nothing at all. I also haven't seen how Luma copes with the English pack's 1,233 loose files on a slow SD card.

## Known differences between the routes

| | Route 1 | Route 2 | Route 3 |
|---|---|---|---|
| English text, menus, pictures | yes | yes | yes |
| English voices (default) or Japanese voices | both | both | both |
| English HOME Menu banner | yes | not carried | not carried |
| English HOME Manual | yes | not carried | not carried |
| English name in HOME's Data Management | yes | file carries the icon, not confirmed in HOME | only for extra data created after you install the pack |
| Needs a dump and a PC | yes | no | no |
| Needs custom firmware on a 3DS | yes, to install the patched copy | yes | yes |
| Changes your game | yes, you install a patched copy | yes, installs over the update | no, delete the folder to undo |
| Tested on a console | not with build 2.1 | yes, English voices on one original 3DS | crashes |

- **Banner and Manual.** Route 2's update carries no banner file, and the HOME Manual is read from the base game, which this update doesn't change. Route 3's pack holds no banner or Manual file, because HOME reads those, not the running game. So on Routes 2 and 3 I expect the banner and Manual to stay as they are on your Japanese game. I haven't seen HOME on those two routes (I couldn't reach it in my tests), so that's what I expect, not what I've seen. Use Route 1 if you want them English.
- **The English extra-data title (Route 3).** HOME's Data Management only shows the English title for extra data created after the pack is in place. An old extra-data save keeps its Japanese title.
