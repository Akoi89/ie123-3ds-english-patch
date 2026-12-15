# Inazuma Eleven 1, 2, 3!! English patch (3DS), version 5

An unofficial English patch for the Japanese 3DS collection with Inazuma Eleven 1, 2 and 3!!. It translates all three games, including Firestorm, Blizzard, Spark, Bomber and Ogre, into British English and follows the official English releases wherever they exist. The download has no game data in it, only patches, so you need your own copy of the game.

**New here?** Check [what you need](#what-you-need), [pick a route](#which-route), [download one file](#which-file-do-i-download) and follow [its steps](#the-steps). Full walkthroughs are in the [install guide](INSTALL.md).

## What you need

- The **eShop** version of the game: base v2.5.0 plus the v1.4.0 update. That's the only combination I've tried. Cartridge dumps aren't supported yet.
- A 3DS with Luma3DS, or the Azahar emulator. Routes 1 and 2 on a console also need FBI.
- **Route 1 only: an encrypted GodMode9 dump, decrypted on your PC.**
  - In GodMode9, build the CIA with **Build CIA (legit)**. Don't pick Build CIA (standard), because that one decrypts while it builds.
  - Decrypt the base game CIA on the PC with Batch CIA 3DS Decryptor.
  - GodMode9's own decrypt or trim gives a file of exactly the right size with different bytes. The patch then fails with "target window checksum mismatch", and running the PC decryptor on that file afterwards doesn't fix it.
  - A matching file size proves nothing. Only the hash does, so check your encrypted dump against the table at the bottom before you decrypt it.
  - A "target window checksum mismatch" almost always means the dump was decrypted the wrong way, not that the patch is broken.
- Routes 2 and 3 need no dump and no decrypting.

## Which route?

You only need one.

| You want | Use | What it does | Dump and PC patching? |
|---|---|---|---|
| The least work | **Route 2** | One download, one install over your game | No |
| Something you can delete in ten seconds | **Route 3** | A folder Luma3DS or Azahar loads over the game | No |
| Everything English, HOME banner and Manual too | **Route 1** | You patch your own dump | Yes |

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

**Route 2, install-over update** ([full steps](INSTALL.md#route-2-install-over-update-cia))

1. Make sure Nintendo's v1.4.0 update is installed (see the FBI check above). Unpack the `.7z` on a PC (7-Zip, or File Explorer on Windows 11) to get the `.cia` file inside; FBI can't install the `.7z` itself. You need about 2.7 GB free for the installed game. The `.cia` is numbered v1.5.0, so it installs over your v1.4.0 update.
2. Remove any Luma game-patching folder for this game from the SD card.
3. On a 3DS, back up your save with Checkpoint first.
4. Azahar: File, Install CIA. 3DS: open FBI and choose Install CIA, over the game you already have.
5. Start the game from its normal icon. The game select screen comes first and should show a version that starts with `v5` in the bottom right corner. If it still says Ver.1.1, the update didn't apply, and if it shows an older test number, you're still on an old file. Pick a game: its title screen should be in English (New Game, Continue).
6. If the menus are still Japanese, the update entry is missing, or its version in FBI still says 1088 (1.4.0), the patch didn't apply. Tell me on the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues) which route you used, which device (for example New 3DS, Old 3DS, 2DS or Azahar), and what FBI or Azahar said at the end of the install.

**Route 3, Luma pack** ([full steps](INSTALL.md#route-3-luma-pack))

On a real 3DS, use the base pack, whether or not the v1.4.0 update is installed. The console doesn't use that update with this base game, so it runs the base game's code, and the base pack is built for that. In Azahar, use the with_update pack if the update is installed and the base pack if it isn't. The wrong pack can crash.

1. On a 3DS, unzip the pack onto the root of the SD card. The zip already holds the `luma/titles/00040000000BB800` folders, so the files land in the right place. Merge it with the `luma` folder that's already there; don't replace the whole folder. You need about 2.5 GB free for English voices, 2.1 GB for Japanese.
2. In Azahar the files go somewhere else, so follow the [install guide](INSTALL.md#install-it-1) instead of unzipping the whole pack.
3. On a 3DS, turn on Enable game patching in Luma3DS (hold Select while the console boots).
4. Start the game from its normal icon.
5. To undo it, delete the `00040000000BB800` folder.

**Route 1, patch your dump** ([full steps](INSTALL.md#route-1-patch-your-dump-xdelta))

1. Dump the base game and the v1.4.0 update with GodMode9 as encrypted CIAs (Build CIA (legit)), and copy them to your PC.
2. Decrypt the base CIA on the PC with Batch CIA 3DS Decryptor, then check the result against the [sizes and hashes](#sizes-and-hashes). The update doesn't need decrypting. If the hash is different, don't patch it; dump again.
3. Apply the base patch and the update patch with xdelta3 (the same voices for both).
4. Check the outputs against the [sizes and hashes](#sizes-and-hashes).
5. In Azahar, install the patched update and open the patched game. For a real 3DS, the install guide shows how to turn it into a CIA for FBI. Back up your save with Checkpoint first.

## Updating from a tester build

Every route has new files. Route 1 needs both patches again, from your original dumps. Route 2 needs the new file installed over the old one. Route 3 needs the old folder deleted and the new pack unzipped. Your saves carry over. What changed is on the [change list](CHANGES.md).

## How tested it is

Finished: every patch rebuilds its target byte for byte from my own dump, from a copy with the file header scrambled, and from a fresh decrypt. The files of every route have been installed and started on the Azahar emulator with both voice sets, and I've looked at the changes on screen wherever a save reached them.

On a real 3DS (my original 3DS, eShop base v2.5.0), the English-voice install-over update from a late build of version 5 installed and started, and the recruit scene that used to crash a console played through. That is the only real 3DS run of this version so far. The Japanese-voice files, the Luma packs and the patch-your-own-dump route haven't been run on a console yet, and the last small changes came after that run. Earlier builds have been on my original 3DS too.

Cartridge copies aren't supported, and I don't have a second console, so most local wireless and StreetPass screens haven't been seen on real hardware. If you play it, I'd like to hear how it goes, including if it just works. Screenshots and problems go to the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues), and the [testing page](TESTING.md) lists what I'd most like someone to look at.

## Known problems

Most of the game is finished and these are the rough edges I know about. If you hit one of them, or one that isn't here, I'd like to hear about it.

- A few words in the small font can still have a slightly loose gap between two letters, and the same goes for a few letters on Inazuma Eleven 1's player card. The spacing was reworked for version 5 and I'm still waiting to see how it looks on a real 3DS.
- In dialogue, the letters "a" and "t" sit a little further apart than most pairs. The official English release spaces them the same way.
- A few Yes, No and OK buttons may still have a wide gap in the middle. I fixed every one I could find and look at, but some sit on screens that need a second console or a late save, and I couldn't reach them.
- In Inazuma Eleven 2's blog, a player's name or nickname can have a slightly wide gap before a "k", as in Shopkeeper or Bookworm.
- Two Inazuma Eleven 2 help pictures (the team match screens) show Japanese team names inside their screenshot. The rest of those pictures are English.
- The captions in Inazuma Eleven 3's promo videos (the ones in the bonus menu) are part of the video and are still Japanese.
- I've seen the fix for long special-move names on the bonus screen after a match in Inazuma Eleven 1 and 2. Inazuma Eleven 3 and the Japanese-voice files use the same fix, but I've only checked those by running the code, not by seeing the screen.
- A few long names in Inazuma Eleven 3 use the short forms from the official European release.
- Some Inazuma Eleven 2 pictures on the local wireless and StreetPass screens may still be Japanese. The ones a single console reaches are English; the rest need a second console, so I haven't seen them.
- Accented letters in a name take the room of two ordinary letters, and a name with one shows odd characters on a game without this patch, over wireless included. Team names can't have them.
- If you continue a save from the unpatched Japanese Inazuma Eleven 1 or 3, the place name and Task line should be English straight away. I've only seen that on one Inazuma Eleven 1 test save.
- On a real 3DS, use Route 3's base pack. The with_update pack is for Azahar with the update installed, and on a console it can crash right after the Inazuma Eleven 1 opening video.
- One tester's Azahar crashed right after the opening song on Route 3, and Route 2 booted fine on the same setup. I haven't been able to make it crash here. If Route 3 crashes in Azahar for you, undo it and use Route 2.
- A tester's console once crashed when choosing side tackle in the first Inazuma Eleven 1 match, on an early build where the console was skipping my update. I expect it's gone, but I haven't checked, so please tell me if it still happens.
- On Routes 2 and 3 the HOME banner and Manual stay Japanese. I've seen that on Route 3 on an original 3DS, and I expect the same on Route 2.

## If something goes wrong

- **"target window checksum mismatch" (Route 1).** It's almost always the source file, not the patch: the dump was decrypted the wrong way, usually with GodMode9's own decrypt or trim, which gives a file of the right size with different bytes. Dump again as an encrypted CIA (Build CIA (legit)), decrypt it on the PC, and check the hash.
- **The game stays Japanese (Route 2).** Check the file's size and SHA-256, and remove any Luma folder for this game from the SD card.
- **The game stays Japanese (Route 3).** Check that game patching is on, the folder is named exactly `00040000000BB800`, and you have the right pack.
- **It crashes on Route 3.** On a console, use the base pack, not the with_update one.

Everything else is on the [troubleshooting page](TROUBLESHOOTING.md).

## StreetPass players

Some players in all three games only unlock through StreetPass. If your 3DS has the Homebrew Launcher, my [StreetPass Tool](streetpass_tool/README.md) unlocks all of them without anyone to pass. It only changes the StreetPass count in your save, and it can back the save up first. It has [its own release](https://github.com/Akoi89/ie123-3ds-english-patch/releases/tag/streetpass-tool-1.0).

## Sizes and hashes

Sizes are in bytes. The other checks (the big file inside the Route 3 packs, and how to run them) are on the [hashes page](HASHES.md).

Your own dumps, before patching (Route 1):

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| Base game, encrypted CIA (v2.5.0) | 1,914,782,720 | abbc2603f7c1cabb07a33adcaf6d77aca214a403822ec2a6745c94cfe8494da2 |
| Base game after decrypting on the PC | 1,914,769,408 | varies from one decrypt to the next |
| Update, encrypted CIA (v1.4.0) | 9,855,936 | 21088b326ca4971d5b534114a463c332bb5cef758b7c3749d8cf004cd1f93c19 |

The files on the release page:

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| IE123_EN_base.xdelta | 951,240,765 | 5fcd50248778f2424fc90c3efaf5f0ab9f21ecae8d47524b5b48a7bf7a1775f6 |
| IE123_EN_base_jpvoices.xdelta | 728,628,106 | 866b5df8c5f900bb1e7f2aa24327475669b27c84c02d3b91ebb026ddfac9bf2d |
| IE123_EN_update.xdelta | 4,861,689 | 62c5a0d986a5c12b2a3e958f3c58d82bb1fa4b4f39291c547059ecc9d0c88f3e |
| IE123_EN_update_jpvoices.xdelta | 4,861,682 | ea9fc4c3457a00045627612d1fcc5e204fa3ac790e1ed31a4d3be1f1b6a11d86 |
| IE123_EN_update_v1.5.0.7z | 1,943,582,509 | 8b6d1e8b321c0d655ce1db7a6fe57da33c4542a6a3b02d93c2c29aa42cd76f02 |
| IE123_EN_update_v1.5.0_jpvoices.7z | 1,934,630,718 | 796ae0e2830fa8583ce3330a7b529cf01d23c3a770db9f493da82c732d07f000 |
| IE123_EN_luma_base.zip | 2,042,872,128 | 1e53958120420fb61cd2b158fade617372a95277f16c10db0d1e88b6c7db124d |
| IE123_EN_luma_base_jpvoices.zip | 1,680,532,565 | d5b325d04480d62bfc8aa277513e1438208ba33bb00b6944afe2dda2ab47fb33 |
| IE123_EN_luma_with_update.zip | 2,042,872,606 | 983df11ee999aa58a06775466faa0655892ab39b4337b042aee983601c814f67 |
| IE123_EN_luma_with_update_jpvoices.zip | 1,680,533,043 | 8c0957eda3b69cf6b56e9fa51d2bae4b66c6cd08315b9798b26443773a6893c9 |

The two .7z files each hold one .cia, named IE123_EN_update_v1.5.0.cia and IE123_EN_update_v1.5.0_jpvoices.cia. Check the .cia after unpacking against the "Route 2 .cia" rows below.

What you should end up with:

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| Patched base, English voices (.cci) | 2,643,271,680 | e52fe16740bb0667a0f78862b5c1707c36949220771b3931881407a2e99d7a32 |
| Patched base, Japanese voices (.cci) | 2,631,983,104 | a305c990eec827d56a18a14fee4ff19223497624d0e8029d81d7c54eb6da255e |
| Patched update, English voices (.cia) | 9,868,224 | e0eca13288bfec427215ab1fb4fba5d232b0ad7dea7dc94e313c1b0b8db8f63e |
| Patched update, Japanese voices (.cia) | 9,868,224 | 024461e8ba422a14cc126613942b929daf7c41b7d51f1f8a468c17eee3731dd5 |
| Route 2 .cia inside the .7z, English voices | 2,643,104,704 | 489e456129427c44a1aaf21e06e6c81054d6027be1d8c2151949a9842270aedd |
| Route 2 .cia inside the .7z, Japanese voices | 2,631,717,824 | b46ab30ad39b011bb45451e1e8748f1555a429147da09abeafb769774cc43991 |

## Credits

- luishidalgoa, for the Spanish patch for this compilation (inazuma-eleven-123-spanish), and its English fork by cyrilistuff (inazuma-eleven-123-english). They're the starting point for the text tools and the file layout. luishidalgoa agreed on their issue 110 that forks and glossary reuse are fine with credit.
- The Spanish v3.0 team: the title banner pieces in the first game's menu come from their work.
- Official English text, pictures and audio from the European and American releases and the DS versions are the reference wherever this patch matches them.
- GodMode9, Batch CIA 3DS Decryptor, xdelta3, makerom, Luma3DS, FBI and Checkpoint.
- The tooling was written with LLM assistance (Claude, through Claude Code).

This is a fan project. It isn't affiliated with or endorsed by Level-5 or anyone who owns the game.
