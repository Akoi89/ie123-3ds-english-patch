# Inazuma Eleven 1, 2, 3!! English patch (3DS), version 6.1

Version 6.1 is a round of small fixes, many of them from players' reports, for the Japanese 3DS Inazuma Eleven 1, 2 and 3!! collection. If this is your first install of this unofficial patch, start with the [README](README.md).

## <a name="what-this-build-fixes"></a>Changes since version 6.0

- Special Training results show the whole message. In Inazuma Eleven 1 and 2 the box cut off the end, so it said "Mark's Guard" and not what happened to it. In 3, the message for a stat already at its highest lost its last line.
- Names are whole on Inazuma Eleven 1's Equip and Team Strip screens, which cut them after six letters. After a match in Inazuma Eleven 1 or 2, the end of an eight-letter name no longer turns up again over a portrait. Players from schools with long names show their school year again.
- The letters a, e and s sit level in dialogue, where they stuck out a little above or below the line, and "that" no longer looks like "tha t".
- The trade prompt and the full bag message in Inazuma Eleven 1 and 2, which each lost a line, fit their boxes.
- Inazuma Eleven 3's card question names the right column, where it always said column A. Scouting hints that called Shopping Alley "Entertainment Alley", and a few that said "tickets" for maps, are corrected.
- With the Japanese voices, the credits have the voice cast in Inazuma Eleven 1 and 2 and the theme songs in 2 in English letters. Inazuma Eleven 3's staff names are still Japanese.
- In Inazuma Eleven 2, the Raimon label on the town map isn't covered any more, Multiplayer is centred on the title menu, and the help page headings have no stray specks.
- Ogre's binder buttons and Special Training header are tidied up.

The [changelog](CHANGES.md) has the full list.

## Version history

- **6.1:** small fixes, many of them from players' reports, and, with the Japanese voices, English letters in more of the credits.
- **6.0:** more than 500 corrected lines, retimed subtitles, and graphics and pop-ups that were cut off or partly Japanese.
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

- Route 2, installed over your game: `IE123_EN_update_v1.5.0.7z` or `IE123_EN_update_v1.5.0_jpvoices.7z`. Unpack and install the `.cia`.
- Route 3, a Luma3DS folder: `IE123_EN_luma_base.zip` or `IE123_EN_luma_base_jpvoices.zip` for a real 3DS, or Azahar without the v1.4.0 update, and `IE123_EN_luma_with_update.zip` or `IE123_EN_luma_with_update_jpvoices.zip` for the Azahar emulator on PC with the update installed.
- Route 1, patching your own dump: `IE123_EN_base.xdelta` with `IE123_EN_update.xdelta`, or the two `_jpvoices` patches together.

You need your own eShop copy (base v2.5.0), not a cartridge dump. Routes 1 and 2 also need Nintendo's v1.4.0 update; for Route 3's base pack it's optional. You also need a 3DS with custom firmware, or Azahar. For Route 1, make an encrypted GodMode9 dump and decrypt it on your PC. One decrypted inside GodMode9 won't patch.

To update: install the new Route 2 `.cia` over the old one; for Route 3, delete the old folder and unzip the new pack; for Route 1, patch your original dumps again.

`IE123_EN_RHDN_v6.1.zip` and `IE123_EN_README_v6.1.txt` are the romhacking.net copy of Route 1.

Don't mix new and old files, as program code changed. The game select should read `v6.1` exactly (`v5.13m` is version 5). Saves carry over, but on a 3DS back yours up with Checkpoint first, because installing a patched dump can remove the save. Restore it before you start the game.

## Testing

I tested 6.1 on the Azahar emulator, and what I did and didn't see is on the [testing page](TESTING.md). I haven't run it on a console yet. On my original 3DS, 6.0's English-voice update (Route 2) ran well in all three games on top of Route 1's patched base game. NightTunes02 finished Inazuma Eleven 2 (Blizzard) on their own 2DS with 6.0's Japanese-voice patches (Route 1). Nobody has told me about Route 3 on a console with 6.0 yet.

## <a name="what-to-expect"></a><a name="known-problems"></a>Known issues

- A few words and Yes, No or OK buttons may still have a loose gap.
- Player short names only go up to 8 letters, so longer ones are cut down, like "Stonew'l".
- With the Japanese voices, Inazuma Eleven 3's staff names are still in Japanese in the credits.
- With the Japanese voices, some Inazuma Eleven 1 cutscene subtitles can still come a little early or late.
- With the Japanese voices, a short speech near the start of one Inazuma Eleven 3 cutscene has no subtitle (two lines).
- The captions in Inazuma Eleven 3's promo videos are part of the video and are still Japanese.
- Some Inazuma Eleven 2 wireless and StreetPass graphics may still be Japanese.

## Reported issues

- One tester's Azahar crashed on Route 3, and I haven't been able to make it happen here. If it does for you, delete the folder and use Route 2.
- One tester's console crashed on a side tackle in the first Inazuma Eleven 1 match, on an early build. I haven't checked whether it still happens.

A screenshot and where you were is plenty for the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues).

## Credits

- luishidalgoa, for the Spanish patch for this compilation, and its English fork by cyrilistuff, the starting point for the text tools and file layout.
- The Spanish translation community (TitoGalan, Javiju555 and others). Their v3.0 title banner pieces are in the first game's menu.
- Everyone on Discord who tried the tester builds and told me what broke.
- The official English releases, the reference for text, graphics and audio.
- GodMode9, Batch CIA 3DS Decryptor, xdelta3, makerom, Luma3DS, FBI and Checkpoint.
- The tooling was written with LLM assistance (Claude, through Claude Code).

This is a fan project and isn't affiliated with or endorsed by Level-5 or anyone who owns the game.
