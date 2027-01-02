# Install guide

Full steps for the three routes. The [front page](README.md) says which file to download. Sizes and SHA-256 hashes are on the [hashes page](HASHES.md), and fixes for common problems are on the [troubleshooting page](TROUBLESHOOTING.md).

## Switching routes

Undo the route you used before you start another one: [Route 1](#undoing-route-1), [Route 2](#going-back) or [Route 3](#going-back-1). On a real 3DS, a Route 3 pack can crash the game if Route 1 or 2 is installed.

## Which game version you need

All three routes use the same Japanese game:

- The eShop version. Cartridge dumps aren't supported, on any route.
- Base game **v2.5.0**, title ID 00040000000BB800.
- Nintendo's **v1.4.0** update, title ID 0004000E000BB800. Routes 1 and 2 need it; for Route 3's base pack it's optional.

Anything else is untested. A different version is a different file, so Route 1's patch tool refuses it with "target window checksum mismatch".

To check on a 3DS, open FBI, go to Titles (not SD) and highlight each entry of the game; the Title ID and Version are on the top screen. The base game should say 2128 (2.5.0) and the update 1088 (1.4.0), or a higher number if you already have an older version of this patch. For Routes 1 and 2, if the update is missing or lower, install Nintendo's v1.4.0 update first; it won't change the base game's number. If the base game shows a lower number, use Route 2: Route 1's patch won't accept that base, and Route 3's base pack can crash on a real 3DS as soon as the game starts. Route 2 should work on an older base too, because its update takes priority, but I haven't tried it yet, so please tell me how it goes.

## Coming from an older version

Every route has new files, so redo the route you used. Your saves carry over, but on a 3DS back yours up with Checkpoint first. On Route 1, installing the new base game can remove the save, so restore it before you start the game.

- **Route 1:** delete any Luma folder for this game (see [Installing on a 3DS console](#installing-on-a-3ds-console)), apply both new patches to your original dumps and install the results.
- **Route 2:** delete any Luma folder for this game (step 2 of [Route 2](#install-it)), then install the new `.cia` over the old one.
- **Route 3:** delete the old `00040000000BB800` folder, then unzip the new pack.

The game select screen should show exactly `v6.1`, with nothing after it. If it shows anything else, an old copy is still in use. `v5.13m` looks newer, but it's the older version 5. Tester builds 1 and 2 had a revision number a real 3DS didn't accept, so the console skipped the update. Build 2.1 fixed it.

## Route 1: patch your dump (xdelta)

### Dump it the right way first

The patch is built against one specific file: an **encrypted** GodMode9 dump, **decrypted on your PC** with Batch CIA 3DS Decryptor. Nothing else gives the right bytes.

- In GodMode9, build the CIA with **Build CIA (legit)**. Don't pick Build CIA (standard), because that one decrypts while it builds.
- GodMode9's own decrypt or trim gives you a file of exactly the right size with different bytes. The patch then fails with "target window checksum mismatch", and running the PC decryptor on that file afterwards doesn't fix it.
- A matching file size doesn't mean the dump is right. The check that counts is the SHA-256 of each patched file in step 6.

### What you need

- A Japanese 3DS with custom firmware and the eShop game installed, or your own dumps from one: the base game (v2.5.0) and the v1.4.0 update, both as encrypted CIAs.
- GodMode9 on the console. Batch CIA 3DS Decryptor and xdelta3 on the PC.
- xdelta3 from its [official releases page](https://github.com/jmacd/xdelta/releases). On Windows get `xdelta3-3.2.2-windows-x86_64.zip` (I used 3.2.0; any 3.x should work). Unzip it and run the commands below from that folder.
- About 8 GB free on the PC for one base patch run. You need less if you delete files as you go.
- Somewhere to play: Azahar, or a 3DS (see [Installing on a 3DS console](#installing-on-a-3ds-console)).

### Choose your patch

**The English-voice edition is the default.** The Japanese-voice edition keeps the original voices, credits song and credits length. Use the update patch that matches your base patch.

| Variant | Base game patch | Update patch |
|---|---|---|
| English voices | IE123_EN_base.xdelta | IE123_EN_update.xdelta |
| Japanese voices | IE123_EN_base_jpvoices.xdelta | IE123_EN_update_jpvoices.xdelta |

### Apply the patch

1. Dump the base game and the v1.4.0 update with GodMode9 as **encrypted CIAs** (Build CIA (legit)). Copy them to the PC.
2. Check the encrypted base CIA's size and SHA-256 on the [hashes page](HASHES.md). If only the hash differs, it may just be the ticket part of the dump, which can differ between consoles. Carry on: the patch tool refuses a wrong file, and the output hash in step 6 is the real check.
3. Put the base CIA in the Batch CIA 3DS Decryptor folder and run `Batch CIA 3DS Decryptor.bat`. It writes `<name>-decrypted.cci`, 1,914,769,408 bytes. Its hash differs from one decrypt to the next, so don't compare it with anyone else's.

   The update doesn't need decrypting; its patch works on the encrypted dump. If you decrypt it anyway, it comes out as `<name> (Patch)-decrypted.cia`, 9,855,936 bytes, and that works too.
4. Put both game files and both patches in the folder that holds `xdelta3.exe`. Rename the decrypted base game to `base.cci` and the encrypted update to `update.cia`. If Windows hides file extensions, type only `base` and `update`. Open that folder in File Explorer, click the address bar, type `powershell` and press Enter. Then apply the base patch:

   ```powershell
   .\xdelta3.exe -d -s base.cci IE123_EN_base.xdelta base-english.cci
   ```

5. Apply the update patch to the update CIA:

   ```powershell
   .\xdelta3.exe -d -s update.cia IE123_EN_update.xdelta update-english.cia
   ```

   For Japanese voices, use the `_jpvoices` patches in both commands.
6. Check each output's size and SHA-256 on the hashes page.
7. In Azahar, install the patched update `.cia` (File, Install CIA), then open the patched `.cci`. For a 3DS, see the next section.

### Installing on a 3DS console

I ran this route on my original 3DS with the English-voice version 5 files and went through the HOME Manual, the videos and the menus of every game. With 6.0 I opened all three games again from the patched base game alone. NightTunes02 installed the Japanese-voice 6.0 this way on their 2DS, base game and update, and finished Inazuma Eleven 2 (Blizzard) on it. I haven't run 6.1 on a console yet. I also haven't run 6.0's patched update on my own 3DS, only checked every file it makes on the PC, and I haven't done long play or saves on this route myself. Please tell me how it goes on yours. You need Luma3DS and FBI (the usual 3ds.hacks.guide setup) and about 13 GB free on the PC in all, or less if you delete files as you go. The patched game won't run without Luma3DS.

On a 3DS, delete the folder `luma/titles/00040000000BB800` from the SD card if it's there (those are zeros, not the letter O), and leave the rest of the `luma` folder alone. It holds Route 3's files or other mods for this game, not your save. Any Route 3 pack left there, even this version's, can crash the game or bring back old text. In Azahar, delete `load/mods/00040000000BB800` instead. If you keep other mods for this game in that folder, move it somewhere else rather than deleting it.

A 3DS can't install the patched `.cci`, so turn it into a `.cia` with two tools already in your Batch CIA 3DS Decryptor folder:

1. Copy the patched `.cci` into that folder (the one with `decrypt.exe` and `makerom.exe`) and rename it `ie123.cci`.
2. Open a Command Prompt there (click the address bar, type `cmd.exe`, press Enter) and run:

   ```
   echo | .\decrypt.exe ie123.cci
   ```

   This splits the file into `ie123.Main.ncch` and `ie123.Manual.ncch`.
3. Run:

   ```
   .\makerom.exe -f cia -ignoresign -target p -ver 2128 -o ie123-installable.cia -i ie123.Main.ncch:0:0 -i ie123.Manual.ncch:1:1
   ```

   Two "Failed to sign header" warnings are normal. You get `ie123-installable.cia`, about 2.6 GB. Its hash changes every build (makerom writes a random ID), so the `.cci` hash in step 6 is the last check.
4. Delete the two `.ncch` files. The patched update is already a `.cia`.
5. Copy both `.cia` files to the SD card, for example into a folder called `cia`.
6. If the game is already installed, Japanese or an older version of this patch, back up its save with Checkpoint now. FBI deletes the installed game before it installs the new one, and that can remove your save.
7. In FBI, install the base game `.cia` first, then the update `.cia` ("Install CIA"). You don't need to remove the Japanese game yourself.
8. Restore your save with Checkpoint before you start the game.

### Undoing Route 1

Back up your save, install your own unpatched base game and v1.4.0 update again, and restore the save before you start the game. I haven't tried undoing Route 1 on a console.

## Route 2: install-over update CIA

One update file carries the patched game files and is numbered v1.5.0, newer than the v1.4.0 update, so it installs over your Japanese game the way an update does. You don't need a dump or any PC patching.

### What you need

- The Japanese game installed as a title (see [Which game version you need](#which-game-version-you-need)).
- On a 3DS: Luma3DS and FBI. The file isn't signed by Nintendo, so a console without custom firmware won't install it. In Azahar: the Install CIA command.
- About 2.7 GB free on the SD card or Azahar drive for the installed game, plus the same again on the SD card for the `.cia` until you delete it. The `.cia` is 2.64 GB.
- Something that opens `.7z` files: 7-Zip, or File Explorer on Windows 11. GitHub doesn't take files over about 2.1 GB, so the `.cia` comes in a `.7z` of about 1.9 GB. Unpacking needs about 2.7 GB more on the PC.
- One download: `IE123_EN_update_v1.5.0.7z` (English voices, the default) or `IE123_EN_update_v1.5.0_jpvoices.7z` (Japanese voices). Both are the same update with the same text, menus and graphics; only the voices, music and some videos differ.

### Install it

1. Unpack the `.7z` on your PC. FBI can't install the `.7z` itself. Check the `.cia`'s size and SHA-256 on the hashes page (the PowerShell commands are [there too](HASHES.md#checking-a-file-in-windows-powershell)).
2. On a 3DS, delete the folder `luma/titles/00040000000BB800` from the SD card if it's there (those are zeros, not the letter O), and leave the rest of the `luma` folder alone. It holds Route 3's files or other mods for this game, not your save. Any Route 3 pack left there, even this version's, can crash the game or bring back old text. In Azahar, delete `load/mods/00040000000BB800` instead. If you keep other mods for this game in that folder, move it somewhere else rather than deleting it.
3. On a console, back up your save with Checkpoint first. It's a precaution; I haven't checked how FBI treats the save.
4. Azahar: File, Install CIA, and pick the file. 3DS: copy it to the SD card (a folder called `cia` works), open FBI and choose "Install CIA", over the game you already have.
5. Start the game from the normal game icon. There's no new icon for the update.

### How to tell it worked

- The game select screen comes first and shows exactly `v6.1`, with nothing after it, in the bottom right corner. If it shows `v5.13m`, that's the older version 5 and the new file isn't in use. If it still says Ver.1.1, the update isn't in use. If it shows an older number, like `v6.0`, an old file is still installed.
- The title screens are in English: New Game, Continue, and Multiplayer (Connect in Inazuma Eleven 3).
- On a 3DS, the update entry in FBI's Titles should say 1104 (1.5.0). Versions 5, 5.1 and 6.0 and the tester builds from 2.1 on share that number, so go by the game select.

If you still see はじめから / つづきから, there's no update entry, or it still says 1088 (1.4.0), the patch didn't apply. Tell me on the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues) which route, which device, and what FBI or Azahar said at the end of the install.

### Going back

The save belongs to the base title, not the update. To go back, install your own v1.4.0 update `.cia` over it. In Azahar that gave me the Japanese game again with the same save. I haven't tried it with FBI on a real 3DS, or switching between the two voice files by installing one over the other.

### What I checked and what I didn't

- **Azahar, both voice files:** on earlier builds, all three games starting in English, and the saves staying the same (apart from the game select's own `Menu.sav`, which remembers your last pick). For version 5 I installed each file over the v1.4.0 update, and the game select and Inazuma Eleven 1's title screen came up in English.
- **My original 3DS, English-voice file of version 5:** installed with FBI over the game, started, and the game select opening played with its subtitles. The Inazuma Eleven 2 recruit scene that used to crash a console played through on a late build of version 5.
- **My original 3DS, English-voice file of version 5.1:** a team swap in Inazuma Eleven 1, saved and reloaded, with nobody missing.
- **Version 6.1, both voice files:** installed on Azahar, and all three games opened in English.
- **My original 3DS, English-voice file of version 6.0:** all three games opened, and I walked around, saved and loaded.
- **Not checked:** on a real 3DS, version 6.1, the Japanese-voice file and long play. Azahar's Install CIA menu (I installed from the command line). A cartridge copy. The title music on Azahar. Whether HOME shows the English extra-data icon.

## Route 3: Luma pack

Luma3DS can load replacement game files from the SD card in place of the ones inside the game (it calls this game patching). The pack is a folder of those files. Nothing is installed and your game isn't modified.

**Pick the pack by where you play.**

- **Real 3DS:** the base pack, whether or not the v1.4.0 update is installed, as long as the base game is v2.5.0. The console doesn't use that update with the v2.5.0 base game, because the base carries a newer revision number, so it runs the base game's code. With an older base game and the update installed, the console runs the update's code instead, which the base pack isn't built for, so the game can crash as soon as it starts. With an older base, use Route 2 (see [Which game version you need](#which-game-version-you-need)).
- **Azahar:** it uses the update whenever it's installed, so take the with_update pack if it is and the base pack if it isn't.

The wrong pack can crash, for example right after the Inazuma Eleven 1 opening video.

### What you need

- A 3DS with Luma3DS, or Azahar, with the Japanese game installed (see [Which game version you need](#which-game-version-you-need)).
- About 2.5 GB free on the SD card for English voices, 2.1 GB for Japanese voices.
- The pack for where you play:

| Where you play | English voices (default) | Japanese voices |
|---|---|---|
| Real 3DS, or Azahar without the update | IE123_EN_luma_base.zip | IE123_EN_luma_base_jpvoices.zip |
| Azahar with the v1.4.0 update | IE123_EN_luma_with_update.zip | IE123_EN_luma_with_update_jpvoices.zip |

The English pack has far more files because its voices are loose sound files.

### Install it

1. Check the zip's size and SHA-256 on the hashes page.
2. Don't combine this with Route 1 or 2. On a real 3DS, the base pack can crash the game if either one is still installed, so undo that route first.
3. On a 3DS, unzip the pack onto the SD card so the files end up in `SD:\luma\titles\00040000000BB800\` (a `code.ips` file and a `romfs` folder inside). Merge it with the existing `luma` folder; don't replace it. Delete any older English pack for this game first.
4. In Azahar the files go in Azahar's own folder instead. Choose File, Open Azahar Folder, open the zip, go into `luma\titles\00040000000BB800` and copy `code.ips` and the `romfs` folder into `load\mods\00040000000BB800` there (make the folders if needed). Unzipping the whole pack there puts the files one level too deep, and the game starts in Japanese. Delete files from an older pack first.
5. In Luma3DS, turn on "Enable game patching": hold Select while the console boots to open the Luma configuration, tick it and save.
6. Start the game from its normal icon.

### How to tell it worked

You get the English title menu, then English field screens and menus. If it's still Japanese, check that game patching is on, the folder name is exactly `00040000000BB800`, and you have the right pack. Then tell me on the Issues page.

### Going back

If you keep other mods for this game in the same folder, take out only the pack's files. Otherwise, on a 3DS, delete `SD:\luma\titles\00040000000BB800`, or in Azahar, delete `load\mods\00040000000BB800`. The game goes back to Japanese and nothing else changes.

### What I checked and what I didn't

- **Azahar, same folder layout Luma uses, both voice packs, earlier builds:** all three games reached English title screens and first text boxes, and the log showed every file in the pack being picked up. For version 5 I started the two packs for use with the update and watched the openings with their subtitles. Every file inside the zips matches what I built. I couldn't judge the voices, only the screen.
- **My original 3DS with real Luma3DS, base pack with English voices, earlier tester builds:** Inazuma Eleven 1 to the football club, Inazuma Eleven 2 and 3 walking around town, and the Equip screen from Friends, all in English with no crash, with or without the v1.4.0 update installed. With the update installed, the with_update pack crashed after the Inazuma Eleven 1 opening video, which is why a console needs the base pack.
- **My original 3DS with real Luma3DS, Japanese-voice base pack of version 5, update deleted:** the game select opening and all four game openings played with their subtitles.
- **Not checked:** anything past the openings on that pack, the Japanese-voice pack with the v1.4.0 update installed, the English-voice base pack of version 5 and both base packs of versions 6.0 and 6.1 on a real 3DS, and how Luma copes with its 1,233 loose files on a slow SD card.

## Known differences between the routes

All three give English text, menus and graphics, with English or Japanese voices. With the Japanese voices, Inazuma Eleven 3's staff names are still in Japanese in the credits.

- **Route 1** gives the English HOME banner, Manual and Data Management name. It needs a dump, a PC and custom firmware, and it changes your game.
- **Routes 2 and 3** need custom firmware but no dump. Route 2 installs over the update; Route 3 changes nothing, and deleting the folder undoes it.
- **Banner and Manual.** Route 2's update carries no banner file, and HOME reads the Manual from the base game, which the update doesn't change. Route 3's pack holds neither, because HOME reads them, not the running game. So on Routes 2 and 3 they stay Japanese. I've seen that on Route 3 on an original 3DS and expect the same on Route 2.
- **Extra-data title.** On Route 3, HOME's Data Management shows the English title only for extra data created after the pack is in place. On Route 2 the file carries the icon, but I haven't confirmed it in HOME.
