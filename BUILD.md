# How version 5 was built

Versions 5.1 and 6.0 were built the same way, with the fixes on the [change list](CHANGES.md) added.

People have asked for the source and the build process, so here's how I put version 5 together, step by step. The reusable tools are in [tools/](tools/). Where a step used a third-party program, I name it. Where it used one-off scripts I wrote for a single job, I say so.

## What this can and can't do

- You can't rebuild the patch from this repository alone. It starts from your own dumps of the game, and none of the game's files are stored here: not the official English material, and not the text, pictures, fonts and audio I built from it. Those are the games' own assets, and I can't hand them out.
- What you can do is follow the same steps on your own dump, and use the tools to read and write the same formats.
- Many steps ran on one-off scripts. They were tied to my folders and to one fix each, so I didn't publish them. The tools in `tools/` are clean rewrites of the parts that are worth reusing, not the exact scripts I ran.

## 1. Dumping and decrypting

I dumped the eShop base game (version 2.5.0) and its update (version 1.4.0) from my own 3DS with GodMode9 as encrypted CIAs, then decrypted the base game on the PC with Batch CIA 3DS Decryptor. The patches are made against that decrypted file, which is why the install steps ask you to do it the same way. The update didn't need decrypting, and its patch works on the encrypted file as dumped. GodMode9's own decrypt gives a file of the right size with different bytes, and the patches won't apply to it.

To get at the files inside, I unpacked the game with ctrtool and 3dstool.

## 2. Unpacking archive.fa

Almost all the game's data sits in one big container, `archive.fa`, inside the RomFS (the game's read-only file system). luishidalgoa worked out its layout for the [Spanish translation](https://github.com/luishidalgoa/inazuma-eleven-123-spanish), and my build scripts read it with the reader from their toolkit. `tools/fa_tool.py` lists and extracts it.

Inside, the pictures and dialogue live in smaller containers again (`.arc` files holding textures and message files). I unpacked those with one-off scripts and the Spanish toolkit.

## 3. Where the English came from

- Most of the text is the official English from the European, American and DS releases. That covers the European 3DS release of the third game, the American eShop release of the first game, and the DS versions of the first two. The second game never had a 3DS English release.
- It's all respelled into British English, in all three games. Where an official line didn't fit the 3DS box, I shortened or reworded it with Claude's help.
- Lines with no official English at all, like the collection menus, were drafted with Claude. Gemini drafted the opening song subtitles. I directed the work and decided what went in.

There's no tool for this part. It was a lot of matching lines between versions, done with Claude's help and one-off scripts.

## 4. Putting the text back

The text isn't in one place. It's spread over:

- `.STR` string files for item, player, command and title names (`tools/str_tool.py` exports and imports them),
- the dialogue and message files inside the `.arc` containers,
- data tables that hold movie subtitles and other records,
- the game's code modules (CRO files), which hold most of the menu and on-screen labels (see step 5),
- a few layout scripts that place text on some menu screens.

Every English line has to fit the room the original used, or be moved somewhere with more room and pointed at. The `.STR` side is in `tools/str_tool.py`. The other formats were written back with one-off scripts.

## 5. Code patches

Some of the fixes are changes to the game's code rather than its data: more room for strings, wrapping and centring English lines, and letter spacing.

- **The code modules (CRO files).** I patched bytes inside them, then redid the checksums each one carries and the list of checksums in `static.crr`. The update has its own copies of these files, so they're patched too. `tools/cro_tool.py` does the checksum part and simple string patches. The bigger code changes were one-off work, made one at a time and each checked in an emulator or by running the patched code.
- **The main program (code.bin, the game's executable).** Some of the spacing and layout fixes live here instead, and so do the save-error messages. In the Luma route they ship as a small IPS patch, `code.ips`, which Luma3DS applies when the game starts. In the xdelta and update CIA routes the same change is built straight into `code.bin`, including the update's copy. `tools/ips_tool.py` makes and applies IPS patches.

## 6. Fonts

The game has three main fonts. The Latin letters of the main text font come from the official American release's font, and the small font's letters were drawn separately. I adjusted the spacing for English and redrew a few letters that didn't read well. The code patches in step 5 change how the game spaces letters in two of the fonts. All of this was done with one-off scripts, and there's no public font tool.

## 7. Pictures

- Where an official English version of a picture exists, I used it.
- Where none exists, I replaced the Japanese lettering with Claude's help, mostly matching the games' own English lettering, and used an inpainting model (LaMa) to fill in the art behind it.
- Every edited picture was checked side by side with the original.

The pictures are textures inside the `.arc` containers. I swapped them in with one-off scripts, and no public tool covers them.

## 8. Movies and voices

- **English voices (the default).** These are the official English recordings, taken from the DS versions first and the American 3DS release where a DS recording was missing. They were fitted into the 3DS game's own sound files. The second game's movie sound also comes from the DS English version, cut to match the picture where the two differ.
- **Japanese voices.** A second version keeps the original voices, credits song and credits length. The text and menus are the same. Two things differ in the pictures: the opening movies' English lyric subtitles follow the Japanese songs, and some of the credits stay in Japanese (the voice cast in Inazuma Eleven 1 and 2, the theme songs in 2, and all the staff names in 3).
- **Movies.** For the movies that had Japanese subtitles burned into the picture, I removed those and burned in English subtitles, using the official English text where there is one. The opening movies also got English lyric subtitles burned in. That meant decoding and re-encoding each movie with ffmpeg and the Mobiclip encoder, then putting it back in the game's movie format. In one movie, a separation model (Demucs) also removed a Japanese shout from under half a second of audio.

Those steps used one-off scripts.

## 9. Rebuilding the archive

Each changed file goes back into `archive.fa`. A file that fits in its old slot is written there, and a bigger one is added at the end with the entry pointed at it. A separate read-back then checks that every other file is still byte for byte the same. `tools/fa_tool.py replace` does this and `compare` does the read-back. Its `rebuild` command is the tidy alternative, which packs the whole archive again without gaps. I built the archive twice, once per voice set.

## 10. Packing the three routes

- **Route 1, xdelta.** I built the full patched game with makerom, then made the patch with xdelta3 against a copy of my decrypt with its header scrambled. Every decrypt has its own random header bytes. If xdelta3 can see mine, it copies them into the patch and the patch fails for everyone else. With them scrambled, it writes the right header bytes into the patch itself, so it works on other people's decrypts too. The update's small xdelta is made the same way. `tools/build_xdelta.py` does this and tests the result.
- **Route 2, install-over update CIA.** This is a new version of the update title holding the patched files and the code change. A one-off script builds it directly, with 3dstool for the file system and ctrtool to check the result. The signatures aren't valid after the change, as with any fan-made update CIA, and Luma3DS and Azahar accept it anyway. It's zipped with 7-Zip for the release.
- **Route 3, Luma zips.** The patched files go in the folder layout Luma3DS's game patching reads, with `code.ips` beside them. There's a base pack and a pack for use with the update, in both voice sets.

The packing scripts themselves are one-offs.

## 11. Checks before release

- **Hashes.** Each patch has to rebuild its target byte for byte from my own dump, from a copy with the header scrambled again, and from a fresh decrypt. A patch made without the scrambling has to fail on that fresh decrypt, which confirms the test would catch the problem.
- **Path scan.** Every file I publish is scanned for my own folder and user names (`tools/scan_paths.py`).
- **Byte checks.** The new build is compared against the previous one, so only the intended files changed and every fix accepted earlier is still in. These checks are one-off scripts.
- **Emulator.** Builds ran on Azahar throughout, driven by one-off scripts, and the final version 5 files were started there with both voice sets, apart from Route 3's base packs.
- **Hardware.** The final version 5 files ran on my own original 3DS, and so did 6.0's Route 2 update and Route 1 base game with English voices. The README's "How tested it is" section says which routes and voice sets that covered and what hasn't been run on a console yet. Discord testers ran earlier tester builds on their own New 3DS, New 2DS and Azahar.

## Credits

The tooling was written with LLM assistance (Claude, through Claude Code). Claude and Gemini also helped with the text and pictures, as steps 3 and 7 say, and the README's Credits section covers all of it. The third-party programs named above are GodMode9, Batch CIA 3DS Decryptor, ctrtool, 3dstool, makerom, xdelta3, 7-Zip, ffmpeg, the Mobiclip encoder, LaMa, Demucs, Luma3DS and Azahar, and the archive layout comes from luishidalgoa's Spanish translation.
