# Inazuma Eleven 1, 2, 3!! English patch (3DS), tester build 1

An unofficial English patch for the Japanese 3DS compilation that has Inazuma Eleven 1, 2 and 3!! (the Ogre and Spark versions of the third game) in one title. The English is British, and I've tried to match the official English releases wherever they exist.

This is the first build I'm handing to testers. All three games are in English, apart from the few spots under Known problems. The HOME Menu banner has the official English logo and the HOME Manual is in English if you use Route 1, because both come inside the base game patch. Routes 2 and 3 can't carry them (more under Known differences between the routes). It's been tested on the Azahar emulator only. It hasn't been tried on a real 3DS yet, so console reports are wanted too.

You need your own copy of the game, and this build needs the eShop version: the base game v2.5.0 plus the v1.4.0 update. That's the only combination I've tried, on all three routes. Cartridge dumps aren't supported yet. This download has no game data in it, only patches.

Problems and screenshots go to the Issues page: https://github.com/Akoi89/ie123-3ds-english-patch/issues

## Read this first: Route 1 needs an encrypted dump

This part is for Route 1 only, where you patch your own dump. Routes 2 and 3 need no dump and no decrypting.

The Route 1 patch is built against one specific file: an **encrypted** dump made with GodMode9, then **decrypted on your PC** with Batch CIA 3DS Decryptor. That's the only way that gives the right bytes.

- In GodMode9, build the CIA with **Build CIA (legit)**. Don't pick Build CIA (standard), because that one decrypts while it builds.
- GodMode9's own decrypt or trim gives you a file of exactly the right size with different bytes. The patch then fails with "target window checksum mismatch", and running the PC decryptor on that file afterwards doesn't fix it.
- A matching file size proves nothing. Only the hash of the encrypted dump does.

## Which game version you need

- The eShop version only. Cartridge dumps aren't supported in this build, on any route.
- Base game: **v2.5.0**, title ID 00040000000BB800. The encrypted CIA hash in the table below is that version.
- Update: the **v1.4.0** update.
- Route 1 needs your own dumps of both, so the version matters most there. Routes 2 and 3 need no dump and no decrypting, but I only tried them on the same versions: Route 2 on base v2.5.0 with the v1.4.0 update installed, Route 3 on base v2.5.0 with no update (base pack) and with the v1.4.0 update (update pack).
- Route 2 with no update installed at all, and anything other than v2.5.0 and v1.4.0, is untested.
- A different version is a different file. Route 1's patch tool refuses it with "target window checksum mismatch" and nothing usable comes out.

## Which way to install

There are three ways to get the English patch into the game. You only need one. Each comes in two flavours: **English voices (the default)** and **Japanese voices** (the original voices, credits song and credits length). Pick the flavour first, then the route.

| Route | What you need | What you do | Who it suits |
|---|---|---|---|
| 1. Patch your dump (xdelta) | Your own encrypted dumps of the base game and the update, GodMode9 on a 3DS, and Batch CIA 3DS Decryptor and xdelta3 on the PC | Patch the dump on the PC, then play it in Azahar, or turn it into a `.cia` and install it on a 3DS with FBI | Players who can dump the game and don't mind a few steps on the PC. The only route with the English HOME banner and HOME Manual |
| 2. Install-over update | The Japanese game already installed (base v2.5.0 and the v1.4.0 update), in Azahar or on a 3DS with Luma3DS and FBI. About 2.7 GB free | Unpack one `.7z` download and install the `.cia` inside over your Japanese game, like an update. No dump of the base game, no decrypting, no PC steps | Players who already have the Japanese game installed and want the shortest way in |
| 3. Luma pack | A 3DS with Luma3DS and the Japanese game installed (base v2.5.0, with or without the v1.4.0 update). About 2.4 GB free on the SD card for English voices, 2.0 GB for Japanese voices | Copy one folder to the SD card and turn on game patching in Luma3DS. Nothing is installed and your game isn't modified | 3DS players who use Luma3DS and would rather not install a 2.6 GB update. Easiest to undo |

Which one should you pick?

- You can dump your own game and want everything English, including the HOME banner and Manual: **Route 1**.
- You have the Japanese game installed and just want it in English with the least work: **Route 2**. One download, one install.
- You're on a real 3DS with Luma3DS and want something you can delete in ten seconds: **Route 3**. It's the least tested of the three on a console (see its section).
- Don't combine routes. Routes 2 and 3 change the same game files, so use one or the other. If you move from one to the other, undo the first (its Going back section) before you start the second.

Known differences between the routes are in their own section after the three route sections.

## Route 1: patch your dump (xdelta)

You patch your own dump on the PC, then play the result in Azahar or install it on a 3DS.

### What you need

- A Japanese 3DS with custom firmware and the eShop version of the game installed, to dump it, or your own dump from one.
- Your own encrypted dumps of the base game (v2.5.0) and of the v1.4.0 update.
- GodMode9 on the console. Batch CIA 3DS Decryptor and xdelta3 (3.2.0 is what I used) on the PC.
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

### Apply the patch

1. On the console, dump the base game and the v1.4.0 update with GodMode9 as **encrypted CIAs** (Build CIA (legit)). Copy them to the PC.
2. Check the encrypted base CIA's size and SHA-256 against the table below. If both match, you're set. If only the hash differs, it may just be the ticket part of the dump, which can differ between consoles; carry on, because the patch tool refuses a wrong file and the output hash in step 6 is the real check.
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

6. Check each output's size and SHA-256 against the table.
7. In Azahar, install the patched update `.cia` (File, Install CIA), then open the patched `.cci`. For a 3DS, see the next section.

### Installing on a 3DS console

This route hasn't been tried on a real 3DS yet. I checked every file it makes on the PC, but nobody has installed it on a console so far, so please tell me how it goes.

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

- The Japanese game already installed, base v2.5.0 and the v1.4.0 update (the eShop version, same as Route 1). The base game has to be installed as a title, not just sitting as a file.
- On a 3DS: Luma3DS (the usual 3ds.hacks.guide setup) and FBI. The file isn't signed by Nintendo, so a console without custom firmware won't install it.
- In Azahar: the Install CIA command.
- About 2.7 GB free on the SD card (or the Azahar drive). The `.cia` itself is 2.64 GB.
- Something that opens `.7z` files: 7-Zip, or File Explorer on Windows 11. GitHub doesn't take files over 2 GB, so the `.cia` comes packed in a `.7z` of about 1.9 GB. Unpacking it needs about 2.7 GB more on the PC.
- One download, depending on the voices you want. Each `.7z` holds one `.cia`:

| Voices | Download | Size (bytes) | SHA-256 |
|---|---|---:|---|
| English (default) | IE123_EN_update_v1.5.0.7z | 1,942,143,943 | 44ab74488ddad63fc9be307752257c1434df6889733aa298fcbdc6269964637e |
| Japanese | IE123_EN_update_v1.5.0_jpvoices.7z | 1,936,948,212 | 10e603107fe7d29a99eaf75ade224870d30645e12de58203794e2ed81f4a978d |

| Voices | File inside | Size (bytes) | SHA-256 |
|---|---|---:|---|
| English (default) | IE123_EN_update_v1.5.0.cia | 2,636,731,328 | 43ab4c2e24b423f990b28032f245956f9c5bdeb28b4f9a13de4160cb24dbe99a |
| Japanese | IE123_EN_update_v1.5.0_jpvoices.cia | 2,625,348,544 | 041895e6f19b2fdf7b5c371b024a9e2a0c6369d013c185bbfe7360a4e864bd82 |

Both are the same update (title 0004000E000BB800, version 1.5.0). The text, menus and pictures are the same in both. Only the voice and music files differ.

### Install it

1. Unpack the `.7z` on your PC. Check the `.cia`'s size and SHA-256 against the table above (the PowerShell commands are under Sizes and hashes).
2. If you have any Luma `code.ips` or game-patching folder for this game on the SD card (from Route 3 or an older test), remove it first. It would change the same files.
3. If you're on a console, back up your save with Checkpoint first. It's a precaution: I tried this on Azahar only, and I haven't seen how FBI treats the save.
4. Azahar: File, Install CIA, and pick the file. 3DS: copy it to the SD card (a folder called `cia` works), open FBI, find it and choose "Install CIA". Install it as an update, over the game you already have. You don't need to remove anything yourself.
5. Start the game from the normal game icon. There's no new icon for the update.

### How to tell it worked

The game select screen shows Ver.1.1, and the title screens are in English: New Game, Continue, and Multiplayer (Connect in Inazuma Eleven 3). In the games I tried (Inazuma Eleven 1 and 2, and Team Ogre Attacks) the field screens, the menus and the Items popup in Inazuma Eleven 2 ("Special Moves" fits inside its box) all showed English. If you still see はじめから / つづきから, the file didn't take over: tell me which route and which console.

### Going back

The update only adds to the Japanese game, and the game's save belongs to the base title, not to the update. To go back, install your own v1.4.0 update `.cia` over it. When I put v1.4.0 back in Azahar the game was Japanese again, with the same save. I haven't tried going back with FBI on a real 3DS, and I haven't tried switching between the English-voice and Japanese-voice files by installing one over the other, so if you want to change voices later, tell me how it went.

### What I checked and what I didn't

Checked in Azahar, for both the English-voice and the Japanese-voice file: the file's contents against the build, all three games booting to English (Inazuma Eleven 1 and 2, and the Ogre game), the Task line and Items popup in Inazuma Eleven 2 showing whole, and the saves staying the same after each boot. One note: after I booted the Ogre game from the Azahar game-select screen, the select screen's own file (`Menu.sav`) had changed, because it remembers which game you picked last. The Ogre save itself was the same.

Not checked: a real 3DS, installing it through Azahar's Install CIA menu (I put the files into Azahar's folders directly when testing), a cartridge copy, and listening to the voices and the title music (I only had the screen, so I can't say yet which voices play). Whether HOME shows the English extra-data icon after this install is also unchecked.

## Route 3: Luma pack

Luma3DS can load replacement game files from the SD card in place of the ones inside the game (Luma calls this game patching). This pack is a folder of those files. You copy it to the SD card and Luma3DS uses it when the game starts. Nothing is installed and your game isn't modified.

### What you need

- A 3DS with Luma3DS and the Japanese game (base v2.5.0, the eShop version) installed.
- Room on the SD card for one pack (see the table), plus the download.
- Two choices to make. First the voices, then which update you have.

| Voices | Your game | Pack | Files | Unzipped size (bytes) |
|---|---|---|---:|---:|
| English (default) | No update installed | IE123_EN_luma_base.zip | 1,233 | 2,436,140,748 |
| English (default) | v1.4.0 update installed | IE123_EN_luma_with_update.zip | 1,233 | 2,436,140,748 |
| Japanese | No update installed | IE123_EN_luma_base_jpvoices.zip | 8 | 2,021,708,412 |
| Japanese | v1.4.0 update installed | IE123_EN_luma_with_update_jpvoices.zip | 8 | 2,021,708,412 |

The "no update" and "update" packs look the same from outside, but they're built for different game code. The wrong one won't work properly. If you aren't sure, open FBI and check whether the game has an update listed. The English pack has far more files because the English voices are loose sound files; the Japanese pack keeps the voices that are already in your game. The zip sizes and hashes are in Sizes and hashes below.

### Install it

1. Check the zip's size and SHA-256 against Sizes and hashes below.
2. Don't use this together with Route 2. If you installed the Route 2 update, don't add this pack, and if you want Route 2 later, remove this pack first.
3. Unzip the pack onto the SD card, so the files end up in `SD:\luma\titles\00040000000BB800\` (a `code.ips` file and a `romfs` folder inside). Merge it with the `luma` folder that's already there; don't replace the whole folder. If an older English test pack for this game is already in that folder, delete it first.
4. In Luma3DS, turn on "Enable game patching". Hold Select while the console boots to open the Luma configuration, tick it and save.
5. Start the game from its normal icon.

### How to tell it worked

Same as Route 2: English game select and title menu (New Game, Continue, and Multiplayer, or Connect in Inazuma Eleven 3), English field screens and menus. If the game is still Japanese, check three things: game patching is on, the folder name is exactly `00040000000BB800`, and you took the pack that matches your update status. Then tell me.

### Going back

Delete the folder `SD:\luma\titles\00040000000BB800`. The game goes back to Japanese and nothing else changes.

### What I checked and what I didn't

Checked in Azahar, with the same folder layout Luma uses: the no-update pack on a game with no update, and the update pack on a game with the v1.4.0 update, for both English and Japanese voices. In all four, all three games reached English title screens, the Inazuma Eleven 2 Task line, Items popup and Special Moves names showed whole, and Azahar's log showed every file in the pack being picked up (and, for the Japanese pack, no sound files being replaced). I couldn't judge the voices themselves, only the screen.

Not checked: a real 3DS and real Luma3DS. That matters more here than for the other routes, because I couldn't confirm which game-ID folder Luma uses when the update is installed, or that it replaces the update's own files. If it doesn't, the update pack would show English text but miss a few fixes, or do nothing at all. I also haven't seen how Luma copes with the English pack's 1,233 loose files on a slow SD card.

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
| Tested on a console | no | no | no |

- **Banner and Manual.** Route 2's update carries no banner file, and the HOME Manual is read from the base game, which this update doesn't change. Route 3's pack holds no banner or Manual file, because HOME reads those, not the running game. So on Routes 2 and 3 I expect the banner and Manual to stay as they are on your Japanese game. I haven't seen HOME on those two routes (I couldn't reach it in my tests), so that's what I expect, not what I've seen. Use Route 1 if you want them English.
- **The English extra-data title (Route 3).** HOME's Data Management only shows the English title for extra data created after the pack is in place. An old extra-data save keeps its Japanese title.

## Sizes and hashes

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| Base game, encrypted CIA (v2.5.0), the dump to start from | 1,914,782,720 | abbc2603f7c1cabb07a33adcaf6d77aca214a403822ec2a6745c94cfe8494da2 |
| Base game after decrypting on the PC | 1,914,769,408 | varies, see the note below |
| Update, encrypted CIA (v1.4.0), the dump to start from | 9,855,936 | 21088b326ca4971d5b534114a463c332bb5cef758b7c3749d8cf004cd1f93c19 |
| Update after decrypting on the PC | 9,855,936 | varies, see the note below |
| IE123_EN_base.xdelta | 950,012,998 | 63ba4f2db30296f529e7b450b5b128879914552801df5dbb4f0991671f1900a6 |
| IE123_EN_base_jpvoices.xdelta | 727,437,406 | 57430c840fff6b8d7a3b0b071fa8c3c268848eb3f62ebbd5df837d317777133e |
| IE123_EN_update.xdelta | 4,854,225 | f3872bdec0bb0d9eb1b4d17a31957373883de1f82bebc391ae2cb8f3e18f6cfc |
| IE123_EN_update_jpvoices.xdelta | 4,854,283 | 2c0987b69e1282c73501209a0138ee07024bdaf2b0fc9e87f496318f6a60d4cc |
| Patched base, English voices (.cci) | 2,636,898,304 | 9dc6946b54c1dca0242d3ab62a047f9f090844ff2cb2164e523d3ef9ed2cc92c |
| Patched base, Japanese voices (.cci) | 2,625,609,728 | 64699123f0fe74508a5972b89882a781be9cdc5a9478a0120f6ccb93921a4e3e |
| Patched update, English voices (.cia) | 9,855,936 | 4dd59cfbf22bc246127bfef40b59636c029afaefa20af9887d62799d6b053ee4 |
| Patched update, Japanese voices (.cia) | 9,855,936 | e767045643f59350558a1a1a117bf77f084441b9faab84dfbb010a8470b3a7d4 |
| Route 2, English voices, download: IE123_EN_update_v1.5.0.7z | 1,942,143,943 | 44ab74488ddad63fc9be307752257c1434df6889733aa298fcbdc6269964637e |
| Route 2, Japanese voices, download: IE123_EN_update_v1.5.0_jpvoices.7z | 1,936,948,212 | 10e603107fe7d29a99eaf75ade224870d30645e12de58203794e2ed81f4a978d |
| Route 2, English voices: IE123_EN_update_v1.5.0.cia | 2,636,731,328 | 43ab4c2e24b423f990b28032f245956f9c5bdeb28b4f9a13de4160cb24dbe99a |
| Route 2, Japanese voices: IE123_EN_update_v1.5.0_jpvoices.cia | 2,625,348,544 | 041895e6f19b2fdf7b5c371b024a9e2a0c6369d013c185bbfe7360a4e864bd82 |
| Route 3, English voices, no update: IE123_EN_luma_base.zip | 2,041,874,936 | 81a3781e2b9bfd8fa2b8dcc6d05e984a7ed5120328567d841eb78ea5d0cc2452 |
| Route 3, English voices, update installed: IE123_EN_luma_with_update.zip | 2,041,875,034 | 35b633c1b9563bcb1b739dd111a9e2ba286849d217ea386fdc8d1bdbff74e3b6 |
| Route 3, Japanese voices, no update: IE123_EN_luma_base_jpvoices.zip | 1,679,505,176 | 04e9fdddfda0a361d77022aac655fdaa20592f33c4d548edcfcc36c98712f421 |
| Route 3, Japanese voices, update installed: IE123_EN_luma_with_update_jpvoices.zip | 1,679,505,277 | 1cced2bb5a7316d41559de5e830488766873ef8c1b7f4e090a58c5ee46a37296 |

The rows down to the patched update files are for Route 1. The last eight are for Routes 2 and 3.

- The decrypted base file's hash won't match anyone else's, and that's expected. Two decrypts of the same CIA differ in a few bytes near the start of the file, and the patch is built to ignore them. Check the encrypted CIA instead, then let the patch tool do the rest. The output hash is the real check.
- The decrypted update works the same way. Its hash changes every time you decrypt it, even from the same CIA, so check the encrypted update's hash instead. The update patch takes either the encrypted or the decrypted update, and the output hash is the real check.
- The patched `.cci` is bigger than 2 GiB. Azahar opens it fine.

For Route 3, check the unzipped folder too. The big game file `romfs\archive.fa` is the same in both English packs and the same in both Japanese packs:

| Inside the pack | Size (bytes) | SHA-256 |
|---|---:|---|
| English voices, `romfs\archive.fa` | 2,011,472,248 | b1b7b061e2e8268fab50e4a4b1fd404a3e9b44ef28ab6ceb0789ff17b57eaf90 |
| Japanese voices, `romfs\archive.fa` | 2,013,242,696 | f2547a29e7800da37c39efd52f840b05c94b3d66158651d6307610d0328fc53b |

Each unzipped English pack is 1,233 files and 2,436,140,748 bytes. Each unzipped Japanese pack is 8 files and 2,021,708,412 bytes. The "no update" and "update" versions of a pack differ in `code.ips` and four `.cro` files and the `static.crr` file, which is why you can't swap them.

To check a file in Windows PowerShell:

```
(Get-Item .\yourfile.cci).Length
Get-FileHash .\yourfile.cci -Algorithm SHA256
```

## If it doesn't work

The first five are about Route 1, patching your dump.

- **"target window checksum mismatch" (Route 1).** Almost always the source file, not the patch. The usual cause is a dump decrypted or trimmed in GodMode9: same size, different bytes, and the PC decryptor can't repair it afterwards. Dump it again as an encrypted CIA (Build CIA (legit)) and decrypt it on the PC.
- **Build CIA (standard) was used instead of (legit) (Route 1).** It decrypts while building, so it lands in the same trap.
- **A cartridge dump or a different version (Route 1).** Cartridge dumps aren't supported in this build. Use the eShop v2.5.0 base and the v1.4.0 update.
- **Mixed voices (Route 1).** Use the update patch with the same voices as the base patch (English with English, Japanese with Japanese). Mixing them isn't tested.
- **Old xdelta3 (Route 1).** Version 3.2.0 is what I used.
- **Wrong region or edition.** This is for the Japanese compilation only.
- **Route 2: the file won't install on a console.** The file isn't signed, so the console needs Luma3DS (the usual 3ds.hacks.guide setup). Or use Azahar.
- **Route 2: the game stays Japanese.** Check the file's size and SHA-256 first, then that no `code.ips` or old test folder for this game is left on the SD card. Tell me your 3DS model, firmware and how you installed it. To undo it, see Going back.
- **Route 3: the game stays Japanese.** Game patching is off, the folder name isn't exactly `00040000000BB800`, or you took the wrong pack for your update status.
- **Routes 2 and 3 together.** Not supported. Undo one before using the other.

If you're stuck, open an issue and tell me which route you used. For Route 1, also tell me how you dumped the game and the size in bytes of your decrypted file. Those two usually sort it.

## Testing status

Finished: every patch rebuilds its target byte for byte from my own dump, from a second independent decrypt, and from copies with the file header scrambled. The patched game boots all four titles (Inazuma Eleven 1, 2, and 3 Ogre and Spark) to English menus in Azahar. The HOME Menu banner, icon and Manual are English inside the patched file (I checked the file, not HOME itself).

Not tried yet: a real 3DS, and dumps from any console but mine. Until a tester reports back, it's tested on Azahar only. If you try it on a console, please tell me your 3DS model, its firmware version and whether you installed the update. The encrypted hashes in the table come from one console, so if you're one of the first to try it, please also tell me your encrypted base CIA's SHA-256, whether it matches or not.

Routes 2 and 3 are new in this build and were tried on Azahar only, with both English and Japanese voices, and on Route 3 with both the no-update and the update pack. If you use one of them, please tell me which one, your console and how it went. A report from a real 3DS is the most useful thing you can send.

If you hit a crash, garbled text or a line that doesn't fit its box, I'd like to hear about it. A screenshot and where in the game it happened is plenty.

## Please check these if you get there

I don't have saves that far in, a second console or a real 3DS, so I haven't seen these. If you get there, please tell me how they look:

- Later Inazuma Eleven 1: a match with a goal shout, half time, the second half or extra time, the Items rows and Play Records.
- Later Inazuma Eleven 2: the training result labels and the Friends page.
- Inazuma Eleven 3 (Ogre and Spark) past the first chapter: the team screens, the pre-match team intros, Substitution, Continue after a lost match, a team of 11 or more players, the Spark Premium Link screen and the Spark Extras.
- A save from the unpatched Japanese game, on any of the three: whether the first screen after Continue shows the English place name and Task line.
- Inazuma Eleven 3 Bomber: it shares its files with Spark and its title and opening are in English, but nobody has played further on it yet.
- Inazuma Eleven 2 Blizzard: it shares its files with Firestorm and its opening is in English, but nobody has played further on it yet.
- The Ogre Info, Records and Album pages.
- The names on the match screen in the bigger font, especially letter pairs like "co", "as" and "ea". They should sit close without touching.
- Anything over local wireless with a second console: hosting, joining, trading, team plates on linked screens and the result screens, in all three games.
- StreetPass.
- A real 3DS: whether all three games boot, whether the HOME Menu banner and HOME Manual look right, and the team names and Objective line before an Inazuma Eleven 2 match.

## Known problems

- In Inazuma Eleven 1 and 2, names longer than about six letters get cut short on the VS plate before a duel.
- On Inazuma Eleven 2 field screens, a few letter pairs in the name boxes run into each other.
- A few words in the small font have a slightly loose gap between two letters.
- A few small Inazuma Eleven 2 menu labels (in formation, team edit and the exit menu) may still be Japanese.
- The name-entry keyboard in Inazuma Eleven 3 has no accent key yet.
- On Inazuma Eleven 2's Special Moves screen, the name in the box between the arrows can lose the right edge of its last letter when the name is eight letters long, so Bookworm can look like Bookworn. I haven't seen that one in the game yet. A name like Edmonds can also show as Edmond in the same box. If you see either, a screenshot helps.
- On Inazuma Eleven 3, a few long names are shortened to fit, like "Stonew'l".
- Routes 2 and 3: I haven't seen the HOME Menu banner or HOME Manual in English on these routes, and I don't expect them to change. Use Route 1 if you want them.
- Route 3: the English title in HOME's Data Management only appears for extra data created after you install the pack.
- Routes 2 and 3: I couldn't judge the voices, only the screen.
- Route 1: I checked the English HOME banner, icon and Manual inside the patched game file, but I haven't seen them in HOME on a real 3DS. If yours looks wrong, tell me what you see.

## Credits

- luishidalgoa, for the Spanish patch for this compilation (inazuma-eleven-123-spanish), and its English fork by cyrilistuff (inazuma-eleven-123-english). They're the starting point for the text tools and the file layout. luishidalgoa agreed on their issue 110 that forks and glossary reuse are fine with credit.
- The Spanish v3.0 team: the title banner pieces in the first game's menu come from their work.
- Official English text, pictures and audio from the European and American releases and the DS versions are the reference wherever this patch matches them.
- GodMode9, Batch CIA 3DS Decryptor, xdelta3, makerom, Luma3DS, FBI and Checkpoint.
- The tooling was written with LLM assistance (Claude, through Claude Code).

This is a fan project. It isn't affiliated with or endorsed by Level-5 or anyone who owns the game.
