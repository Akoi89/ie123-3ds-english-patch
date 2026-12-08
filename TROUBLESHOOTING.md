# Troubleshooting

Back to the [front page](README.md) or the [install guide](INSTALL.md).

## If it doesn't work

The first five are about Route 1, patching your dump.

- **"target window checksum mismatch" (Route 1).** Almost always the source file, not the patch. The usual cause is a dump decrypted or trimmed in GodMode9: same size, different bytes, and the PC decryptor can't repair it afterwards. Dump it again as an encrypted CIA (Build CIA (legit)) and decrypt it on the PC.
- **Build CIA (standard) was used instead of (legit) (Route 1).** It decrypts while building, so it lands in the same trap.
- **A cartridge dump or a different version (Route 1).** Cartridge dumps aren't supported in this build. Use the eShop v2.5.0 base and the v1.4.0 update.
- **Mixed voices (Route 1).** Use the update patch with the same voices as the base patch (English with English, Japanese with Japanese). Mixing them isn't tested.
- **Old xdelta3 (Route 1).** Version 3.2.0 is what I used.
- **Wrong region or edition.** This is for the Japanese compilation only.
- **Route 2: the file won't install on a console.** The file isn't signed, so the console needs Luma3DS (the usual 3ds.hacks.guide setup). Or use Azahar.
- **Routes 1 and 2 on a console with build 1 or 2: the game is Japanese, `Ver.1.1` shows on the game select, or the game crashes.** Builds 1 and 2 carried a revision number that a real 3DS didn't accept, so the console skipped the update. On Route 2 that left the Japanese game; on Route 1 the patched base ran on its own. Build 2.1 fixes it. Redo Route 1 with the new update patch (the base patch is unchanged), or install Route 2's new `.cia` over the old one. With the update in use the game select shows `Test  2`.
- **Route 2: the game stays Japanese.** Check the file's size and SHA-256 first, then that no `code.ips` or old test folder for this game is left on the SD card. Tell me your 3DS model, firmware and how you installed it. To undo it, see Going back under [Route 2](INSTALL.md#route-2-install-over-update-cia).
- **Route 3: the game crashes on a real 3DS.** Known problem, for example when starting a new Inazuma Eleven 1 game. Luma writes its own file-redirect code into the same spare space in the game code that my code patch uses. Not fixed in build 2.1, so use Route 3 on Azahar only for now. An old Route 3 folder left on the SD card crashes Routes 1 and 2 the same way, so delete it before you switch.
- **Route 3: the game stays Japanese.** Game patching is off, the folder name isn't exactly `00040000000BB800`, or the v1.4.0 update isn't installed (the pack needs it).
- **Routes 2 and 3 together.** Not supported. Undo one before using the other.

If you're stuck, open an issue and tell me which route you used. For Route 1, also tell me how you dumped the game and the size in bytes of your decrypted file. Those two usually sort it.
