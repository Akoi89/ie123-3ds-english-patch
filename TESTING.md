# Testing status and known problems

Back to the [front page](README.md).

## Testing status

Finished: every patch rebuilds its target byte for byte from my own dump, from a second independent decrypt, and from copies with the file header scrambled. The patched game boots all four titles (Inazuma Eleven 1, 2, and 3 Ogre and Spark) to English menus in Azahar. The HOME Menu banner, icon and Manual are English inside the patched file (I checked the file, not HOME itself). On a real 3DS (my own original 3DS, eShop base v2.5.0), Route 2 with the English-voices file of build 2.1 reaches the game select in English with `Test  2` in the bottom right corner, then the Inazuma Eleven 1 title screen and save-slot screen in English, and Inazuma Eleven 1 as far as the clubroom with English text and English voices. On the same console, Route 3's base pack with English voices played into the start of all three games in English with no crash, and Inazuma Eleven 1 the same again with Nintendo's v1.4.0 update installed.

Not tried yet: Route 1 and the Japanese-voice files on a real 3DS, Inazuma Eleven 2 and 3 on a real 3DS with Routes 1 and 2, anything past the clubroom in Inazuma Eleven 1 on a real 3DS, and dumps from any console but mine. Apart from the runs above, it's tested on Azahar only. If you try it on a console, please tell me your 3DS model, its firmware version and whether you installed the update. The encrypted hashes on the [hashes page](HASHES.md) come from one console, so if you're one of the first to try it, please also tell me your encrypted base CIA's SHA-256, whether it matches or not.

Routes 2 and 3 were tried on Azahar, with both English and Japanese voices. On a real 3DS, Route 3 needs the base pack (see the [install guide](INSTALL.md#route-3-luma-pack)). Whichever route you use, please tell me which one, your console and how it went. A report from a real 3DS is the most useful thing you can send.

If you tried build 1 or 2 on a console, the console skipped my update. On Route 2 you saw the plain Japanese game, and on Route 1 my patched base game ran on its own, a version I'd only checked as far as the first text box of each game. Azahar doesn't check this, which is why my tests missed it. On Route 2 the game select shows `Test  2` once the update is in use; if it still shows Ver.1.1, the update isn't in use.

If you hit a crash, garbled text or a line that doesn't fit its box, I'd like to hear about it. A screenshot and where in the game it happened is plenty.

## Please check these if you get there

I don't have saves that far in or a second console, and on a real 3DS I've only got as far as the Inazuma Eleven 1 clubroom, so I haven't seen these. If you get there, please tell me how they look:

- Later Inazuma Eleven 1: a match with a goal shout, half time, the second half or extra time, the Items rows and Play Records.
- Later Inazuma Eleven 2: the training result labels and the Friends page.
- Inazuma Eleven 3 (Ogre and Spark) past the first chapter: the team screens, the pre-match team intros, Substitution, Continue after a lost match, a team of 11 or more players, the Spark Premium Link screen and the Spark Extras.
- A save from the unpatched Japanese Inazuma Eleven 2: whether the first screen after Continue shows the English place name and Task line. In Inazuma Eleven 1 and 3 they start in Japanese (see Known problems).
- Inazuma Eleven 3 Bomber: it shares its files with Spark and its title and opening are in English, but nobody has played further on it yet.
- Inazuma Eleven 2 Blizzard: it shares its files with Firestorm and its opening is in English, but nobody has played further on it yet.
- The Ogre Info, Records and Album pages.
- The names on the match screen in the bigger font, especially letter pairs like "co", "as" and "ea". They should sit close without touching.
- Anything over local wireless with a second console: hosting, joining, trading, team plates on linked screens and the result screens, in all three games.
- StreetPass.
- A real 3DS: whether all three games boot, whether the HOME Menu banner and HOME Manual look right, and the team names and Objective line before an Inazuma Eleven 2 match.

## Known problems

- In Inazuma Eleven 1 and 2, names longer than about six letters get cut short on the VS plate before a duel.
- In Inazuma Eleven 1's binder, the Rival Teams page shows junk after the school name for players from seven schools with longer English names (Royal Academy, Brainwashing, Shuriken, Kirkwood, Inazuma Kids, Umbrella and Veterans). A fix is in testing for the next build.
- On Inazuma Eleven 2 field screens, a few letter pairs in the name boxes run into each other.
- A few words in the small font have a slightly loose gap between two letters.
- A few small Inazuma Eleven 2 menu labels (in formation, team edit and the exit menu) may still be Japanese.
- On Inazuma Eleven 2's wireless and StreetPass screens, the match rules and some link messages are still Japanese pictures.
- On Inazuma Eleven 2's wireless "Organise team" screen, longer player names are cut to 5 letters ("Natha" for Nathan). The story menus show them in full.
- The name-entry keyboard has no accent key yet.
- If you continue a save from the unpatched Japanese Inazuma Eleven 1 or 3, the place name in the top left and the Task line start in Japanese. The place name switches to English when you move to another area, and the Task line when the story gives you a new objective, which can take a while. If you save before then, the Japanese stays in the save and clears the same way later. New games and saves made with the patch aren't affected, and Inazuma Eleven 2 isn't either.
- On Inazuma Eleven 3, a few long names are shortened to fit, like "Stonew'l".
- Routes 2 and 3: I haven't seen the HOME Menu banner or HOME Manual in English on these routes, and I don't expect them to change. Use Route 1 if you want them.
- Route 3: the English title in HOME's Data Management only appears for extra data created after you install the pack.
- On a real 3DS, Route 3's with_update pack crashes right after the Inazuma Eleven 1 opening video, because the console runs the base game's code. Use the base pack on a console; the with_update pack is for Azahar with the update installed.
- A tester's console crashed when choosing side tackle in the first Inazuma Eleven 1 match. That was Route 1 with build 2, while the console was skipping my update and running my patched base game on its own. Build 2.1 makes the console use the update, so I expect it's gone, but I haven't checked, so please tell me if it still happens.
- Routes 2 and 3: I couldn't judge the voices on Azahar, only the screen. On a real 3DS I've heard the English voices of Route 2 only.
- Route 1: I checked the English HOME banner, icon and Manual inside the patched game file, but I haven't seen them in HOME on a real 3DS. If yours looks wrong, tell me what you see.
