# Tools

These are the format tools I used to build the English patch, cleaned up so other people can use them on the game's files. They're small Python scripts, one per job, and each one has a longer explanation at the top of the file.

## Before you start

- There's no game data in here: no text, fonts, pictures, sound or code from the game. You need your own copy of Inazuma Eleven 1, 2, 3!! Endou Mamoru Densetsu, dumped and decrypted, and you get the files out of it yourself.
- I left out the one-off probes, emulator scripts and audit code I wrote along the way, because they only made sense against my own build folders. What's here is the part that's clean enough to reuse.
- They check their own output where they can, but they're still tinkering tools. Keep backups of your originals.

## What you need

- Python 3.8 or newer, and nothing else. They only use the standard library. On macOS and Linux the command may be `python3` rather than `python`.
- xdelta3, only for `build_xdelta.py`.
- The game's files, which any 3DS extraction tool will get out of a decrypted dump. `archive.fa`, the `cro` folder and `.crr/static.crr` are in the romfs; `code.bin` is in the exefs. Make IPS patches against the decompressed `code.bin`, since that's what Luma3DS patches. Most extraction tools decompress it for you.
- If you have the update installed, its files too. The update is small and doesn't carry `archive.fa`, but it has its own `cro` folder and `static.crr`, and those are what the game runs once the update is installed.

## What's here

| Script | What it does |
| --- | --- |
| `fa_tool.py` | Lists, extracts and replaces the files packed inside `archive.fa`, the big archive that holds almost all of the game's data. It can also rebuild the archive without the gaps that replacing files leaves behind, and compare two archives file by file. |
| `str_tool.py` | Exports the names and short texts in the `.STR` string files (items, players, moves) to a text file you can edit, and writes your edits back in place. |
| `cro_tool.py` | Edits the game's code modules (the four `.cro` files in the `cro` folder). `room` shows how much space a string has, `patch` changes it and fixes that module's checksums, and `crr` updates the list in `static.crr` once you've finished with the modules. |
| `ips_tool.py` | Makes and applies IPS patches. Luma3DS can apply a `code.ips` to `code.bin` when the game starts, so a code change can ship as a small patch. |
| `build_xdelta.py` | Builds an xdelta patch for a whole decrypted game image (`.cci`/`.3ds` or `.cia`) that also works on other people's decrypts of the same game, then tests it three or four ways (listed below). |
| `scan_paths.py` | Looks through a patch or an unzipped release for your user name and folder paths before you publish it. It picks up your user name and home folder by itself, and you can add more words with `--needle`. |

Run any of them with `--help` to see its commands, and read the top of the file for the details.

## A first edit

This changes an item name in the first game. Run the commands from the `tools` folder.

```
python fa_tool.py extract archive.fa work --filter "inazuma1/data_iz/logic/item.STR"
python str_tool.py export work/inazuma1/data_iz/logic/item.STR item.txt
```

Open `item.txt` in a text editor that saves UTF-8. Each line is an offset, a tab and a string. Change the text but leave the offset and the tab alone. Codes in curly brackets like `{0A}` are bytes the game uses for things like line breaks, so keep them. The new text has to fit in the space the old one had, and the import tells you which lines don't.

One catch with this file: the item panels don't draw plain ASCII letters, so `Potion` won't show up right there. Type full-width letters instead (`Ｐｏｔｉｏｎ`). They take two bytes each, so they use up the space twice as fast.

```
python str_tool.py import work/inazuma1/data_iz/logic/item.STR item.txt item_new.STR
python fa_tool.py replace archive.fa archive_new.fa --member "inazuma1/data_iz/logic/item.STR=item_new.STR"
```

`replace` writes a file back in its old place if it fits, and at the end of the archive if it doesn't, so the archive grows a little each time. When you're done, `python fa_tool.py rebuild archive_new.fa archive_packed.fa` packs it tight again.

To try it, rename the result to `archive.fa` and put it where your setup loads replacement game files from. On a 3DS with Luma3DS that's `luma/titles/00040000000BB800/romfs/archive.fa` on the SD card, with game patching turned on in the Luma3DS settings. Emulators with mod folders take the same `romfs` layout.

The tools never overwrite a file that's already there, so when you run a step again, delete the old output first or give it a new name.

## Things I learned the hard way

- **Edited code modules need new checksums in two places.** Each `.cro` starts with checksums of its own sections, and `static.crr` holds a checksum of the first 128 bytes of each module. The stock system checks both. Luma3DS and emulators may not, so a stale file can look fine while you test, which is why I keep them right anyway. `cro_tool.py patch` redoes the first, and `cro_tool.py crr` redoes the second once all four modules are final.
- **The update has its own copies.** Patch the update's `cro` folder and `static.crr` as well as the base game's.
- **A string in a code module can't run into the next address the loader fixes up.** When a module loads, some words in it get rewritten with real memory addresses. If a longer string runs over one of those words, the loader overwrites part of your text, which can garble it or crash the game. `cro_tool.py room` tells you where the next one is.
- **If you move a string to a new spot, start it at an address divisible by 4.** The game copies some strings with instructions that need that alignment. An emulator doesn't care, so it looks fine there and then crashes on a real 3DS.
- **A patch made against your own decrypt only works on your own decrypt.** Every decrypt gets fresh random bytes in its header, so a normal xdelta copies yours and fails for everyone else with "target window checksum mismatch". `build_xdelta.py` makes the patch against a copy with that header area scrambled, then applies it to your real file, to a second decrypt if you give it one, to a copy with only the random bytes changed, and to a copy with the whole header area changed. Every one has to come out identical to the target.

## Credits

The archive layout was first worked out by luishidalgoa for the [Spanish translation](https://github.com/luishidalgoa/inazuma-eleven-123-spanish). The toolkit in that repository (`tools/src/ie123kit`, whose project file lists an MIT license) reads far more of the game's formats than these scripts do, including fonts, textures and video, so if you want to read a format, start there. What I mostly needed on top of it was writing things back in a way the game still accepts. cyrilistuff's [English fork](https://github.com/cyrilistuff/inazuma-eleven-123-english) of that project was also a starting point.

## License

The scripts in this folder are MIT licensed, see [LICENSE](LICENSE). That covers the tools only, not the patches or the rest of this repository.
