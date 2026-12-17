# Inazuma Eleven 1, 2, 3!! English patch (3DS), version 5

This is an unofficial English patch for the Japanese 3DS Inazuma Eleven 1, 2 and 3!! collection, and version 5 is the first version I'm putting out for everyone rather than for testers. New players should start with the README.

## What this build fixes

Changes since tester build 4, including a batch of fixes I'd finished before it that missed that build:

- **A crash on a real 3DS.** In Inazuma Eleven 2, a console could crash when a scouted player joined the team. I moved the message, and the recruit scene played through on my original 3DS.
- **Long text that broke or spilled.** Lines that ran long once a name was filled in could split mid-word or run past their box. They wrap between words now, including "<name> is leaving the team.", the reward box, the stat rise box, the sell prompt and Inazuma Eleven 2's "Learn" prompt.
- **Cut-off names, kits and manuals.** Team Strip lists no longer cut names off after ten letters. Move manual names are whole, and long names show in full on the Items screens and player cards.
- **Scout cards, recruit cards and name plates.** Inazuma Eleven 1 and 2 full names use proper English letters, evenly spaced on scout lists and cards. Inazuma Eleven 1's scout card no longer pushes a long name's nickname onto the plate edge, and its Items screen centres names. Inazuma Eleven 2's recruit card spells Hokkaido right, and Ogre's name plate no longer draws a "Q" over the portrait.
- **Small text and spacing.** Small lettering is spaced better. On Inazuma Eleven 1's wireless cards, "R a i mon" reads "Raimon" now, and the letters on the Zombie and Nathan plate and in "Condor" no longer touch. I redrew %, Q, W and w, and removed a faint fringe around some menu letters. The points box cut "pts" in two with a six-figure total and reads "999999 P" now.
- **Buttons, scout mail and blog.** Yes, No and OK buttons had a wide hole in the middle, like "N o". I closed it wherever I could find one. The scout message in Inazuma Eleven 1 and 2 puts the player's name on its own line and says where to type it. Blog posts use the game's own "Connect Mode" wording.
- **Leftover Japanese, spellings and codes.** I corrected many spellings. Leftover Japanese in item names and descriptions, and in Inazuma Eleven 3 and Ogre tournament names, is English. Inazuma Eleven 1's objective "Hit thelocker" reads "Hit the locker", and a line that showed a code ("%1FO") reads in full.
- **Openings.** The opening videos have English subtitles that match the song you hear: the opening on the game select screen in both voice versions, and in the Japanese-voice version the four game openings, which used to play the Japanese songs under lyrics written for the English dub.
- **Inazuma Eleven 3.** Team lists sort by English names. In Spark and Ogre, the Super Link help pictures are English. Two overflows, in the substitution banner and Ogre's points shop, are fixed.

The full list is on the [change list](CHANGES.md).

## Version history

- **5:** what's listed above, the first version for everyone.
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

Redo your route with the new files and don't mix them with old ones, as the game's program file changed. Saves carry over.

## Known problems

The testing status is on the [testing page](TESTING.md).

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
