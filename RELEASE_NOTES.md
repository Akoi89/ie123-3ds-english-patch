# Inazuma Eleven 1, 2, 3!! English patch (3DS), version 5.1

Version 5.1 follows version 5 with fixes for the team screen, the Special Moves screen and the shops in the Japanese 3DS Inazuma Eleven 1, 2 and 3!! collection. If you're new to this unofficial English patch, start with the README.

## What this build fixes

Changes since version 5:

- **Vanishing players in Inazuma Eleven 1.** Some story scenes (the start of chapter 4 is one) put a player from Stock into the group of four you walk around with. If you then swapped anyone on the team screen, a different reserve could be deleted and the walking player listed twice. The bug is in the original game. The update stops it, but a player you've already lost doesn't come back, and one you already have twice stays that way.
- **Special Moves partner list in Inazuma Eleven 1.** Long names were cut after five letters ("Natha", "Talis") and the rest ran into the next row. Every name shows whole now, and so does the player box above the list.
- **Overwrite question in Inazuma Eleven 1.** When a new move replaced an old one, the first line was a letter too long, so the "e" of "move" dropped onto its own line and pushed the rest over the Yes and No buttons. I've shortened it to two lines, "The old move" and "will be lost. OK?".
- **Shop titles in Inazuma Eleven 1.** The school shop's header read "y Raimon" and the box beside it "Bu". It's "School Shop" now, with Buy or Sell beside it, and the longest shop name, "Big Sports Shop", fits too.
- **Shop player names in all three games.** On the shop's top screen, letters touched or split inside a name ("Na than", "Ke vin"). That one came from my own patch, and it was there in earlier versions too. The names are evenly spaced now.
- **Equipment stat words in Inazuma Eleven 1.** When you pick a piece of equipment in the shop, the stat it raises shows on the top screen, and words like "Guard" had letters touching. They're spaced like the names now, and the word is centred.

The full list is on the [change list](CHANGES.md).

## Version history

- **5.1:** a bug in the original Inazuma Eleven 1 that could delete a player on a team swap, the Special Moves partner list, the overwrite question, shop titles, and letter spacing on the shops' top screen in all three games.
- **5:** the first version for everyone, with a real 3DS crash fixed in Inazuma Eleven 2, long text and names that no longer break or get cut, better letter spacing, and subtitles on the openings.
- **4:** scout search screens, pitch name tags, names that didn't fit, several Inazuma Eleven 2 menus, save slot and Extras clean-ups.
- **3.1:** no more real 3DS crash on Inazuma Eleven 1's Equip screen; Swap Members messages show in full; some song pictures cleaned up.
- **3:** scout screens, duel plates, move banners, accents, name entry and many small pictures.
- **2.1:** a real 3DS uses my update now; before, it was skipped.
- **2:** New Game no longer gets stuck in Inazuma Eleven 1 and 3.
- **1:** the first tester build.

## Files

Pick English voices (default) or Japanese; all else is the same. Sizes and hashes are on the [hashes page](HASHES.md).

- **Route 2, install over your game:** `IE123_EN_update_v1.5.0.7z` or `IE123_EN_update_v1.5.0_jpvoices.7z`. Unpack and install the `.cia`.
- **Route 3, a Luma3DS folder:** `IE123_EN_luma_base.zip` or `IE123_EN_luma_base_jpvoices.zip` for a real 3DS, and `IE123_EN_luma_with_update.zip` or `IE123_EN_luma_with_update_jpvoices.zip` for the Azahar emulator on PC with the update installed.
- **Route 1, patch your own dump:** `IE123_EN_base.xdelta` with `IE123_EN_update.xdelta`, or the two `_jpvoices` patches together.

You need your own eShop copy of the game (base v2.5.0 plus the v1.4.0 update) and a 3DS with custom firmware, or Azahar. Cartridge dumps aren't supported. Route 1 needs an encrypted GodMode9 dump that you decrypt on your PC. A dump decrypted inside GodMode9 gives a file of the right size that the patch rejects.

Redo your route with the new files and don't mix them with old ones. The main program file is the same as version 5's, but some game code in the data changed. The game select should then read exactly `v5.1`, with nothing after it; `v5.13m` is the older version 5. Saves carry over.

## Known problems

The testing status is on the [testing page](TESTING.md). I've seen the fixes above working on the Azahar emulator, some in the final 5.1 files and the rest in test builds just before it, and the school shop's Buy title on my original 3DS in one of those builds. I've also started the final 5.1 files of every route on Azahar with both voice sets. The team screen fix also worked on my original 3DS with a test save, using 5.1's English-voice Route 2 update. I haven't run the other patch files on a console yet.

- A few small-font words still have a loose gap, as does a name with a "k" in Inazuma Eleven 2's blog.
- A few Yes, No and OK buttons may still have a wide gap, on screens I couldn't reach.
- Two Inazuma Eleven 2 help pictures (the team match screens) still show Japanese team names inside their screenshot.
- The captions in Inazuma Eleven 3's promo videos are part of the video and are still Japanese.
- Some Inazuma Eleven 2 wireless and StreetPass pictures may still be Japanese, since one console can't reach them.
- One tester's Azahar crashed on Route 3; if it happens, use Route 2.

A screenshot and where you were is plenty for the [Issues page](https://github.com/Akoi89/ie123-3ds-english-patch/issues).

## Good to know

These aren't bugs, just things that work differently from what you might expect.

- In dialogue, "a" and "t" sit a little apart, as in the official English release.
- On a real 3DS, use the Route 3 base pack. The with_update pack is for Azahar with the update installed, and on a console it can crash after the Inazuma Eleven 1 opening video.
- On Routes 2 and 3 the HOME banner and Manual stay Japanese. Route 1 changes them.

## Credits

- luishidalgoa, for the Spanish patch for this compilation, and its English fork by cyrilistuff, the starting point for the text tools and file layout.
- The Spanish-speaking community behind the Spanish translation (luishidalgoa, TitoGalan, Javiju555 and everyone else who worked on it). Their v3.0 title banner pieces are in the first game's menu.
- Everyone on Discord who tried the tester builds and told me what broke. A lot of the fixes in version 5 started with your reports.
- The official English releases, the reference for text, pictures and audio.
- GodMode9, Batch CIA 3DS Decryptor, xdelta3, makerom, Luma3DS, FBI and Checkpoint.
- The tooling was written with LLM assistance (Claude, through Claude Code).

This is a fan project and isn't affiliated with or endorsed by Level-5 or anyone who owns the game.
