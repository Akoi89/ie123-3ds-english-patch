# Inazuma Eleven 1, 2, 3!! English patch (3DS), tester build 2

An unofficial English patch for the Japanese 3DS compilation that has Inazuma Eleven 1, 2 and 3!! (the Ogre and Spark versions of the third game) in one title. The English is British, and I've tried to match the official English releases wherever they exist. This download has no game data in it, only patches.

This is the second build I'm handing to testers. It fixes new games of Inazuma Eleven 1 and 3 getting stuck before the first text box in build 1, so if you have build 1, redo your route with these files. Your saves carry over. It's been tested on the Azahar emulator only, so real 3DS reports are wanted. Problems and screenshots go to the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues).

## What you need

- Your own copy of the game, the eShop version: base v2.5.0 plus the v1.4.0 update. That's the only combination I've tried. Cartridge dumps aren't supported yet.
- Azahar, or a 3DS with Luma3DS (and FBI for Routes 1 and 2).
- **Route 1 only: an encrypted GodMode9 dump, decrypted on your PC.**
  - In GodMode9, build the CIA with **Build CIA (legit)**. Don't pick Build CIA (standard), because that one decrypts while it builds.
  - Decrypt the base game CIA on the PC with Batch CIA 3DS Decryptor.
  - GodMode9's own decrypt or trim gives a file of exactly the right size with different bytes. The patch then fails with "target window checksum mismatch", and running the PC decryptor on that file afterwards doesn't fix it.
  - A matching file size proves nothing. Only the hash does.
- Routes 2 and 3 need no dump and no decrypting.

## Which route?

You only need one.

- **Route 2** if you have the Japanese game installed with the v1.4.0 update and want the least work: one download, one install.
- **Route 3** if you're on a real 3DS with Luma3DS and want something you can delete in ten seconds. It's the least tested of the three on a console.
- **Route 1** if you can dump your own game and want everything English, including the HOME banner and Manual. It's the only route that has them.

Don't combine routes. Routes 2 and 3 change the same game files, so use one or the other. If you move from one to the other, undo the first (its Going back section in the [install guide](INSTALL.md)) before you start the second.

## Which file do I download?

The files are on the [Releases page](https://github.com/Akoi89/ie123-3ds-english-patch/releases). Pick the voices: **English voices (the default)**, or **Japanese voices** (the original voices, credits song and credits length). Then take the row for your route.

| Route | English voices | Japanese voices |
|---|---|---|
| 2. Install-over update | `IE123_EN_update_v1.5.0.7z` | `IE123_EN_update_v1.5.0_jpvoices.7z` |
| 3. Luma pack | `IE123_EN_luma_with_update.zip` | `IE123_EN_luma_with_update_jpvoices.zip` |
| 1. Patch your dump (you need both files) | `IE123_EN_base.xdelta` and `IE123_EN_update.xdelta` | `IE123_EN_base_jpvoices.xdelta` and `IE123_EN_update_jpvoices.xdelta` |

Every route needs Nintendo's v1.4.0 update installed. To check on a 3DS, open FBI, go to Titles (not SD) and find the game. It should have two entries. Highlight each one and read its Title ID and Version on the top screen:

- Base game: Title ID 00040000000BB800
- Update: Title ID 0004000E000BB800, Version 1088 (1.4.0)

If there's no update entry, or its version is lower than 1088 (1.4.0), install Nintendo's v1.4.0 update first. In Azahar, you install the update with File, Install CIA.

## The steps

Full walkthroughs, with the commands, are in the [install guide](INSTALL.md).

**Route 2, install-over update** ([full steps](INSTALL.md#route-2-install-over-update-cia))

1. Make sure Nintendo's v1.4.0 update is installed (see the FBI check above). Unpack the `.7z` on a PC (7-Zip, or File Explorer on Windows 11) to get the `.cia` file inside; FBI can't install the `.7z` itself. You need about 2.7 GB free. The `.cia` is numbered v1.5.0, so it installs over your v1.4.0 update.
2. Remove any Luma game-patching folder for this game from the SD card.
3. On a 3DS, back up your save with Checkpoint first.
4. Azahar: File, Install CIA. 3DS: open FBI and choose Install CIA, over the game you already have.
5. Start the game from its normal icon. The game select screen comes first and should say `Test  2` in the bottom right corner. If it still says Ver.1.1, the update didn't apply. Pick a game: its title screen should be in English (New Game, Continue). On a 3DS you can also check in FBI: in Titles, highlight the update entry (Title ID 0004000E000BB800), and its version on the top screen should now say 1104 (1.5.0).
6. If the menus are still Japanese, the update entry is missing, or its version still says 1088 (1.4.0), the patch didn't apply. Tell me on the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues) which route you used, which device (for example New 3DS, Old 3DS, 2DS or Azahar), and what FBI or Azahar said at the end of the install.

**Route 3, Luma pack** ([full steps](INSTALL.md#route-3-luma-pack))

1. Unzip the pack onto the root of the SD card. The zip already holds the `luma/titles/00040000000BB800` folders, so the files land in the right place. Merge it with the `luma` folder that's already there; don't replace the whole folder. You need about 2.4 GB free for English voices, 2.0 GB for Japanese.
2. In Luma3DS, turn on Enable game patching (hold Select while the console boots).
3. Start the game from its normal icon.
4. To undo it, delete the `00040000000BB800` folder.

**Route 1, patch your dump** ([full steps](INSTALL.md#route-1-patch-your-dump-xdelta))

1. Dump the base game and the v1.4.0 update with GodMode9 as encrypted CIAs (Build CIA (legit)), and copy them to your PC.
2. Decrypt the base CIA with Batch CIA 3DS Decryptor. The update doesn't need decrypting.
3. Apply the base patch and the update patch with xdelta3 (the same voices for both).
4. Check the outputs against the [hashes page](HASHES.md).
5. In Azahar, install the patched update and open the patched game. For a real 3DS, the install guide shows how to turn it into a CIA for FBI (back up your save with Checkpoint first).

If something goes wrong, see [Troubleshooting](TROUBLESHOOTING.md).

## Known problems

- Names longer than about six letters get cut short on the VS plate before a duel in Inazuma Eleven 1 and 2, and a few long names in Inazuma Eleven 3 are shortened.
- On Inazuma Eleven 2 field screens, a few letter pairs in the name boxes run into each other, and a few words in the small font have a slightly loose gap between two letters.
- A few small Inazuma Eleven 2 menu labels may still be Japanese.
- The name-entry keyboard in Inazuma Eleven 3 has no accent key yet.
- If you continue a save from the unpatched Japanese Inazuma Eleven 1 or 3, the place name and Task line start in Japanese and switch to English as you play.
- On Routes 2 and 3 I expect the HOME banner and Manual to stay Japanese, though I haven't seen HOME on them. I could only check the screens there, so I haven't heard the voices on those routes yet.

The full list, and what I'd like testers to look at, is on the [testing page](TESTING.md). Sizes and hashes for every file are on the [hashes page](HASHES.md).

## Credits

- luishidalgoa, for the Spanish patch for this compilation (inazuma-eleven-123-spanish), and its English fork by cyrilistuff (inazuma-eleven-123-english). They're the starting point for the text tools and the file layout. luishidalgoa agreed on their issue 110 that forks and glossary reuse are fine with credit.
- The Spanish v3.0 team: the title banner pieces in the first game's menu come from their work.
- Official English text, pictures and audio from the European and American releases and the DS versions are the reference wherever this patch matches them.
- GodMode9, Batch CIA 3DS Decryptor, xdelta3, makerom, Luma3DS, FBI and Checkpoint.
- The tooling was written with LLM assistance (Claude, through Claude Code).

This is a fan project. It isn't affiliated with or endorsed by Level-5 or anyone who owns the game.
