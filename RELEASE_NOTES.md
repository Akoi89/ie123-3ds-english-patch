# Inazuma Eleven 1, 2, 3!! English patch (3DS), version 6.0

Version 6.0 fixes text, pictures and movie subtitles in the Japanese 3DS Inazuma Eleven 1, 2 and 3!! collection. New to this unofficial patch? Start with the README.

## What this build fixes

Changes since version 5.1:

- **Lines that said the wrong thing.** The scripts were checked against the Japanese again, and more than 500 lines are corrected. Some said the opposite of what they should. Inazuma Eleven 2 scouting directions that sent you to Fuji Forest name the right place now.
- **Messages and titles that were cut off.** Pop-ups that lost the end of a sentence fit now, and so do "Flash Training Facility" and long goal lists. Team titles like "Fitnss Fans" are spelled out.
- **Descriptions and saves.** Wrong item and player text is fixed, Inazuma Eleven 3's Premium Scouting list is in English, and so are the save-error messages.
- **Movie subtitles.** Many Inazuma Eleven 3 cutscenes now follow the Japanese voices, not the English dub. A few English-voice lines are fixed too.
- **Pictures.** No more Japanese under the offside, foul and result pictures, or on a few menu and help pictures. Cut-off ones are whole, Inazuma Eleven 1's pictures use British wording ("Football Blog"), and the museum song cards are tidied up, with a faint smudge left on a couple.
- **Line-ups and Inazuma Eleven 3 screens.** Line-up names sit better, player card names stay inside their plates, bracket names aren't drawn twice, and the Training Facility texts and a Move Binder title are fixed.
- **Leftover Luma files.** An old `luma/titles/00040000000BB800` folder could crash Routes 1 and 2 on a real 3DS, because Luma3DS wrote over my code. I've moved that code, but leftover Route 3 files can still clash, so delete the folder first. On my original 3DS, 6.0 runs with an empty folder there.

The full list is on the [change list](CHANGES.md).

## Version history

- **6.0:** text, subtitle and picture fixes.
- **5.1:** a team swap bug in the original Inazuma Eleven 1, and spacing fixes.
- **5:** first public version, with a console crash fix and opening subtitles.
- **4:** scout search screens, name tags and menu clean-ups.
- **3.1:** no more console crash on Inazuma Eleven 1's Equip screen.
- **3:** scout screens, move banners, accents and name entry.
- **2.1:** a real 3DS uses my update now; before, it was skipped.
- **2:** New Game no longer gets stuck.
- **1:** the first tester build.

## Files

Pick English (default) or Japanese voices. Sizes and hashes are on the [hashes page](HASHES.md).

- **Route 2, install over your game:** `IE123_EN_update_v1.5.0.7z` or `IE123_EN_update_v1.5.0_jpvoices.7z`. Unpack and install the `.cia`.
- **Route 3, a Luma3DS folder:** `IE123_EN_luma_base.zip` or `IE123_EN_luma_base_jpvoices.zip` for a real 3DS, or Azahar without the v1.4.0 update, and `IE123_EN_luma_with_update.zip` or `IE123_EN_luma_with_update_jpvoices.zip` for the Azahar emulator on PC with the update installed.
- **Route 1, patch your own dump:** `IE123_EN_base.xdelta` with `IE123_EN_update.xdelta`, or the two `_jpvoices` patches together.

You need your own eShop copy (base v2.5.0), not a cartridge dump. Routes 1 and 2 also need Nintendo's v1.4.0 update; for Route 3's base pack it's optional. You also need a 3DS with custom firmware, or Azahar. For Route 1, make an encrypted GodMode9 dump and decrypt it on your PC. One decrypted inside GodMode9 won't patch.

To update: install the new Route 2 `.cia` over the old one; for Route 3, delete the old folder and unzip the new pack; for Route 1, patch your original dumps again.

`IE123_EN_RHDN_v6.0.zip` and `IE123_EN_README_v6.0.txt` are the romhacking.net copy of Route 1.

Don't mix new and old files, as program code changed. The game select should read `v6.0` exactly (`v5.13m` is version 5). Saves carry over, but on a 3DS back yours up with Checkpoint first, because installing a patched dump can remove the save.

## Known problems

I tested 6.0 on the Azahar emulator, and what I did and didn't see is on the [testing page](TESTING.md). On my original 3DS I ran 6.0's English-voice install-over update (Route 2) on top of Route 1's patched base game. I walked around in all three games, and saved and loaded, and everything my saves could reach worked. Then I deleted the update and opened all three games again on the patched base game alone. On a console, I haven't run 6.0 with the Japanese voices, with Route 1's patched update or on Route 3 yet, and I haven't played it for long.

- A few words and Yes, No or OK buttons may still have a loose gap.
- With the Japanese voices, some of the credits are still in Japanese: the voice cast in Inazuma Eleven 1 and 2, the theme songs in 2, and all the staff names in 3.
- With the Japanese voices, some Inazuma Eleven 1 cutscene subtitles can still come a little early or late.
- With the Japanese voices, a short speech near the start of one Inazuma Eleven 3 cutscene has no subtitle (two lines).
- The captions in Inazuma Eleven 3's promo videos are part of the video and are still Japanese.
- Some Inazuma Eleven 2 wireless and StreetPass pictures may still be Japanese.
- One tester's Azahar crashed on Route 3; if it happens, use Route 2.

A screenshot and where you were is plenty for the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues).

## Credits

- luishidalgoa, for the Spanish patch for this compilation, and its English fork by cyrilistuff, the starting point for the text tools and file layout.
- The Spanish translation community (TitoGalan, Javiju555 and others). Their v3.0 title banner pieces are in the first game's menu.
- Everyone on Discord who tried the tester builds and told me what broke.
- The official English releases, the reference for text, pictures and audio.
- GodMode9, Batch CIA 3DS Decryptor, xdelta3, makerom, Luma3DS, FBI and Checkpoint.
- The tooling was written with LLM assistance (Claude, through Claude Code).

This is a fan project and isn't affiliated with or endorsed by Level-5 or anyone who owns the game.
