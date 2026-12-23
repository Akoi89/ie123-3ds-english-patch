# Inazuma Eleven 1, 2, 3!! English patch (3DS), version 6.0

An unofficial English patch for the Japanese 3DS collection with Inazuma Eleven 1, 2 and 3!!. It translates all three games, including Firestorm, Blizzard, Spark, Bomber and Ogre, into British English and follows the official English releases wherever they exist. You need your own copy of the game: Route 1 patches a dump you make yourself, and Routes 2 and 3 go on top of the game you already have installed.

**New here?** Check [what you need](#what-you-need), [pick a route](#which-route), [download one file](#which-file-do-i-download) and follow [its steps](#the-steps). Full walkthroughs are in the [install guide](INSTALL.md).

## What you need

- The **eShop** version of the game: base v2.5.0 plus the v1.4.0 update (Route 3's base pack also works without the update). That's the only game version I've tried. Cartridge dumps aren't supported yet.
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

Don't combine routes. On a real 3DS, a Route 3 pack can crash the game if Route 1 or 2 is installed. If you move from one route to another, undo the first before you start the second. For Routes 2 and 3, follow the Going back section in the [install guide](INSTALL.md). For Route 1, back up your save, then install your own unpatched base game and v1.4.0 update again, and restore the save before you start the game. I haven't tried undoing Route 1 on a console.

## Which file do I download?

The files are on the [Releases page](https://github.com/Akoi89/ie123-3ds-english-patch/releases). Pick the voices: **English voices (the default)**, or **Japanese voices** (the original voices, credits song and credits length). Then take the row for your route.

| Route | English voices | Japanese voices |
|---|---|---|
| 2. Install-over update | `IE123_EN_update_v1.5.0.7z` | `IE123_EN_update_v1.5.0_jpvoices.7z` |
| 3. Luma pack, real 3DS, or Azahar without the v1.4.0 update | `IE123_EN_luma_base.zip` | `IE123_EN_luma_base_jpvoices.zip` |
| 3. Luma pack, Azahar with the v1.4.0 update | `IE123_EN_luma_with_update.zip` | `IE123_EN_luma_with_update_jpvoices.zip` |
| 1. Patch your dump (you need both files) | `IE123_EN_base.xdelta` and `IE123_EN_update.xdelta` | `IE123_EN_base_jpvoices.xdelta` and `IE123_EN_update_jpvoices.xdelta` |

Routes 1 and 2 need Nintendo's v1.4.0 update installed. With the v2.5.0 base game, Route 3's base pack works on a real 3DS with or without it. To check on a 3DS, open FBI, go to Titles (not SD) and find the game. It should have two entries. Highlight each one and read its Title ID and Version on the top screen:

- Base game: Title ID 00040000000BB800, Version 2128 (2.5.0)
- Update: Title ID 0004000E000BB800, Version 1088 (1.4.0), or a higher number if you already have an older version of this patch

For Routes 1 and 2, if there's no update entry, or its version is lower than 1088 (1.4.0), install Nintendo's v1.4.0 update first. In Azahar, you install the update with File, Install CIA. If the base game shows a lower number than 2128 (2.5.0), use Route 2. Installing the update doesn't change that number, Route 1's patch won't accept that base, and Route 3's base pack can crash on a real 3DS as soon as the game starts. Route 2 should work on an older base too, because its update takes priority, but I haven't tried it yet.

## The steps

**Route 2, install-over update** ([full steps](INSTALL.md#route-2-install-over-update-cia))

1. Make sure Nintendo's v1.4.0 update is installed (see the FBI check above). Unpack the `.7z` on a PC (7-Zip, or File Explorer on Windows 11) to get the `.cia` file inside; FBI can't install the `.7z` itself. You need about 2.7 GB free for the installed game. The `.cia` is numbered v1.5.0, so it installs over your v1.4.0 update.
2. On a 3DS, delete the folder `luma/titles/00040000000BB800` from your SD card if it's there. Leftover files in it can crash the game.
3. On a 3DS, back up your save with Checkpoint first.
4. Azahar: File, Install CIA. 3DS: open FBI and choose Install CIA, over the game you already have.
5. Start the game from its normal icon. The game select screen comes first and should show exactly `v6.0`, with nothing after it, in the bottom right corner. `v5.13m` looks newer, but it's the older version 5, so if you see that, the old files are still in use. If it still says Ver.1.1, the update didn't apply, and if it shows an older test number, you're still on an old file. Pick a game: its title screen should be in English (New Game, Continue).
6. If the menus are still Japanese, the update entry is missing, or its version in FBI still says 1088 (1.4.0), the patch didn't apply. Tell me on the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues) which route you used, which device (for example New 3DS, Old 3DS, 2DS or Azahar), and what FBI or Azahar said at the end of the install.

**Route 3, Luma pack** ([full steps](INSTALL.md#route-3-luma-pack))

On a real 3DS, use the base pack, whether or not the v1.4.0 update is installed. The console doesn't use that update with the v2.5.0 base game, so it runs the base game's code, and the base pack is built for that. In Azahar, use the with_update pack if the update is installed and the base pack if it isn't. The wrong pack can crash.

1. On a 3DS, unzip the pack onto the root of the SD card. The zip already holds the `luma/titles/00040000000BB800` folders, so the files land in the right place. Merge it with the `luma` folder that's already there; don't replace the whole folder. You need about 2.5 GB free for English voices, 2.1 GB for Japanese.
2. In Azahar the files go somewhere else, so follow the [install guide](INSTALL.md#install-it-1) instead of unzipping the whole pack.
3. On a 3DS, turn on Enable game patching in Luma3DS (hold Select while the console boots).
4. Start the game from its normal icon.
5. To undo it, delete the `00040000000BB800` folder.

**Route 1, patch your dump** ([full steps](INSTALL.md#route-1-patch-your-dump-xdelta))

1. Dump the base game and the v1.4.0 update with GodMode9 as encrypted CIAs (Build CIA (legit)), and copy them to your PC.
2. Check both encrypted CIAs against the [sizes and hashes](#sizes-and-hashes), then decrypt the base CIA on the PC with Batch CIA 3DS Decryptor. The decrypted file's hash is different every time, so don't compare that one. The update doesn't need decrypting. If the size is right and only the base CIA's hash differs, see step 2 of the [install guide](INSTALL.md#route-1-patch-your-dump-xdelta) before you dump again.
3. Apply the base patch and the update patch with xdelta3 (the same voices for both).
4. Check the outputs against the [sizes and hashes](#sizes-and-hashes).
5. In Azahar, install the patched update and open the patched game. For a real 3DS, the install guide shows how to turn it into a CIA for FBI. Before you install on a 3DS, back up your save with Checkpoint and delete `luma/titles/00040000000BB800` from the SD card if it's there. Installing can remove the save, so restore it with Checkpoint before you start the game.

## Updating from an older version

Every route has new files. Most have the same names as in 5.1, so delete your old downloads first. Route 1 needs both patches again, from your original dumps. Route 2 needs the new file installed over the old one. On a 3DS, delete any Luma folder for this game before Route 1 or 2. Route 3 needs the old folder deleted and the new pack unzipped. Your saves carry over, but on a 3DS back yours up with Checkpoint first. On Route 1, installing the new base game can remove the save, so restore it before you start the game. What changed is on the [change list](CHANGES.md).

## How tested it is

Finished: every patch, applied to my own dump, to a copy with the file header scrambled and to a fresh decrypt, makes exactly the file it should. On the Azahar emulator I started version 5's final files on every route with both voice sets, apart from Route 3's base packs, and over the whole project I've looked at the changes on screen wherever a save reached them.

Version 6.0 is version 5.1 plus the fixes listed under 6.0 on the [change list](CHANGES.md#version-history). On the Azahar emulator I started 6.0's final files with every install option and both voice sets and opened all three games in each. In the English-voice Luma pack I also started a new game in every version and saw "Flash Training Facility" in full on the training screen. On late test versions (before the last rounds of text, picture and save fixes), I played a whole match in Inazuma Eleven 1, Inazuma Eleven 2 (Firestorm) and Inazuma Eleven 3 (Ogre), then saved, restarted and loaded each one. In an earlier test version I saw the question for throwing an item away in Inazuma Eleven 1 and the longer team titles in Inazuma Eleven 2, and I swapped and dismissed players there without losing anyone else. I checked the new scouting and recruiting lines in the files but haven't seen them come up in play. On my original 3DS I ran 6.0's English-voice install-over update (Route 2) on top of Route 1's patched base game. I walked around in all three games, and saved and loaded, and everything my saves could reach worked. Then I deleted the update and opened all three games again on the patched base game alone. On a console, I haven't run 6.0 with the Japanese voices, with Route 1's patched update or on Route 3 yet, and I haven't played it for long.

Version 5.1 is version 5 plus the fixes listed under 5.1 on the [change list](CHANGES.md#version-history). I've seen each of those working on Azahar, some in the final 5.1 files and the rest in test builds just before it. I've also started the final 5.1 files of every route there with both voice sets, and opened all three games in each, apart from Route 3's English base pack, where I only opened Inazuma Eleven 1. On my original 3DS I ran 5.1's English-voice Route 2 update and tried the team screen fix with a save set up to hit the bug: after a swap, and again after saving, closing the game and reopening it, all 32 players were there and nobody was listed twice. I haven't run 5.1's other patch files on a console yet.

On a real 3DS (my original 3DS, eShop base v2.5.0), I ran the final version 5 files on all three routes: Route 1 and Route 2 with English voices, and Route 3 (with the update deleted) with Japanese voices. On Route 1 I went through the HOME Manual, the videos and the menus of every game, and the English HOME Menu voice and text came up as they should. On Route 2 I checked the game select opening, and on Route 3 the game select opening and all four game openings. Earlier builds have been on my original 3DS too. I haven't run these on a console myself with version 5 yet: Route 1 and Route 2 with Japanese voices, Route 3 with English voices, and long play or saves.

People on Discord have been testing the earlier tester builds on their own New 3DS and New 2DS consoles and on Azahar, and a lot of the fixes in version 5 came from bugs they found and reported, including a crash that only happened on a real console.

NightTunes02 has played Inazuma Eleven 1 to the end of chapter 10, the last one, on their own 2DS with version 5, and is now on the postgame. One of their players went missing along the way and the game crashed before the last match, so they finished it with a save I repaired. Their reports led me to the team screen bug that 5.1 fixes and, in 6.0, the cut training title, the doubled offside picture and the cut-off pictures in Inazuma Eleven 2. They're playing Blizzard now.

Cartridge copies aren't supported, and I don't have a second console, so most local wireless and StreetPass screens haven't been seen on real hardware. If you play it, I'd like to hear how it goes, including if it just works. Screenshots and problems go to the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues), and the [testing page](TESTING.md) lists what I'd most like someone to look at.

## Known problems

Most of the game is finished and these are the rough edges I know about. If you hit one of them, or one that isn't here, I'd like to hear about it.

- A few words in the small font can still have a slightly loose gap between two letters. The spacing was reworked for version 5 and I'd like to hear how it looks on your 3DS.
- A few Yes, No and OK buttons may still have a wide gap in the middle. I fixed every one I could find and look at, but some sit on screens that need a second console or a late save, and I couldn't reach them.
- In Inazuma Eleven 2's blog, a player's name or nickname can have a slightly wide gap before a "k", as in Shopkeeper or Bookworm.
- With the Japanese voices, some of the credits are still in Japanese: the voice cast in Inazuma Eleven 1 and 2, the theme songs in 2, and all the staff names in 3. With the English voices they're in English.
- With the Japanese voices, some Inazuma Eleven 1 cutscene subtitles can still come a little early or late.
- With the Japanese voices, a short speech near the start of one Inazuma Eleven 3 cutscene has no subtitle (two lines that the English-voice version shows).
- The captions in Inazuma Eleven 3's promo videos (the ones in the bonus menu) are part of the video and are still Japanese.
- Some Inazuma Eleven 2 pictures on the local wireless and StreetPass screens may still be Japanese. The ones a single console reaches are English; the rest need a second console, so I haven't seen them.
- One tester's Azahar crashed right after the opening song on Route 3, and Route 2 booted fine on the same setup. I haven't been able to make it crash here. If Route 3 crashes in Azahar for you, undo it and use Route 2.
- A tester's console once crashed when choosing side tackle in the first Inazuma Eleven 1 match, on an early build where the console was skipping my update. I expect it's gone, but I haven't checked, so please tell me if it still happens.

## Good to know

These aren't bugs. Some follow the official English releases, and some are how a route or the name entry works.

- In dialogue, the letters "a" and "t" sit a little further apart than most pairs. The official English release spaces them the same way.
- I've seen the fix for long special-move names on the bonus screen after a match in Inazuma Eleven 1 and 2. Inazuma Eleven 3 and the Japanese-voice files use the same fix, but I've only checked those by running the code, not by seeing the screen.
- A short name that ends in a dot, like "Vacan.", is shortened to fit, which the official games do too. When you search for a player to scout, type it without the dot.
- A few long names in Inazuma Eleven 3 use the short forms from the official European release.
- Accented letters in a name take the room of two ordinary letters, and a name with one shows odd characters on a game without this patch, over wireless included. Team names can't have them.
- If you continue a save from the unpatched Japanese Inazuma Eleven 1 or 3, the place name and Task line should be English straight away. I've only seen that on one Inazuma Eleven 1 test save.
- On a real 3DS, use Route 3's base pack. The with_update pack is for Azahar with the update installed, and on a console it can crash right after the Inazuma Eleven 1 opening video.
- On Routes 2 and 3 the HOME banner and Manual stay Japanese. I've seen that on Route 3 on an original 3DS, and I expect the same on Route 2.

## If something goes wrong

- **"target window checksum mismatch" (Route 1).** It's almost always the source file, not the patch: the dump was decrypted the wrong way, usually with GodMode9's own decrypt or trim, which gives a file of the right size with different bytes. Dump again as an encrypted CIA (Build CIA (legit)), decrypt it on the PC, and check the hash.
- **The game stays Japanese (Route 2).** Check the file's size and SHA-256, and remove any Luma folder for this game from the SD card.
- **The game stays Japanese (Route 3).** Check that game patching is on, the folder is named exactly `00040000000BB800`, and you have the right pack.
- **It crashes on Route 3.** On a console, use the base pack, not the with_update one. In Azahar it's the other way round when the v1.4.0 update is installed: the base pack there can crash as soon as a game starts loading, so use the with_update pack. A crash on a console as soon as the game starts can also mean an older base game: check FBI shows 2128 (2.5.0) for it, and see the [troubleshooting page](TROUBLESHOOTING.md) if it doesn't.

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
| IE123_EN_base.xdelta | 950,813,089 | a6ec31300ad167c2944d82aa97abe7d388a59b6e199a38f6f49441fcb5c63a8d |
| IE123_EN_base_jpvoices.xdelta | 717,967,911 | 4c75b16463d95aaf946ddf1c0d31f17534cadfe32918569349523f159922c979 |
| IE123_EN_update.xdelta | 4,862,563 | 81e5a6733a7f7353d68bcb4efde24fe99cd4ed8047ea332d691434f124a4d2eb |
| IE123_EN_update_jpvoices.xdelta | 4,862,523 | bd4a0e1e676ce26a30a97e6e249a0cde894f59de57354f54b7883a17190323d8 |
| IE123_EN_update_v1.5.0.7z | 1,866,359,609 | 4c9250e09ac7072526987438ec8dc1485bfc271b2ba16a1d075ee8acbe24d32d |
| IE123_EN_update_v1.5.0_jpvoices.7z | 1,859,566,546 | 7d8fada3a0f4a1b5308fb060f616f3093732c337597e3b56f16224c5faeb53df |
| IE123_EN_luma_base.zip | 2,041,881,032 | 078f51b501558d624e71981d38439b5e050fa6a6de6c4f53a0dc96986742be2f |
| IE123_EN_luma_base_jpvoices.zip | 1,669,505,809 | 185d0502c042ec35ec4d08f6adc785206a08c88d5180ab564d34d6ec098fc2d4 |
| IE123_EN_luma_with_update.zip | 2,041,881,454 | 935d2acd36e87676527f554679dc4f7dc34ce26c608991fd8c900fb7149bb53c |
| IE123_EN_luma_with_update_jpvoices.zip | 1,669,506,234 | d2dc0d644a9bb59d3c59c5b153d6ec9da409a15b16b4aa2c03f2d2b9abe2fb8e |
| IE123_EN_RHDN_v6.0.zip | 955,684,379 | c925ada3510040649ad3fd56095e6c8f608f4ca539a49c46636a2ce392886202 |
| IE123_EN_README_v6.0.txt | 20,942 | efdac3e86fdbab757a8cbc5107e6e92242a7ae982015268cb3d5fb72c2dd533a |

IE123_EN_RHDN_v6.0.zip is the romhacking.net copy of Route 1: the two English-voice patches above plus a readme that covers only that route. The same readme is also on its own as IE123_EN_README_v6.0.txt.

The two .7z files each hold one .cia, named IE123_EN_update_v1.5.0.cia and IE123_EN_update_v1.5.0_jpvoices.cia. Check the .cia after unpacking against the "Route 2 .cia" rows below.

What you should end up with:

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| Patched base, English voices (.cci) | 2,643,271,680 | 19fc79e847cce254331472c9fb58f6da7b07dae0c32786d592a4a22ff1c83568 |
| Patched base, Japanese voices (.cci) | 2,673,254,400 | d7e88cc758c50ea3a94084e77082690761550a57f451a2e0cb2215625bd9cde4 |
| Patched update, English voices (.cia) | 9,868,224 | e4f40ba7c13d96274e6ae8ff90cf7ec61918967501d809de7a55b0f0ff13314a |
| Patched update, Japanese voices (.cia) | 9,868,224 | 9697ad0184355045fa783f5aa8d56ed4aa793194822acab5a2c802a195937893 |
| Route 2 .cia inside the .7z, English voices | 2,643,104,704 | eae55e0bc4febd58828ff1faada4275c431c37c6fbc10a195e2078557d99e467 |
| Route 2 .cia inside the .7z, Japanese voices | 2,672,985,024 | 6fcaaf32a0845e21780d27e86f77a505a8db8e5a8b2e0147a606042020ae2b81 |

## Credits

- luishidalgoa, for the Spanish patch for this compilation (inazuma-eleven-123-spanish), and its English fork by cyrilistuff (inazuma-eleven-123-english). They're the starting point for the text tools and the file layout. luishidalgoa agreed on their issue 110 that forks and glossary reuse are fine with credit.
- The Spanish-speaking community behind the Spanish translation: luishidalgoa, TitoGalan, Javiju555 (IE-repack) and everyone else who worked on it. The title banner pieces in the first game's menu come from their v3.0 release.
- Everyone on Discord who tried the tester builds and told me what broke. A lot of the fixes in version 5 started with your reports.
- Official English text, pictures and audio from the European and American releases and the DS versions are the reference wherever this patch matches them.
- GodMode9, Batch CIA 3DS Decryptor, xdelta3, makerom, Luma3DS, FBI and Checkpoint.
- How I built version 5, step by step: [BUILD.md](BUILD.md). The format tools are in [tools/](tools/).

The tooling was written with LLM assistance (Claude, through Claude Code). Most of what ships is the official English from the European, American and DS releases, respelled into British and shortened or reworded with Claude's help where a line didn't fit or didn't match the Japanese. Lines with no official English, like the collection menus, were drafted with Claude, and Gemini drafted the opening song subtitles. The pictures still in Japanese were re-lettered with Claude's help, mostly from the games' own English lettering, with an inpainting model (LaMa) filling in the art behind. The voices are the official recordings, though a separation model (Demucs) removed a Japanese shout from under half a second of one movie. I directed the work and decided what went in.

This is a fan project. It isn't affiliated with or endorsed by Level-5 or anyone who owns the game.
