# Install guide

Full steps for the three routes. The [front page](README.md) has the short version and which file to download. Sizes and SHA-256 hashes are on the [hashes page](HASHES.md), and if something goes wrong, see [Troubleshooting](TROUBLESHOOTING.md).

## Which game version you need

All three routes use the same Japanese game:

- The eShop version. Cartridge dumps aren't supported in this build, on any route.
- Base game **v2.5.0**, title ID 00040000000BB800.
- Nintendo's **v1.4.0** update, title ID 0004000E000BB800.

Anything else is untested. A different version is a different file, so Route 1's patch tool refuses it with "target window checksum mismatch" and nothing usable comes out.

To check on a 3DS, open FBI, go to Titles (not SD) and find the game. Highlight each of its entries and read the Title ID and Version on the top screen. The update should say 1088 (1.4.0). If there's no update entry, or its version is lower, install Nintendo's v1.4.0 update first.

## Route 1: patch your dump (xdelta)

You patch your own dumps on the PC, then play the result in Azahar or install it on a 3DS.

### Dump it the right way first

The patch is built against one specific file: an **encrypted** dump made with GodMode9, then **decrypted on your PC** with Batch CIA 3DS Decryptor. Nothing else gives the right bytes.

- In GodMode9, build the CIA with **Build CIA (legit)**. Don't pick Build CIA (standard), because that one decrypts while it builds.
- GodMode9's own decrypt or trim gives you a file of exactly the right size with different bytes. The patch then fails with "target window checksum mismatch", and running the PC decryptor on that file afterwards doesn't fix it.
- A matching file size proves nothing. Only the hash of the encrypted dump does.

### What you need

- A Japanese 3DS with custom firmware and the eShop game installed, to dump it, or your own dumps from one.
- Your own encrypted dumps of the base game (v2.5.0) and of the v1.4.0 update.
- GodMode9 on the console. Batch CIA 3DS Decryptor and xdelta3 on the PC.
- xdelta3 is on its [official releases page](https://github.com/jmacd/xdelta/releases). On Windows get `xdelta3-3.2.2-windows-x86_64.zip` (I used 3.2.0, and any 3.x should work). It runs from a terminal, so unzip it and run the commands below from that folder.
- Room on the PC: about 6 GB for one base patch run (source, patch and output together), plus the original dump if you keep it.
- Somewhere to play it: the Azahar emulator, or a 3DS (see [Installing on a 3DS console](#installing-on-a-3ds-console)).

### Choose your patch

There are two variants. **English voices is the default.** The Japanese-voice variant keeps the original voices, the original credits song and the original credits length.

| Variant | Base game patch | Update patch |
|---|---|---|
| English voices (default) | IE123_EN_base.xdelta | IE123_EN_update.xdelta |
| Japanese voices | IE123_EN_base_jpvoices.xdelta | IE123_EN_update_jpvoices.xdelta |

- Use the update patch that matches your base patch: English with English, Japanese with Japanese.
- The English HOME Manual is inside the base game patch. There's no separate manual file.

### Apply the patch

1. On the console, dump the base game and the v1.4.0 update with GodMode9 as **encrypted CIAs** (Build CIA (legit)). Copy them to the PC.
2. Check the encrypted base CIA's size and SHA-256 against the [hashes page](HASHES.md). If both match, you're set. If only the hash differs, it may just be the ticket part of the dump, which can differ between consoles. Carry on: the patch tool refuses a wrong file, and the output hash in step 6 is the real check.
3. Put the base CIA in the Batch CIA 3DS Decryptor folder and run `Batch CIA 3DS Decryptor.bat`. It writes `<name>-decrypted.cci`, 1,914,769,408 bytes.

   You can skip decrypting the update: its patch works on the encrypted dump straight from GodMode9. If you decrypt it anyway, it comes out as `<name> (Patch)-decrypted.cia`, 9,855,936 bytes, and that works too.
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

This route hasn't been tried on a real 3DS with 4, 3.1, 3 or 2.1 yet. One tester installed it with build 2, but the console skipped the update then (see [Coming from an earlier build](#coming-from-an-earlier-build)). I checked every file it makes on the PC, so please tell me how it goes.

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

   Two "Failed to sign header" warnings are normal. You should get `ie123-installable.cia`, about 2.6 GB. There's no hash to check here: makerom puts a random ID in the file, so its hash changes every time you build it, even from the same files. The `.cci` hash in step 6 above is the last check.
4. Delete `ie123.Main.ncch` and `ie123.Manual.ncch`.
5. The patched update is already a `.cia`, so it needs nothing.
6. Copy both `.cia` files to the SD card, for example into a folder called `cia`.
7. If the Japanese game is already installed, back up its save with Checkpoint now. FBI deletes the installed game before it installs the new one, and that can remove your save.
8. Open FBI, go to that folder, pick the base game `.cia` and choose "Install CIA". When it's done, do the same with the update `.cia`. Base first, then the update. You don't need to remove the Japanese game yourself; FBI replaces it.
9. If you backed up a save in step 7, restore it with Checkpoint before you start the game.

### Coming from an earlier build

Build 4 changes both patches, so redo both: apply the new base patch to your decrypted base dump and the new update patch to your original v1.4.0 update dump, then install the results as in the steps above. (In builds 1 and 2 a real 3DS skipped the patched update and ran the patched base on its own; build 2.1 fixed that and later builds keep it.)

## Route 2: install-over update CIA

One update file carries the patched game files and has a newer version number (v1.5.0) than the v1.4.0 update, so it installs over your Japanese game the way an update does. In Azahar you install it with Install CIA; on a 3DS you install it with FBI. You don't need a dump of the base game, and nothing gets decrypted or patched on a PC.

### What you need

- The Japanese game installed, base v2.5.0 with the v1.4.0 update (see [Which game version you need](#which-game-version-you-need)). The base game has to be installed as a title, not just sitting as a file.
- On a 3DS: Luma3DS (the usual 3ds.hacks.guide setup) and FBI. The file isn't signed by Nintendo, so a console without custom firmware won't install it.
- In Azahar: the Install CIA command.
- About 2.7 GB free on the SD card (or the Azahar drive). The `.cia` itself is 2.64 GB.
- Something that opens `.7z` files: 7-Zip, or File Explorer on Windows 11. GitHub doesn't take files over 2 GB, so the `.cia` comes packed in a `.7z` of about 1.9 GB. Unpacking it needs about 2.7 GB more on the PC.
- One download, depending on the voices you want:
  - `IE123_EN_update_v1.5.0.7z`: English voices, the default.
  - `IE123_EN_update_v1.5.0_jpvoices.7z`: Japanese voices.

Each `.7z` holds one `.cia`. Their sizes and SHA-256 hashes, and those of the `.cia` inside each, are on the [hashes page](HASHES.md). Both are the same update (title 0004000E000BB800, version 1.5.0) with the same text, menus and pictures. Only the voice and music files differ.

### Install it

1. Unpack the `.7z` on your PC. FBI can't install the `.7z` itself, or a download link to it. Check the `.cia`'s size and SHA-256 against the hashes page (the PowerShell commands are on the [hashes page](HASHES.md#checking-a-file-in-windows-powershell)).
2. If you have any Luma `code.ips` or game-patching folder for this game on the SD card (from Route 3 or an older test), remove it first. It would change the same files.
3. If you're on a console, back up your save with Checkpoint first. It's a precaution: I tried this on Azahar and on one original 3DS (build 2.1 installed with Custom Install, build 4 with FBI), and I haven't checked how FBI treats the save.
4. Azahar: File, Install CIA, and pick the file. 3DS: copy it to the SD card (a folder called `cia` works), open FBI, find it and choose "Install CIA". Install it as an update, over the game you already have. You don't need to remove anything yourself.
5. Start the game from the normal game icon. There's no new icon for the update.

### How to tell it worked

- The game select screen comes first and says `Test  4` in the bottom right corner. If it still says Ver.1.1, the console is running the Japanese game and the update isn't in use. If it says `Test  3.1`, `Test  3` or `Test  2`, an old file is still installed.
- The title screens are in English: New Game, Continue, and Multiplayer (Connect in Inazuma Eleven 3).
- In the games I tried (Inazuma Eleven 1 and 2, and Team Ogre Attacks), the field screens and menus showed English, and in Inazuma Eleven 2 "Special Moves" fits inside the Items popup.
- On a 3DS, highlight the update entry in FBI's Titles (Title ID 0004000E000BB800). Its version on the top screen should say 1104 (1.5.0). Builds 2.1, 3 and 3.1 have the same number, so the `Test  4` on the game select is what tells them apart.

If you still see はじめから / つづきから, or there's no update entry, or it still says 1088 (1.4.0), the patch didn't apply. Tell me on the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues) which route you used, which device (for example New 3DS, Old 3DS, 2DS or Azahar), and what FBI or Azahar said at the end of the install.

### Coming from an earlier build

Install the new `.cia` over the old one, whichever earlier build you have. The update in builds 1 and 2 carried a revision number that a real 3DS didn't accept, so the console skipped it and ran the Japanese game. Azahar doesn't check this, so my tests missed it. Build 2.1 raised that number and later builds keep it, so the version in FBI stays 1104 (1.5.0). Whether FBI accepts the same version installed over itself hasn't been tried by me, so if it refuses, tell me what it says.

### Going back

The update only adds to the Japanese game, and the game's save belongs to the base title, not to the update. To go back, install your own v1.4.0 update `.cia` over it. When I put v1.4.0 back in Azahar the game was Japanese again, with the same save.

I haven't tried going back with FBI on a real 3DS, or switching between the English-voice and Japanese-voice files by installing one over the other. If you change voices later, tell me how it went.

### What I checked and what I didn't

- **Azahar, both voice files:** the file's contents against the build, all three games booting to English (Inazuma Eleven 1 and 2, and the Ogre game), the Task line and Items popup in Inazuma Eleven 2 showing whole, and the saves staying the same after each boot. The one file that changed was the game select screen's own `Menu.sav`, because it remembers which game you picked last. The Ogre save itself was the same.
- **Azahar, build 3, English voices:** the patched update was put next to the patched base by hand (not through Install CIA), and Inazuma Eleven 1 started a New Game into English. The install-over `.cia` itself was checked as a file but not installed.
- **Build 4's install-over file, English voices:** installed on Azahar (from the command line, not the Install CIA menu), where the game select shows `Test  4` and the Inazuma Eleven 2 scout list and the Inazuma Eleven 1 team picker read correctly. On my original 3DS I installed it with FBI, and all three games start and show `Test  4`. The scout screens and saving or loading haven't been tried on the console. The Japanese-voice file was only checked as a file.
- **My own original 3DS, English-voices file of build 2.1:** the game select in English with `Test  2`, the Inazuma Eleven 1 title screen and save-slot screen in English, and Inazuma Eleven 1 as far as the clubroom with English text and English voices. Nothing further was tried there.
- **Not checked:**
  - On a real 3DS: anything past starting each game in build 4, the Japanese-voice file, and saving or loading.
  - Installing through Azahar's Install CIA menu. When testing, I installed from the command line or put the files into Azahar's folders directly.
  - A cartridge copy.
  - The voices and the title music on Azahar. I only had the screen there.
  - Whether HOME shows the English extra-data icon after this install.

## Route 3: Luma pack

Luma3DS can load replacement game files from the SD card in place of the ones inside the game (Luma calls this game patching). This pack is a folder of those files. You copy it to the SD card and Luma3DS uses it when the game starts. Nothing is installed and your game isn't modified.

**Pick the pack by where you play.** On a real 3DS, use the base pack, whether or not Nintendo's v1.4.0 update is installed. The console doesn't use that update with the v2.5.0 base game, because the base carries a newer revision number, so it runs the base game's code, and the base pack is built for that. Azahar uses the update whenever it's installed, so there you take the with_update pack if the update is installed and the base pack if it isn't. The wrong pack can crash, for example right after the Inazuma Eleven 1 opening video. A Route 3 folder left on the SD card can also break Routes 1 and 2, so delete it before you switch.

### What you need

- A 3DS with Luma3DS, or Azahar, with the Japanese game (base v2.5.0, the eShop version) installed (see [Which game version you need](#which-game-version-you-need)). On a 3DS the v1.4.0 update makes no difference to this route. In Azahar it decides the pack, as above.
- About 2.4 GB free on the SD card for English voices, 2.0 GB for Japanese voices.
- Two choices to make: the pack for where you play, and the voices.

| Where you play | Voices | Pack | Files | Unzipped size (bytes) |
|---|---|---|---:|---:|
| Real 3DS, or Azahar without the update | English (default) | IE123_EN_luma_base.zip | 1,233 | 2,442,374,351 |
| Real 3DS, or Azahar without the update | Japanese | IE123_EN_luma_base_jpvoices.zip | 8 | 2,027,942,015 |
| Azahar with the v1.4.0 update | English (default) | IE123_EN_luma_with_update.zip | 1,233 | 2,442,374,410 |
| Azahar with the v1.4.0 update | Japanese | IE123_EN_luma_with_update_jpvoices.zip | 8 | 2,027,942,074 |

The English pack has far more files because the English voices are loose sound files; the Japanese pack keeps the voices that are already in your game. The zip sizes and hashes are on the [hashes page](HASHES.md).

### Install it

1. Check the zip's size and SHA-256 against the [hashes page](HASHES.md).
2. Don't use this together with Route 2. If you installed the Route 2 update, don't add this pack, and if you want Route 2 later, remove this pack first.
3. Unzip the pack onto the SD card, so the files end up in `SD:\luma\titles\00040000000BB800\` (a `code.ips` file and a `romfs` folder inside). Merge it with the `luma` folder that's already there; don't replace the whole folder. If an older English test pack for this game is already in that folder, delete it first. In Azahar, the files go in Azahar's own folder instead: choose File, Open Azahar Folder, then open the zip, go into `luma\titles\00040000000BB800` and copy the `code.ips` file and the `romfs` folder into `load\mods\00040000000BB800` there (make the folders if they aren't there). Unzipping the whole pack there puts the files one level too deep, and the game starts in Japanese. If that folder already has files from an older pack, delete them first.
4. In Luma3DS, turn on "Enable game patching". Hold Select while the console boots to open the Luma configuration, tick it and save.
5. Start the game from its normal icon.

### How to tell it worked

You get the English title menu (New Game, Continue, and Multiplayer, or Connect in Inazuma Eleven 3), and English field screens and menus. If the game is still Japanese, check three things:

- Game patching is on.
- The folder name is exactly `00040000000BB800`.
- You have the right pack: the base pack on a real 3DS, and in Azahar the with_update pack only if the update is installed.

Then tell me on the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues).

### Going back

Delete the folder `SD:\luma\titles\00040000000BB800`. The game goes back to Japanese and nothing else changes.

### What I checked and what I didn't

- **Azahar, with the same folder layout Luma uses, both voice packs, on a game with the v1.4.0 update:** all three games reached English title screens, the Inazuma Eleven 2 Task line, Items popup and Special Moves names showed whole, and Azahar's log showed every file in the pack being picked up (and, for the Japanese pack, no sound files being replaced). I couldn't judge the voices themselves, only the screen.
- **Real 3DS with real Luma3DS (my original 3DS, eShop base v2.5.0), base pack with English voices:** Inazuma Eleven 1 past the name entry to the football club, and Inazuma Eleven 2 and 3 walking around town, all in English with no crash. I ran Inazuma Eleven 1 again with Nintendo's v1.4.0 update installed and it was the same. With the update installed, the with_update pack crashed right after the Inazuma Eleven 1 opening video.
- **Azahar, base pack without the update:** all three games reached their first text box in English.
- **Azahar, build 3:** I ran the same files from a test setup, not from the zips themselves, and Inazuma Eleven 1, Firestorm, Blizzard, Bomber, Spark and Ogre reached their first text boxes in English. Every file inside the four zips matches what I built, byte for byte.
- **Real 3DS, build 3 base pack with English voices:** I played it on my original 3DS. Opening Equip from Friends in Inazuma Eleven 1 crashed, which 3.1 fixes, and the HOME banner and Manual stayed Japanese, as expected for this route.
- **Azahar, 3.1:** from a test setup with the same files, Inazuma Eleven 1's Equip screen opens from Friends, both Swap Members messages show in full, and the new song pictures show in Extras.
- **Real 3DS, 3.1 base pack with English voices:** opening Equip from Friends in Inazuma Eleven 1 no longer crashes, and the game select shows 3.1.
- **Azahar, build 4:** from a test setup with an earlier set of build 4 files (base game, base pack), the game select shows `Test  4` and all four games start a New Game in English, with both voice sets. With the update installed, the pitch name tags in Inazuma Eleven 1 and 3 read correctly. The final packs haven't been run, but every file in them matches what I built.
- **Not checked:**
  - The final build 4 packs, on Azahar or a real 3DS, and the Japanese-voice packs on a real 3DS.
  - How Luma copes with the English pack's 1,233 loose files on a slow SD card.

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
| Tested on a console | not yet | builds 2.1 and 4 (4: starting each game only), English voices on one original 3DS | builds 2.1, 3 and 3.1 (3.1 briefly), base pack with English voices on one original 3DS; build 4 not yet |

- **Banner and Manual.** Route 2's update carries no banner file, and the HOME Manual is read from the base game, which this update doesn't change. Route 3's pack holds no banner or Manual file, because HOME reads those, not the running game. So on Routes 2 and 3 I expect the banner and Manual to stay as they are on your Japanese game. I haven't seen HOME on those two routes (I couldn't reach it in my tests), so that's what I expect, not what I've seen. Use Route 1 if you want them English.
- **The English extra-data title (Route 3).** HOME's Data Management only shows the English title for extra data created after the pack is in place. An old extra-data save keeps its Japanese title.
