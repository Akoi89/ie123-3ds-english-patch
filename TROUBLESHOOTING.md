# Troubleshooting

Back to the [front page](README.md) or the [install guide](INSTALL.md).

## <a name="if-it-doesnt-work"></a>Common problems

The first five are about Route 1, patching your dump.

- **"target window checksum mismatch" (Route 1).** Almost always the source file, not the patch. The usual cause is a dump decrypted or trimmed in GodMode9: same size, different bytes, and the PC decryptor can't repair it afterwards. Dump it again as an encrypted CIA (Build CIA (legit)) and decrypt it on the PC.
- **Build CIA (standard) was used instead of (legit) (Route 1).** It decrypts while building, so it lands in the same trap.
- **A cartridge dump or a different version (Route 1).** Cartridge dumps aren't supported. Use the eShop v2.5.0 base and the v1.4.0 update.
- **Mixed voices (Route 1).** Use the update patch with the same voices as the base patch (English with English, Japanese with Japanese). Mixing them isn't tested.
- **Old xdelta3 (Route 1).** Version 3.2.0 is what I used.
- **Wrong region or edition.** This is for the Japanese compilation only.
- **Route 2: the file won't install on a console.** The file isn't signed, so the console needs Luma3DS (the usual 3ds.hacks.guide setup). Or use Azahar.
- **Routes 1 and 2 on a console with tester build 1 or 2: the game is Japanese, `Ver.1.1` shows on the game select, or the game crashes.** Those builds carried a revision number that a real 3DS didn't accept, so the console skipped the update. On Route 2 that left the Japanese game; on Route 1 the patched base ran on its own. Build 2.1 fixed it and later builds keep the fix. Redo Route 1 with the current patches (both of them are new), or install Route 2's new `.cia` over the old one. With the new update in use, the game select shows exactly `v6.1`, with nothing after it.
- **Real 3DS: Inazuma Eleven 1 crashes when you open Equip from Friends.** That was tester build 3 and earlier, on Route 3's base pack or on Route 1 without the update installed. It's been fixed since build 3.1. On Route 3, delete the old `00040000000BB800` folder and unzip the current pack. On Route 1, back up your save with Checkpoint, patch both of your original dumps again with the current patches, install both, then restore the save before you start the game.
- **The game select doesn't show exactly `v6.1`.** An old copy is still in use. `v5.13m` looks newer, but it's the older version 5. Route 2: install the new `.cia` over the old one (FBI shows 1104 (1.5.0) for versions 5, 5.1 and 6.0 and the tester builds from 2.1 on too, so go by the game select). Route 3: delete the old `00040000000BB800` folder and unzip the new pack. Route 1: check you're starting the new output, not the old one.
- **Routes 1 and 2: the game crashes on a real 3DS.** Look for a `luma/titles/00040000000BB800` folder on the SD card and delete it, or move it somewhere else if it holds other mods. A Route 3 pack or old test files left there can crash the installed game. If there's no such folder, tell me what the crash screen says.
- **Route 2: the game stays Japanese.** Check the file's size and SHA-256 first, then that there's no `luma/titles/00040000000BB800` folder left on the SD card. Tell me your 3DS model, firmware and how you installed it. To undo it, see Going back under [Route 2](INSTALL.md#route-2-install-over-update-cia).
- **Route 3: the game crashes on a real 3DS with the with_update pack**, for example right after the Inazuma Eleven 1 opening video. That pack only fits Azahar with the update installed. Delete the `00040000000BB800` folder and unzip the current `IE123_EN_luma_base.zip` instead. A Route 3 folder left on the SD card can also break Routes 1 and 2, so delete it before you switch.
- **Route 3: the game crashes on a real 3DS with the base pack, as soon as it starts, on a Luma exception screen.** First make sure Route 1 or 2 isn't still installed, because the base pack can crash with either of them. Then check the base game's version in FBI (Titles, 00040000000BB800). With the v1.4.0 update installed, a base below 2128 (2.5.0), such as 48 (0.3.0), makes the console run the update's code, and the base pack is only built for the v2.5.0 base game's code. Delete the `SD:\luma\titles\00040000000BB800` folder on the SD card (not the game in FBI), or move it if it holds other mods, and use [Route 2](INSTALL.md#route-2-install-over-update-cia) instead. Route 2 should work on an older base too, because its update takes priority, but I haven't tried it yet, so please tell me how it goes.
- **Route 3: the game stays Japanese.** Game patching is off, or the folder name isn't exactly `00040000000BB800`.
- **Route 3 together with Route 1 or 2.** Not supported, and it can crash a real 3DS. Undo one before using the other.

If you're stuck, open an issue and tell me which route you used. For Route 1, also tell me how you dumped the game and the size in bytes of your decrypted file. Those two usually sort it.
