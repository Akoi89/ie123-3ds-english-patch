# IE123 StreetPass Tool

A small Homebrew Launcher app for Inazuma Eleven 1･2･3!! on 3DS. Some players in all three games only unlock when you pass people on StreetPass, which is hard to do now. This app raises the StreetPass count in your save so the game unlocks all of them itself.

It works with the Japanese game and with my English patch. I've tested it on the Azahar emulator and on one original 3DS (installed game, English patch tester build 2.1). I haven't tried it with a cartridge yet.

Download `IE123_StreetPass_Tool.3dsx` from the [releases page](https://github.com/Akoi89/ie123-3ds-english-patch/releases).

## What it does

- The game keeps how many people you've passed in `Menu.sav`, a 24-byte file in the save. The app sets that count to 48 if it's below 45, which is the most the game ever asks for.
- It changes nothing else and never touches your story saves (`ina*_save.dat`).
- The next time you reach the screen where you pick a game, the game hands out the unlocks itself, one "Congratulations!" message at a time (27 of them on a save that has none yet). Each one says which chapter those players turn up from. The last one says all StreetPass characters and items are unlocked.
- If your count is already 45 or more, or everything is unlocked, it tells you and writes nothing.

## How to use it

1. You need a 3DS with custom firmware and the Homebrew Launcher. Copy `IE123_StreetPass_Tool.3dsx` to the `3ds` folder on your SD card.
2. Back up your save with Checkpoint and copy that backup to your PC. The app makes its own backup too, but it sits on the same SD card.
3. Close the game completely (HOME, then Close).
4. Open the app from the Homebrew Launcher and press A. If you have both the installed game and a cartridge, it asks which save to use.
5. Press Y to unlock. On the next screen A backs up your save first and then unlocks; Y unlocks without a backup.
6. When it says "Done!", press START to leave, start the game and go to the screen where you pick a game. Press A on each message until they stop.

With the Japanese game the messages are in Japanese, headed `おめでとうございます！`.

## Undoing it

Backups go to `sd:/3ds/IE123_StreetPass_Tool/backups/<date_time>/`. To put one back, run the app, press X and pick the folder. Y puts back only `Menu.sav` and keeps your progress; A puts back every file in the backup, so anything you've played since is lost. Your save as it is right then gets backed up first. I've only tested the Y restore, on Azahar.

## Building it

With devkitARM and libctru from devkitPro, run `sh build.sh` from the devkitPro msys2 shell. It builds in `/tmp` and copies the .3dsx to `build/`. The release file was built from this source, sha256 `22cef3e3632980de0339067d8c7d88e562cde4343a4756453c0b9b48bd25f9b7`.

## Credits

- The `Menu.sav` layout and the unlock table come from reading the game's own code. The community StreetPass Activator does the same job on a PC; I didn't use any of its code.
- devkitPro, devkitARM and libctru.
- The tooling was written with LLM assistance (Claude, through Claude Code).

This is a fan project. It isn't affiliated with or endorsed by Level-5 or anyone who owns the game.
