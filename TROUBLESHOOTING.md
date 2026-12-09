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
- **Routes 1 and 2 on a console with build 1 or 2: the game is Japanese, `Ver.1.1` shows on the game select, or the game crashes.** Builds 1 and 2 carried a revision number that a real 3DS didn't accept, so the console skipped the update. On Route 2 that left the Japanese game; on Route 1 the patched base ran on its own. Build 2.1 fixed it and later builds keep the fix. Redo Route 1 with build 4's patches (both of them are new), or install Route 2's new `.cia` over the old one. With the update in use the game select shows `Test  4`.
- **Real 3DS: Inazuma Eleven 1 crashes when you open Equip from Friends.** That was build 3 and earlier (3.1 and 4 fix it), on Route 3's base pack or on Route 1 without the update installed. On Route 3, delete the old `00040000000BB800` folder and unzip the build 4 pack. On Route 1, patch your base dump again with build 4.
- **The game select says `Test  3.1`, `Test  3` or `Test  2`, not `Test  4`.** An old copy is still in use. Route 2: install the new `.cia` over the old one (FBI shows 1104 (1.5.0) for all of these builds, so go by the game select). Route 3: delete the old `00040000000BB800` folder and unzip the new pack. Route 1: check you're starting the new output, not the old one.
- **Route 2: the game stays Japanese.** Check the file's size and SHA-256 first, then that no `code.ips` or old test folder for this game is left on the SD card. Tell me your 3DS model, firmware and how you installed it. To undo it, see Going back under [Route 2](INSTALL.md#route-2-install-over-update-cia).
- **Route 3: the game crashes on a real 3DS**, for example right after the Inazuma Eleven 1 opening video. That's the with_update pack, which only fits Azahar with the update installed, or the base pack from before this fix. Delete the `00040000000BB800` folder and unzip the current `IE123_EN_luma_base.zip` instead. A Route 3 folder left on the SD card can also break Routes 1 and 2, so delete it before you switch.
- **Route 3: the game stays Japanese.** Game patching is off, or the folder name isn't exactly `00040000000BB800`.
- **Routes 2 and 3 together.** Not supported. Undo one before using the other.

If you're stuck, open an issue and tell me which route you used. For Route 1, also tell me how you dumped the game and the size in bytes of your decrypted file. Those two usually sort it.
