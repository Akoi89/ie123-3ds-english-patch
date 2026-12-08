# Inazuma Eleven 1, 2, 3!! English patch (3DS), tester build 2.1

An unofficial English patch for the Japanese 3DS compilation that has Inazuma Eleven 1, 2 and 3!! (the Ogre and Spark versions of the third game) in one title. The English is British, and I've tried to match the official English releases wherever they exist. This download has no game data in it, only patches.

This is a small hotfix on build 2. On a real 3DS, the console skipped the update in builds 1 and 2. On Route 2 that left the plain Japanese game, and on Route 1 it ran my patched base game on its own, which I'd barely tested. Azahar doesn't check this, so my tests missed it. Build 2.1 fixes it, so if you have build 1 or 2, redo your route with these files (Route 1: just the update patch, Route 2: install the new file over the old one). Since then I've also fixed Route 3 on a real 3DS: consoles need its new base pack, and that one played into the start of all three games on my original 3DS. Your saves carry over. I've tested it on the Azahar emulator, and Routes 2 and 3 with English voices on one original 3DS, so more reports from consoles are wanted. Problems and screenshots go to the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues).

Everything the patch changes, and where it follows the official English releases, is on the [change list](CHANGES.md).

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
- **Route 3** if you want something you can delete in ten seconds. It works on a 3DS with Luma3DS and on Azahar, but the pack you need depends on which (see the table below).
- **Route 1** if you can dump your own game and want everything English, including the HOME banner and Manual. It's the only route that has them.

Don't combine routes. Routes 2 and 3 change the same game files, so use one or the other. If you move from one to the other, undo the first (its Going back section in the [install guide](INSTALL.md)) before you start the second.

## Which file do I download?

The files are on the [Releases page](https://github.com/Akoi89/ie123-3ds-english-patch/releases). Pick the voices: **English voices (the default)**, or **Japanese voices** (the original voices, credits song and credits length). Then take the row for your route.

| Route | English voices | Japanese voices |
|---|---|---|
| 2. Install-over update | `IE123_EN_update_v1.5.0.7z` | `IE123_EN_update_v1.5.0_jpvoices.7z` |
| 3. Luma pack, real 3DS | `IE123_EN_luma_base.zip` | `IE123_EN_luma_base_jpvoices.zip` |
| 3. Luma pack, Azahar with the v1.4.0 update | `IE123_EN_luma_with_update.zip` | `IE123_EN_luma_with_update_jpvoices.zip` |
| 1. Patch your dump (you need both files) | `IE123_EN_base.xdelta` and `IE123_EN_update.xdelta` | `IE123_EN_base_jpvoices.xdelta` and `IE123_EN_update_jpvoices.xdelta` |

Routes 1 and 2 need Nintendo's v1.4.0 update installed. Route 3's base pack works on a real 3DS with or without it. To check on a 3DS, open FBI, go to Titles (not SD) and find the game. It should have two entries. Highlight each one and read its Title ID and Version on the top screen:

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

On a real 3DS, use the base pack, whether or not the v1.4.0 update is installed. The console doesn't use that update with this base game, so it runs the base game's code, and the base pack is built for that. In Azahar, use the with_update pack if the update is installed and the base pack if it isn't. The wrong pack crashes.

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

## StreetPass players

Some players in all three games only unlock through StreetPass. If your 3DS has the Homebrew Launcher, my [StreetPass Tool](streetpass_tool/README.md) unlocks all of them without anyone to pass. It only changes the StreetPass count in your save, and it can back the save up first.

## Known problems

- Names longer than about six letters get cut short on the VS plate before a duel in Inazuma Eleven 1 and 2, and a few long names in Inazuma Eleven 3 are shortened.
- On Inazuma Eleven 2 field screens, a few letter pairs in the name boxes run into each other, and a few words in the small font have a slightly loose gap between two letters.
- A few small Inazuma Eleven 2 menu labels may still be Japanese.
- The name-entry keyboard has no accent key yet.
- If you continue a save from the unpatched Japanese Inazuma Eleven 1 or 3, the place name and Task line start in Japanese and switch to English as you play.
- On a real 3DS, Route 3's with_update pack crashes right after the Inazuma Eleven 1 opening video. Use the base pack on a console; the with_update pack is for Azahar with the update installed.
- A tester's console crashed when choosing side tackle in the first Inazuma Eleven 1 match. That was Route 1 with build 2, while the console was skipping my update and running my patched base game on its own. Build 2.1 makes the console use the update, so I expect it's gone, but I haven't checked, so please tell me if it still happens.
- On Routes 2 and 3 I expect the HOME banner and Manual to stay Japanese, though I haven't seen HOME on them. The only voices I've heard on those routes are Route 2's English voices, on one original 3DS.

The full list, and what I'd like testers to look at, is on the [testing page](TESTING.md). Sizes and hashes for every file are on the [hashes page](HASHES.md).

## Credits

- luishidalgoa, for the Spanish patch for this compilation (inazuma-eleven-123-spanish), and its English fork by cyrilistuff (inazuma-eleven-123-english). They're the starting point for the text tools and the file layout. luishidalgoa agreed on their issue 110 that forks and glossary reuse are fine with credit.
- The Spanish v3.0 team: the title banner pieces in the first game's menu come from their work.
- Official English text, pictures and audio from the European and American releases and the DS versions are the reference wherever this patch matches them.
- GodMode9, Batch CIA 3DS Decryptor, xdelta3, makerom, Luma3DS, FBI and Checkpoint.
- The tooling was written with LLM assistance (Claude, through Claude Code).

This is a fan project. It isn't affiliated with or endorsed by Level-5 or anyone who owns the game.
