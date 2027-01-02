# Inazuma Eleven 1, 2, 3!! - English Patch for Nintendo 3DS

Level-5's 3DS collection of the first three Inazuma Eleven games never came out in English. This unofficial patch translates all six versions and the collection's own menus into British English, and comes in two editions: one with the English voice cast and one with the original Japanese voices. Where an official English release exists, the text, names and graphics follow it. It needs the Japanese eShop version of the collection, not a cartridge.

**[Download version 6.1](https://github.com/Akoi89/ie123-3ds-english-patch/releases/latest)** | [Installation](#installation) | [Changelog](CHANGES.md) | [Report a bug](https://github.com/Akoi89/ie123-3ds-english-patch/issues)

<p>
  <img src="images/ie1-title.png" width="400" alt="The Inazuma Eleven title screen with the English logo">
  <img src="images/ie1-blog.png" width="400" alt="The football club blog in Inazuma Eleven 1, in English">
  <img src="images/ie2-god-hand.png" width="400" alt="Mark Evans using God Hand in an Inazuma Eleven 2 match">
  <img src="images/ie3-mark.png" width="400" alt="Mark Evans's player page in Inazuma Eleven 3, with his stats and profile in English">
</p>

## Games in the collection

| Game | Version | Name on the game select screen |
|---|---|---|
| Inazuma Eleven | Single version | Inazuma Eleven |
| Inazuma Eleven 2 | Firestorm | Inazuma Eleven 2: Firestorm |
| Inazuma Eleven 2 | Blizzard | Inazuma Eleven 2: Blizzard |
| Inazuma Eleven 3 | Spark | Inazuma Eleven 3: Lightning Bolt |
| Inazuma Eleven 3 | Bomber | Inazuma Eleven 3: Bomb Blast |
| Inazuma Eleven 3 | Ogre | Inazuma Eleven 3: Team Ogre Attacks! |

The logos in Inazuma Eleven 3 use the official European names. The rest of the documentation uses the shorter Japanese ones: Spark, Bomber and Ogre.

## Voice editions

Apart from the credits, both editions have the same translated text, menus and graphics.

| | English voices (default) | Japanese voices |
|---|---|---|
| Voices | Official English recordings | Original Japanese recordings |
| Music and movie sound | From the official English releases | Original |
| Opening songs | English, with matching subtitles | Japanese, with English subtitles |
| Credits | Staff names in English | Original song and length; the Inazuma Eleven 1 and 2 voice cast is in English letters, and Inazuma Eleven 3's staff names are still in Japanese |
| Main download | `IE123_EN_update_v1.5.0.7z` | `IE123_EN_update_v1.5.0_jpvoices.7z` |

## <a name="what-you-get"></a>Features

- Translates the story, menus, special moves, items, player profiles, match text and help pages.
- Replaces title screens, banners, match captions and menu graphics with English versions that match the official lettering.
- Adds English subtitles to the openings and cutscenes.
- Corrects lines that didn't match the Japanese, including some that named the wrong menu or sent you to the wrong place. Version 6.0 alone changed more than 500.
- Adds an English name-entry keyboard with a row of accented letters.
- Fixes bugs in the original game, including one that can delete players from your team.

The [changelog](CHANGES.md) covers each game in detail.

Version 6.1 is a round of small fixes: Special Training results show the whole message, two Inazuma Eleven 1 screens no longer cut off names, uneven letters in dialogue are level, and the Japanese-voice edition's credits list the Inazuma Eleven 1 and 2 voice cast in English letters. The [release notes](RELEASE_NOTES.md) have the rest.

### Disappearing reserve players in Inazuma Eleven 1

In the original game, some story scenes, such as the start of chapter 4, move a player from Stock into the group of four you walk around with. Swapping anyone on the team screen after that could remove a different reserve player and list the one who joined the group twice.

The patch prevents this. It can't bring back a player you've already lost, and a duplicate already in your save stays there.

## <a name="what-you-need"></a>Requirements

> [!IMPORTANT]
> The patch is for the **Japanese eShop version**: base game v2.5.0 plus Nintendo's v1.4.0 update (optional only with Route 3's base pack). Cartridges and cartridge dumps aren't supported.

- Your own copy of the game.
- A 3DS with Luma3DS, FBI and Checkpoint, or the Azahar emulator.
- A PC with 7-Zip, or Windows 11's File Explorer, to unpack the download. Unpacking needs about 2.7 GB on top of the download itself.
- For the main installation, about 5.4 GB free on the SD card: half for the `.cia` you copy over and half for the installed game. You can delete the `.cia` afterwards. Azahar needs about 2.7 GB.

To check your version on a 3DS, open FBI, go to Titles (not SD) and highlight the game's two entries:

| Entry | Title ID | Version |
|---|---|---|
| Base game | 00040000000BB800 | 2128 (2.5.0) |
| Update | 0004000E000BB800 | 1088 (1.4.0), or higher with an older version of this patch installed |

If either version is different, or there's no update entry, see [Which game version you need](INSTALL.md#which-game-version-you-need). In Azahar, install the v1.4.0 update with File, Install CIA if you haven't already.

## <a name="install"></a><a name="the-steps"></a>Installation

The main method, Route 2, installs one file over the game you already have, with no dumping. There are [two other routes](#other-installation-routes): Route 3, a Luma folder that you can delete to undo it, and Route 1, a patch for your own dump, which also puts the HOME banner and Manual in English. Use only one route at a time, and [undo the old one](INSTALL.md#switching-routes) before you change over.

If you already have an older version of the patch, read [Updating](#updating) first.

1. Download the file for the voices you want from Assets on the [latest release](https://github.com/Akoi89/ie123-3ds-english-patch/releases/latest). It's the only file you need. The v1.5.0 in its name is [the update number](#patch-version-and-file-version), not the patch version.
   - English voices: `IE123_EN_update_v1.5.0.7z`
   - Japanese voices: `IE123_EN_update_v1.5.0_jpvoices.7z`
2. Unpack it on your PC. FBI can't install the `.7z`, only the `.cia` inside. To check the download, [work out the `.cia`'s SHA-256](HASHES.md#checking-a-file-in-windows-powershell) and compare it with the [list below](#file-sizes-and-hashes).
3. On a 3DS, back up your save with Checkpoint.
4. On a 3DS, delete the folder `luma/titles/00040000000BB800` from the SD card if it's there, because leftover files in it can crash the game. Leave the rest of the `luma` folder alone. In Azahar, choose File, Open Azahar Folder and delete `load/mods/00040000000BB800` instead. If you keep other mods for this game in that folder, move it somewhere else rather than deleting it.
5. Leave the game and its update installed, because this goes on top of them. On a 3DS, copy the `.cia` to your SD card (a folder called `cia` works), open FBI, find it there and choose **Install CIA**. In Azahar, use File, Install CIA.
6. Start the game from its normal icon. The game select screen should say exactly **v6.1** in the bottom right corner. If it says anything else, or the menus are still Japanese, see [How to tell it worked](INSTALL.md#how-to-tell-it-worked).

### Patch version and file version

The patch is version 6.1, but the main file is named v1.5.0. That's the update number the console sees: it has to be higher than Nintendo's v1.4.0 for the file to install over it. Versions 5, 5.1 and 6.0 used v1.5.0 too, so check the number on the game select screen to see which one you have.

## <a name="updating-from-an-older-version"></a>Updating

On a 3DS, back up your save with Checkpoint first. Delete your old patch downloads too, because most of the new files have the same names, but keep your own dumps. Then follow the route you used before:

- Installed over your game (Route 2): follow the [installation steps](#installation) again. The new file installs over the old one.
- Luma folder (Route 3): delete the old `luma/titles/00040000000BB800` folder (`load/mods/00040000000BB800` in Azahar), then add the new copy of [the pack for your device](INSTALL.md#route-3-luma-pack). If you keep other mods for this game in that folder, take out only the old pack's files.
- Patched from your own dump (Route 1): delete any Luma folder for this game, then apply both new patches to your original dumps, not to the patched game. On a 3DS, installing the new base game can remove the save, so restore it with Checkpoint before you start the game.

Saves from older versions carry over. The game select screen should then say v6.1. If it says `v5.13m`, that's the older version 5 and the new file isn't in use.

## <a name="other-ways-to-install-and-play"></a><a name="which-route"></a><a name="which-file-do-i-download"></a>Other installation routes

> [!IMPORTANT]
> **Use only one route at a time.** On a real 3DS, a Luma folder can crash the game if one of the other two is installed. To change over, [undo the first one](INSTALL.md#switching-routes) before you start the second.

- Route 3, [a Luma folder](INSTALL.md#route-3-luma-pack), is loaded over the game by Luma3DS or Azahar. Nothing gets installed, and deleting the folder undoes it. On a 3DS, turn on Enable game patching in Luma3DS and always use the base pack, even with the v1.4.0 update installed, because the other pack can crash the game.
- Route 1, [patching your own dump](INSTALL.md#route-1-patch-your-dump-xdelta), is the only one that puts the HOME banner and Manual in English too. It needs GodMode9 and a PC. **Dump the base game and the update as encrypted CIAs with Build CIA (legit), then decrypt the base game on the PC with Batch CIA 3DS Decryptor, not in GodMode9.** The update doesn't need decrypting. Decrypting or trimming in GodMode9 gives you a file of the right size with different bytes in it, and the patch won't accept it.

| Route | English voices | Japanese voices |
|---|---|---|
| Over your game (Route 2) | `IE123_EN_update_v1.5.0.7z` | `IE123_EN_update_v1.5.0_jpvoices.7z` |
| Luma folder (Route 3), real 3DS (with or without the v1.4.0 update), or Azahar without it | `IE123_EN_luma_base.zip` | `IE123_EN_luma_base_jpvoices.zip` |
| Luma folder (Route 3), Azahar with the v1.4.0 update | `IE123_EN_luma_with_update.zip` | `IE123_EN_luma_with_update_jpvoices.zip` |
| Your own dump (Route 1), both files | `IE123_EN_base.xdelta` and `IE123_EN_update.xdelta` | `IE123_EN_base_jpvoices.xdelta` and `IE123_EN_update_jpvoices.xdelta` |

## <a name="if-something-goes-wrong"></a>Troubleshooting

| Problem | What to check |
|---|---|
| Still Japanese after installing over your game | Check the file's [size and hash](HASHES.md), make sure the v1.4.0 update was installed first, and delete or move any leftover Luma folder for this game. |
| Still Japanese with the Luma folder | Check that Enable game patching is on in Luma3DS, the folder is named exactly `00040000000BB800`, and you have [the right pack](INSTALL.md#route-3-luma-pack). |
| Crashes on a real 3DS after installing over your game | Look for a leftover `luma/titles/00040000000BB800` folder on the SD card and delete it, or move it if it holds other mods. |
| Crashes with the Luma folder | On a real 3DS, use the base pack. In Azahar with the v1.4.0 update installed, use the with_update pack, because the base pack can crash as soon as a game starts loading. |
| "target window checksum mismatch" (Route 1 only) | The source file isn't the one the patch was made for. Check [how you dumped and decrypted it](INSTALL.md#dump-it-the-right-way-first). |

The [troubleshooting page](TROUBLESHOOTING.md) has more. If none of it helps, open an [issue](https://github.com/Akoi89/ie123-3ds-english-patch/issues) with the route you used, your device, and what FBI or Azahar said.

## <a name="streetpass-players"></a>StreetPass characters

Some players in all three games only unlock through StreetPass. My separate [StreetPass Tool](streetpass_tool/README.md) unlocks all of them without any StreetPass encounters, on a 3DS with the Homebrew Launcher. It only changes the StreetPass count in your save, and it can back the save up first. [Download the StreetPass Tool](https://github.com/Akoi89/ie123-3ds-english-patch/releases/tag/streetpass-tool-1.0).

## <a name="what-to-expect"></a><a name="good-to-know"></a><a name="known-problems"></a>Known issues

- Short player names only go up to 8 letters, so longer ones are shortened, like "Stonew'l" for Stonewall. The official European Inazuma Eleven 3 does this too.
- A few words in small text can have a slightly wide gap between two letters, and a few Yes, No and OK buttons may still have a gap in the middle.
- With the Japanese voices, Inazuma Eleven 3's credits still have the staff names in Japanese, and one short speech in that game has no subtitle.
- With the Japanese voices, some Inazuma Eleven 1 cutscene subtitles can come a little early or late.
- Inazuma Eleven 3's promo videos have Japanese captions that are part of the video.
- Some Inazuma Eleven 2 wireless and StreetPass graphics may still be Japanese. I haven't checked them, because they need a second console.
- The HOME banner and Manual stay Japanese unless you patch your own dump (Route 1).

The testing page has [more detail](TESTING.md#what-to-expect) and a list of [things that look odd but aren't bugs](TESTING.md#good-to-know).

### Reported issues

Each of these comes from one person, and I haven't reproduced either. If it happens to you, [open an issue](https://github.com/Akoi89/ie123-3ds-english-patch/issues) with your patch version and route.

- Azahar crashed after the opening song with the Luma folder. Installing over the game worked for the same tester, so if it happens to you, delete the folder and install over the game instead.
- A console crashed on a side tackle in the first Inazuma Eleven 1 match, on an early build. I haven't checked whether it still happens.

[More about both](TESTING.md#reported-issues).

## <a name="how-tested-it-is"></a><a name="testing-and-reports"></a>Testing

- NightTunes02's 2DS: they finished the main story of Inazuma Eleven 2 (Blizzard) on version 6.0 with the Japanese voices (Route 1), and of Inazuma Eleven 1 on version 5, with a save I repaired near the end. Their reports led to many of the fixes since.
- Patch version 6.1 on Azahar: I opened all three games with every install option and both voice editions.
- Version 6.0 on my original 3DS: I ran the English-voice Route 2 update on top of Route 1's patched base game, walked around in all three games, and saved and loaded. Then I deleted the update and opened all three again on the patched base alone.

As far as I know, version 6.1 hasn't been run on a console yet. With 6.0, that goes for Route 2 with the Japanese voices, Route 3, Route 1's patched update with the English voices, and long play in anything but Blizzard.

The [testing page](TESTING.md) lists the screens I'd most like someone to check. Reports are welcome on the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues), including from people who had no problems.

## <a name="sizes-and-hashes"></a>File sizes and hashes

These are the files for the main installation. The [hashes page](HASHES.md) also lists the other downloads and the expected hashes for your own dumps, and explains how to check a file.

| File | Size | SHA-256 |
|---|---:|---|
| `IE123_EN_update_v1.5.0.7z` | 1,866,399,843 | f7fb0c34210e26aea843288a23c3e888621e43636cfde5bc4460b35745030ac8 |
| `IE123_EN_update_v1.5.0.cia` | 2,643,104,704 | 8121d51d2856a85740a2a3a8143d3d6cb35e820e01979b44c60ff7ea84fcd2f8 |
| `IE123_EN_update_v1.5.0_jpvoices.7z` | 1,859,644,769 | c38b6e000685a44380ad5d6db760f2ffc58bc47348597c2ce7f3e404c7bfee87 |
| `IE123_EN_update_v1.5.0_jpvoices.cia` | 2,672,985,024 | fc94cb806c1cad2290f81b923004089ce8e51b31acf81183b7df3b410ed0c78c |

## <a name="all-the-documents"></a>Documentation

- [INSTALL.md](INSTALL.md): full steps for every route, and how to go back
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md): fixes for common problems
- [HASHES.md](HASHES.md): the size and SHA-256 of every file, and how to check them
- [RELEASE_NOTES.md](RELEASE_NOTES.md): what's new in 6.1
- [CHANGES.md](CHANGES.md): everything the patch changes, game by game
- [TESTING.md](TESTING.md): what has and hasn't been tested, known issues and reported issues
- [BUILD.md](BUILD.md): how the patch was built, step by step. The format tools are in [tools/](tools/).

## Credits

- luishidalgoa's Spanish patch for this compilation (inazuma-eleven-123-spanish) and cyrilistuff's English fork of it (inazuma-eleven-123-english). They're the starting point for the text tools and the file layout. luishidalgoa agreed in issue 110 on their repository that forks and glossary reuse are fine with credit.
- The Spanish-speaking community behind the Spanish translation: luishidalgoa, TitoGalan, Javiju555 (IE-repack) and everyone else who worked on it. The title banner pieces in the first game's menu come from their v3.0 release.
- Everyone on Discord who tried the tester builds and told me what broke. A lot of the fixes in version 5 started with their reports.
- The people behind the official English text, graphics and audio in the European and American releases and the DS versions. Most of the text here is theirs.
- GodMode9, Batch CIA 3DS Decryptor, xdelta3, makerom, Luma3DS, FBI and Checkpoint.

This is a fan project. It isn't affiliated with or endorsed by Level-5 or anyone who owns the game.

### AI assistance

The tooling was written with LLM assistance (Claude, through Claude Code). I directed the work and decided which changes to include.

- Most of the text is the official English from the European, American and DS releases, with the spelling changed to British. Claude helped shorten or reword lines that didn't fit or didn't match the Japanese.
- Text with no official English, like the collection menus, was drafted with Claude. Gemini drafted the opening song subtitles.
- Graphics that were still in Japanese were re-lettered with Claude's help, mostly from the games' own English lettering. An inpainting model (LaMa) filled in the art behind the lettering.
- The voices are the official recordings. A separation model (Demucs) removed a Japanese shout from under half a second of one movie.
