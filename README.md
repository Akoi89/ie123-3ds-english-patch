# Inazuma Eleven 1, 2, 3!! English patch (3DS), version 5.1

An unofficial English patch for the Japanese 3DS collection with Inazuma Eleven 1, 2 and 3!!. It translates all three games, including Firestorm, Blizzard, Spark, Bomber and Ogre, into British English and follows the official English releases wherever they exist. You need your own copy of the game: Route 1 patches a dump you make yourself, and Routes 2 and 3 go on top of the game you already have installed.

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

Routes 1 and 2 need Nintendo's v1.4.0 update installed. With the v2.5.0 base game, Route 3's base pack works on a real 3DS with or without it. To check on a 3DS, open FBI, go to Titles (not SD) and find the game. It should have two entries. Highlight each one and read its Title ID and Version on the top screen:

- Base game: Title ID 00040000000BB800, Version 2128 (2.5.0)
- Update: Title ID 0004000E000BB800, Version 1088 (1.4.0)

If there's no update entry, or its version is lower than 1088 (1.4.0), install Nintendo's v1.4.0 update first. In Azahar, you install the update with File, Install CIA. If the base game shows a lower number than 2128 (2.5.0), use Route 2. Installing the update doesn't change that number, Route 1's patch won't accept that base, and Route 3's base pack can crash on a real 3DS as soon as the game starts. Route 2 should work on an older base too, because its update takes priority, but I haven't tried it yet.

## The steps

**Route 2, install-over update** ([full steps](INSTALL.md#route-2-install-over-update-cia))

1. Make sure Nintendo's v1.4.0 update is installed (see the FBI check above). Unpack the `.7z` on a PC (7-Zip, or File Explorer on Windows 11) to get the `.cia` file inside; FBI can't install the `.7z` itself. You need about 2.7 GB free for the installed game. The `.cia` is numbered v1.5.0, so it installs over your v1.4.0 update.
2. Remove any Luma game-patching folder for this game from the SD card.
3. On a 3DS, back up your save with Checkpoint first.
4. Azahar: File, Install CIA. 3DS: open FBI and choose Install CIA, over the game you already have.
5. Start the game from its normal icon. The game select screen comes first and should show exactly `v5.1`, with nothing after it, in the bottom right corner. `v5.13m` looks newer, but it's the older version 5, so if you see that, the old files are still in use. If it still says Ver.1.1, the update didn't apply, and if it shows an older test number, you're still on an old file. Pick a game: its title screen should be in English (New Game, Continue).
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
2. Check both encrypted CIAs against the [sizes and hashes](#sizes-and-hashes), then decrypt the base CIA on the PC with Batch CIA 3DS Decryptor. The decrypted file's hash is different every time, so don't compare that one. The update doesn't need decrypting.
3. Apply the base patch and the update patch with xdelta3 (the same voices for both).
4. Check the outputs against the [sizes and hashes](#sizes-and-hashes).
5. In Azahar, install the patched update and open the patched game. For a real 3DS, the install guide shows how to turn it into a CIA for FBI. Back up your save with Checkpoint first.

## Updating from an older version

Every route has new files. Route 1 needs both patches again, from your original dumps. Route 2 needs the new file installed over the old one. Route 3 needs the old folder deleted and the new pack unzipped. Your saves carry over. What changed is on the [change list](CHANGES.md).

## How tested it is

Finished: every patch rebuilds its target byte for byte from my own dump, from a copy with the file header scrambled, and from a fresh decrypt. On the Azahar emulator I started version 5's final files on every route with both voice sets, apart from Route 3's base packs, and over the whole project I've looked at the changes on screen wherever a save reached them.

Version 5.1 is version 5 plus the fixes listed under 5.1 on the [change list](CHANGES.md#version-history). I've seen each of those working on Azahar, some in the final 5.1 files and the rest in test builds just before it. I've also started the final 5.1 files of every route there with both voice sets, and opened all three games in each, apart from Route 3's English base pack, where I only opened Inazuma Eleven 1. On my original 3DS I ran 5.1's English-voice Route 2 update and tried the team screen fix with a save set up to hit the bug: after a swap, and again after saving, closing the game and reopening it, all 32 players were there and nobody was listed twice. I haven't run 5.1's other patch files on a console yet.

On a real 3DS (my original 3DS, eShop base v2.5.0), I ran the final version 5 files on all three routes: Route 1 and Route 2 with English voices, and Route 3 (with the update deleted) with Japanese voices. On Route 1 I went through the HOME Manual, the videos and the menus of every game, and the English HOME Menu voice and text came up as they should. On Route 2 I checked the game select opening, and on Route 3 the game select opening and all four game openings. Earlier builds have been on my original 3DS too. I haven't run these on a console myself with version 5 yet: Route 1 and Route 2 with Japanese voices, Route 3 with English voices, and long play or saves.

People on Discord have been testing the earlier tester builds on their own New 3DS and New 2DS consoles and on Azahar, and a lot of the fixes in version 5 came from bugs they found and reported, including a crash that only happened on a real console.

NightTunes02 has played Inazuma Eleven 1 to the end of chapter 10, the last one, on their own 2DS with version 5, and is now on the postgame. One of their players went missing along the way and the game crashed before the last match, so they finished it with a save I repaired. Their reports led me to the team screen bug that 5.1 fixes.

Cartridge copies aren't supported, and I don't have a second console, so most local wireless and StreetPass screens haven't been seen on real hardware. If you play it, I'd like to hear how it goes, including if it just works. Screenshots and problems go to the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues), and the [testing page](TESTING.md) lists what I'd most like someone to look at.

## Known problems

Most of the game is finished and these are the rough edges I know about. If you hit one of them, or one that isn't here, I'd like to hear about it.

- A few words in the small font can still have a slightly loose gap between two letters, and the same goes for a few letters on Inazuma Eleven 1's player card. The spacing was reworked for version 5 and I'm still waiting to see how it looks on a real 3DS.
- A few Yes, No and OK buttons may still have a wide gap in the middle. I fixed every one I could find and look at, but some sit on screens that need a second console or a late save, and I couldn't reach them.
- In Inazuma Eleven 2's blog, a player's name or nickname can have a slightly wide gap before a "k", as in Shopkeeper or Bookworm.
- Two Inazuma Eleven 2 help pictures (the team match screens) show Japanese team names inside their screenshot. The rest of those pictures are English.
- The captions in Inazuma Eleven 3's promo videos (the ones in the bonus menu) are part of the video and are still Japanese.
- Some Inazuma Eleven 2 pictures on the local wireless and StreetPass screens may still be Japanese. The ones a single console reaches are English; the rest need a second console, so I haven't seen them.
- One tester's Azahar crashed right after the opening song on Route 3, and Route 2 booted fine on the same setup. I haven't been able to make it crash here. If Route 3 crashes in Azahar for you, undo it and use Route 2.
- A tester's console once crashed when choosing side tackle in the first Inazuma Eleven 1 match, on an early build where the console was skipping my update. I expect it's gone, but I haven't checked, so please tell me if it still happens.

## Good to know

These aren't bugs. Some follow the official English releases, and some are how a route or the name entry works.

- In dialogue, the letters "a" and "t" sit a little further apart than most pairs. The official English release spaces them the same way.
- I've seen the fix for long special-move names on the bonus screen after a match in Inazuma Eleven 1 and 2. Inazuma Eleven 3 and the Japanese-voice files use the same fix, but I've only checked those by running the code, not by seeing the screen.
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
| IE123_EN_base.xdelta | 951,239,985 | 4cf718ce4c6f13bb0addafa9fb4f24e4f0aa346ded0e408a1ec507c3dea7da31 |
| IE123_EN_base_jpvoices.xdelta | 728,864,675 | 183d479d67a65e82c4c46d77e2765312411925178ac0435708fa3bbf9f46158f |
| IE123_EN_update.xdelta | 4,862,454 | b8143ad8ea4922e983d4dbf6e256830767b86e49dee8e0c024b266d8b85dba21 |
| IE123_EN_update_jpvoices.xdelta | 4,862,496 | a5bf36188afbaebba0e3a48ae5639033a142f418e4dde80433bbfe69998c951b |
| IE123_EN_update_v1.5.0.7z | 1,943,557,776 | bef5c85bb720b03223dd31ec383b911824d8b69098b1b31b9d7578585aa4b523 |
| IE123_EN_update_v1.5.0_jpvoices.7z | 1,961,437,296 | a1b229979da5fafe74cc627fe9ac0045394d2e064759cc5bc45abd1d323fb53f |
| IE123_EN_luma_base.zip | 2,042,856,895 | a63b822583f20aa480d488d1da413ce437dd00bab0a661ae21496432fbdc89c8 |
| IE123_EN_luma_base_jpvoices.zip | 1,680,873,555 | 4309f5f6d76bc92deb53069d45ca1e9facc6250edbd9c57b73dbe4f6991c3b0c |
| IE123_EN_luma_with_update.zip | 2,042,857,363 | 55066826a6dedc617d75fc1ccc61436196e6aec2906f93b8c5385547a92691fb |
| IE123_EN_luma_with_update_jpvoices.zip | 1,680,874,026 | 40d1bdf4864451bfa0e2a3a721ef2a8b40ffd43e00cbe75b2f987305ec977c81 |
| IE123_EN_RHDN_v5.1.zip | 956,110,465 | 316aa74c31f46abf4ce5637850f225941fb54689604ef5eddf735c98401fe9f9 |
| IE123_EN_README_v5.1.txt | 18,896 | 8d5027ff067979aa746e9ad4ea81e58c8f8e1fb2fffedc53112add679eb74822 |

IE123_EN_RHDN_v5.1.zip is the romhacking.net copy of Route 1: the two English-voice patches above plus a readme that covers only that route. The same readme is also on its own as IE123_EN_README_v5.1.txt.

The two .7z files each hold one .cia, named IE123_EN_update_v1.5.0.cia and IE123_EN_update_v1.5.0_jpvoices.cia. Check the .cia after unpacking against the "Route 2 .cia" rows below.

What you should end up with:

| File | Size (bytes) | SHA-256 |
|---|---:|---|
| Patched base, English voices (.cci) | 2,643,271,680 | b8c18f7d9cee267f2f9b372ad2d164a4623ff44332d11d7331a88cff62645f92 |
| Patched base, Japanese voices (.cci) | 2,673,254,400 | fa0f0d069270e5bb7602a4f0a747d908cd0c1d1d7e46f424de69ab2a214ec5c9 |
| Patched update, English voices (.cia) | 9,868,224 | ce2be5e8c2393f21b1a712314d0f917d658b5200988a6081e2508f8048a29b51 |
| Patched update, Japanese voices (.cia) | 9,868,224 | 4f352cb18b21c44d0dbedfd82588666a3e7b2e428e9201ad14eb7765fbc5d70a |
| Route 2 .cia inside the .7z, English voices | 2,643,104,704 | b4857c52712ed111530f9026c27a3e1e9e7e414d48cea3d4080ff8df74e7cf3f |
| Route 2 .cia inside the .7z, Japanese voices | 2,672,985,024 | ca2257438c206a6420baba79d8e527e226150e3f6502c1fe0f4571edda3c2122 |

## Credits

- luishidalgoa, for the Spanish patch for this compilation (inazuma-eleven-123-spanish), and its English fork by cyrilistuff (inazuma-eleven-123-english). They're the starting point for the text tools and the file layout. luishidalgoa agreed on their issue 110 that forks and glossary reuse are fine with credit.
- The Spanish-speaking community behind the Spanish translation: luishidalgoa, TitoGalan, Javiju555 (IE-repack) and everyone else who worked on it. The title banner pieces in the first game's menu come from their v3.0 release.
- Everyone on Discord who tried the tester builds and told me what broke. A lot of the fixes in version 5 started with your reports.
- Official English text, pictures and audio from the European and American releases and the DS versions are the reference wherever this patch matches them.
- GodMode9, Batch CIA 3DS Decryptor, xdelta3, makerom, Luma3DS, FBI and Checkpoint.
- How I built version 5, step by step: [BUILD.md](BUILD.md). The format tools are in [tools/](tools/).

The tooling was written with LLM assistance (Claude, through Claude Code). That's stated here rather than buried. Most of what ships is the official English from the European, American and DS releases, respelled into British and shortened or reworded with Claude's help where a line didn't fit. Lines with no official English, like the collection menus, were drafted with Claude, and Gemini drafted the opening song subtitles. The pictures still in Japanese were re-lettered with Claude's help, mostly from the games' own English lettering, with an inpainting model (LaMa) filling in the art behind. The voices are the official recordings, though a separation model (Demucs) removed a Japanese shout from under half a second of one movie. I directed the work and decided what went in.

This is a fan project. It isn't affiliated with or endorsed by Level-5 or anyone who owns the game.
