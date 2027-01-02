# Inazuma Eleven 1, 2, 3!! English patch (3DS)

An unofficial English patch for the Japanese 3DS collection with Inazuma Eleven 1, 2 and 3!!. It covers all three games, including Firestorm, Blizzard, Spark, Bomber and Ogre, in British English, and follows the official English releases wherever they exist. You need your own copy of the game.

### [⬇ Download version 6.1](https://github.com/Akoi89/ie123-3ds-english-patch/releases/latest)

<p>
  <img src="images/ie1-title.png" width="400" alt="The Inazuma Eleven title screen with the English logo">
  <img src="images/ie1-blog.png" width="400" alt="The football club blog in Inazuma Eleven 1, in English">
  <img src="images/ie2-god-hand.png" width="400" alt="Mark Evans using God Hand in an Inazuma Eleven 2 match">
  <img src="images/ie3-mark.png" width="400" alt="Mark Evans's player page in Inazuma Eleven 3, with his stats and profile in English">
</p>

## What you get

- **All three games in English:** story, menus, moves, items, player profiles and help pages.
- **English or Japanese voices.** English is the default. The Japanese version keeps the original voices, credits song and credits length.
- **English pictures.** Titles, banners, match captions and menu art are redrawn to match the official lettering.
- **Subtitles** on the openings and cutscenes.
- **Bugs in the original game fixed,** like the one in Inazuma Eleven 1 that could delete a player when you swapped people on the team screen.

New in 6.1: Special Training results show in full, names aren't cut on two Inazuma Eleven 1 screens, dialogue letters sit level, and with the Japanese voices the voice cast in the Inazuma Eleven 1 and 2 credits is in English letters. The [release notes](RELEASE_NOTES.md) have the short version and the [change list](CHANGES.md) has everything.

## What you need

- The **eShop** version of the game: base v2.5.0 plus Nintendo's v1.4.0 update. Cartridge dumps aren't supported yet.
- A 3DS with Luma3DS and FBI (you have both if you followed the usual modding guide), or the Azahar emulator.
- To check your version on a 3DS, open FBI, go to Titles (not SD) and highlight the game's two entries. The base game (00040000000BB800) should say **2128 (2.5.0)** and the update (0004000E000BB800) **1088 (1.4.0)**, or higher if you already have an older version of this patch. If yours is different, or there's no update entry, see [Which game version you need](INSTALL.md#which-game-version-you-need).
- In Azahar, install the v1.4.0 update with File, Install CIA if you haven't already.
- A PC to unpack the download (7-Zip, or File Explorer on Windows 11), and about 5.4 GB free on your SD card: half for the `.cia` you copy over and half for the installed game. You can delete the `.cia` afterwards. Azahar needs about 2.7 GB.

## <a name="the-steps"></a>Install

This is the easiest way: one file you install over the game you already have, with no dumping. (The guides call it Route 2.) There are [two other ways](#other-ways-to-install-and-play) if you'd rather have a folder you can delete, or the HOME banner and Manual in English too.

Already playing an older version? Read [Updating](#updating-from-an-older-version) first.

1. Download the file for the voices you want. It's listed under Assets on the [latest release](https://github.com/Akoi89/ie123-3ds-english-patch/releases/latest). You only need this one file, so skip the rest. It's called v1.5.0 because that's the update number the console sees; it's version 6.1 of the patch.
   - English voices: `IE123_EN_update_v1.5.0.7z`
   - Japanese voices: `IE123_EN_update_v1.5.0_jpvoices.7z`
2. Unpack it on your PC. FBI can't install the `.7z`, only the `.cia` inside. To be sure the download is good, compare the `.cia` with the [hashes](#sizes-and-hashes).
3. On a 3DS, back up your save with Checkpoint.
4. On a 3DS, delete the folder `luma/titles/00040000000BB800` from the SD card if it's there. Leave the rest of the `luma` folder alone. Leftover files in it can crash the game. In Azahar, delete `load/mods/00040000000BB800` instead.
5. Copy the `.cia` to your SD card (a folder called `cia` works), open FBI, find it there and choose **Install CIA**. Don't delete the game first; this goes on top of it. In Azahar, use File, Install CIA.
6. Start the game from its normal icon. The game select screen should say exactly **v6.1** in the bottom right corner. If it says anything else, or the menus are still Japanese, see [How to tell it worked](INSTALL.md#how-to-tell-it-worked).

## If something goes wrong

- **Still Japanese after installing over your game:** check the file's [size and hash](HASHES.md), make sure the v1.4.0 update was installed first, and delete any leftover Luma folder for this game.
- **Still Japanese with the Luma folder:** check that Enable game patching is on in Luma3DS, the folder is named exactly `00040000000BB800`, and you have [the right pack](INSTALL.md#route-3-luma-pack).
- **It crashes on a real 3DS after installing over your game:** look for a leftover `luma/titles/00040000000BB800` folder on the SD card and delete it.
- **It crashes with the Luma folder:** on a real 3DS, use the base pack. In Azahar with the v1.4.0 update installed, use the with_update pack, because the base pack can crash as soon as a game starts loading.
- **"target window checksum mismatch":** that's only for people patching their own dump, and it's almost always the dump, not the patch. Go back to [how you dumped](INSTALL.md#dump-it-the-right-way-first).

The [troubleshooting page](TROUBLESHOOTING.md) has the rest. If you're stuck, open an [issue](https://github.com/Akoi89/ie123-3ds-english-patch/issues) and tell me which way you installed it, which device, and what FBI or Azahar said.

## Updating from an older version

Back up your save first, with Checkpoint, and delete your old downloads, because most of the new files have the same names.

- **Installed over your game (Route 2):** delete any Luma folder for this game, then install the new file over the old one.
- **Luma folder (Route 3):** delete the old `00040000000BB800` folder, then unzip the new pack.
- **Patched your own dump (Route 1):** delete any Luma folder for this game, then apply both new patches to your original dumps, not to the patched game. Installing the new base game can remove the save, so restore it before you start the game.

Your saves still work, but on a 3DS back yours up with Checkpoint first. The game select should then say v6.1. `v5.13m` looks newer, but it's the older version 5.

## <a name="which-route"></a><a name="which-file-do-i-download"></a>Other ways to install and play

> [!IMPORTANT]
> **Use only one way at a time.** On a real 3DS, a Luma folder can crash the game if one of the other two is installed. To change over, [undo the first one](INSTALL.md#switching-routes) before you start the second.

- **A Luma folder (Route 3):** a folder that Luma3DS or Azahar loads over the game. Nothing gets installed, and deleting the folder undoes it. [Steps are here](INSTALL.md#route-3-luma-pack). On a real 3DS always take the base pack, because the wrong one can crash.
- **Patching your own dump (Route 1):** the only way that puts the HOME banner and Manual in English too. It needs GodMode9, a PC and a few more steps. [Steps are here](INSTALL.md#route-1-patch-your-dump-xdelta). **Dump the game as an encrypted CIA with Build CIA (legit) and decrypt it on the PC, not in GodMode9.** GodMode9's own decrypt gives you a file of the right size with different bytes in it, and the patch will refuse it.

Which file to download for each:

| Way | English voices | Japanese voices |
|---|---|---|
| Over your game (Route 2) | `IE123_EN_update_v1.5.0.7z` | `IE123_EN_update_v1.5.0_jpvoices.7z` |
| Luma folder, real 3DS (with or without the v1.4.0 update), or Azahar without it | `IE123_EN_luma_base.zip` | `IE123_EN_luma_base_jpvoices.zip` |
| Luma folder, Azahar with the v1.4.0 update | `IE123_EN_luma_with_update.zip` | `IE123_EN_luma_with_update_jpvoices.zip` |
| Your own dump (Route 1), both files | `IE123_EN_base.xdelta` and `IE123_EN_update.xdelta` | `IE123_EN_base_jpvoices.xdelta` and `IE123_EN_update_jpvoices.xdelta` |

## StreetPass players

Some players in all three games only unlock through StreetPass. If your 3DS has the Homebrew Launcher, my [StreetPass Tool](streetpass_tool/README.md) unlocks all of them without anyone to pass. It only changes the StreetPass count in your save, and it can back the save up first. [Download it here](https://github.com/Akoi89/ie123-3ds-english-patch/releases/tag/streetpass-tool-1.0).

## <a name="good-to-know"></a><a name="known-problems"></a>What to expect

- **Short player names.** They only go up to 8 letters, so longer ones are cut down, like "Stonew'l" for Stonewall. The official European Inazuma Eleven 3 does this too.
- **Loose gaps in small text.** A few words can have a slightly wide gap between two letters, and a few Yes, No and OK buttons may still have one in the middle.
- **The Japanese voices have a few leftovers.** Inazuma Eleven 3's staff names are still in Japanese in the credits, some Inazuma Eleven 1 cutscene subtitles can come a little early or late, and one short speech in Inazuma Eleven 3 has no subtitle.
- **Inazuma Eleven 3's promo videos** have captions that are part of the video, and those are still Japanese.
- **Some Inazuma Eleven 2 wireless and StreetPass pictures may still be Japanese.** They need a second console, so I haven't seen them.
- **The HOME banner and Manual stay Japanese** unless you patch your own dump.

[More about most of these](TESTING.md#what-to-expect). Short names, the HOME banner and a few things that look odd but aren't bugs are under [Good to know](TESTING.md#good-to-know).

## Reported issues

One person ran into each of these, and I haven't seen either one myself. If you do, tell me on the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues) which version you have and how you installed it.

- **Azahar crashed after the opening song** with the Luma folder, while installing over the game started fine for the same tester. If that happens to you, delete the folder and use the main install.
- **A console crashed on a side tackle** in the first Inazuma Eleven 1 match, on an early build. I expect it's gone but haven't checked.

[More about both](TESTING.md#reported-issues).

## <a name="how-tested-it-is"></a>Testing and reports

- **On Azahar:** I started 6.1's final files with every install option and both voice sets, and opened all three games in each.
- **On my original 3DS:** I ran 6.0's English-voice Route 2 update on top of Route 1's patched base game. I walked around in all three games, and saved and loaded, and everything my saves could reach worked. Then I deleted the update and opened all three again on the patched base alone.
- **Not on a console yet, as far as I know:** 6.1 itself. With 6.0, that goes for Route 3, Route 2 with the Japanese voices, Route 1's patched update with the English voices, and long play in anything but Blizzard.
- **From players:** NightTunes02 finished the main story of both Inazuma Eleven 1 and Inazuma Eleven 2 (Blizzard) on their own 2DS. They needed a save I repaired near the end of the first game, on version 5, and finished the second on 6.0 with the Japanese voices. Their reports led to many of the fixes since.

If you play it, I'd like to hear how it goes, including if it just works. A screenshot and where you were in the game is plenty, on the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues). The [testing page](TESTING.md) lists what I'd most like someone to look at.

## <a name="sizes-and-hashes"></a>File sizes and hashes

The main install. The other files, your own dumps and how to check a hash are on the [hashes page](HASHES.md).

| File | Size | SHA-256 |
|---|---:|---|
| `IE123_EN_update_v1.5.0.7z` | 1,866,399,843 | f7fb0c34210e26aea843288a23c3e888621e43636cfde5bc4460b35745030ac8 |
| `IE123_EN_update_v1.5.0.cia` | 2,643,104,704 | 8121d51d2856a85740a2a3a8143d3d6cb35e820e01979b44c60ff7ea84fcd2f8 |
| `IE123_EN_update_v1.5.0_jpvoices.7z` | 1,859,644,769 | c38b6e000685a44380ad5d6db760f2ffc58bc47348597c2ce7f3e404c7bfee87 |
| `IE123_EN_update_v1.5.0_jpvoices.cia` | 2,672,985,024 | fc94cb806c1cad2290f81b923004089ce8e51b31acf81183b7df3b410ed0c78c |

## All the documents

- [INSTALL.md](INSTALL.md): full steps for every route, and how to go back
- [TROUBLESHOOTING.md](TROUBLESHOOTING.md): fixes for common problems
- [HASHES.md](HASHES.md): the size and SHA-256 of every file, and how to check them
- [RELEASE_NOTES.md](RELEASE_NOTES.md): what's new in 6.1
- [CHANGES.md](CHANGES.md): everything the patch changes, game by game
- [TESTING.md](TESTING.md): what's been tested, what hasn't, what to expect and reported issues
- [BUILD.md](BUILD.md): how I built it, step by step. The format tools are in [tools/](tools/).

## Credits

- luishidalgoa, for the Spanish patch for this compilation (inazuma-eleven-123-spanish), and its English fork by cyrilistuff (inazuma-eleven-123-english). They're the starting point for the text tools and the file layout. luishidalgoa agreed on their issue 110 that forks and glossary reuse are fine with credit.
- The Spanish-speaking community behind the Spanish translation: luishidalgoa, TitoGalan, Javiju555 (IE-repack) and everyone else who worked on it. The title banner pieces in the first game's menu come from their v3.0 release.
- Everyone on Discord who tried the tester builds and told me what broke. A lot of the fixes in version 5 started with your reports.
- Official English text, pictures and audio from the European and American releases and the DS versions are the reference wherever this patch matches them.
- GodMode9, Batch CIA 3DS Decryptor, xdelta3, makerom, Luma3DS, FBI and Checkpoint.

The tooling was written with LLM assistance (Claude, through Claude Code). Most of what ships is the official English from the European, American and DS releases, respelled into British and shortened or reworded with Claude's help where a line didn't fit or didn't match the Japanese. Lines with no official English, like the collection menus, were drafted with Claude, and Gemini drafted the opening song subtitles. The pictures still in Japanese were re-lettered with Claude's help, mostly from the games' own English lettering, with an inpainting model (LaMa) filling in the art behind. The voices are the official recordings, though a separation model (Demucs) removed a Japanese shout from under half a second of one movie. I directed the work and decided what went in.

This is a fan project. It isn't affiliated with or endorsed by Level-5 or anyone who owns the game.
