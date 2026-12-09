# Testing status and known problems

Back to the [front page](README.md).

## Testing status

Finished: every patch rebuilds its target byte for byte from my own dump, from a second independent decrypt, and from copies with the file header scrambled, and I repeated that for build 3, for 3.1 and again for 4. On Azahar, build 3 showed `Test  3` on the game select, and New Game reached its first text boxes in English in Inazuma Eleven 1 (base game and with the update, English and Japanese voices), Inazuma Eleven 2 Firestorm and Blizzard, and Inazuma Eleven 3 Bomber, Spark and Ogre. I also looked at Inazuma Eleven 1's scout card, found list and Search again menu, a few small-font screens in Inazuma Eleven 2, Ogre's menus, and Continue from an old Inazuma Eleven 1 test save, and they read correctly. For 3.1 I checked on Azahar, with both the base game and the update, that the game select shows `Test  3.1`, that Inazuma Eleven 1's Equip screen opens from Friends with the kit showing, and that both Swap Members messages show in full on two lines. The new song pictures show in Extras too (base game). For 4 I checked on Azahar that the game select shows `Test  4` and that all four games start a New Game in English, with both voice sets, using an earlier set of build 4 files. On that set I also looked at Inazuma Eleven 1's Rival Teams page number, the Player Binder's OK buttons, the SD Card Link title, a museum picture, the Inablog Comment labels, an Inazuma Eleven 3 duel plate and the pitch name tags (with the update installed), and they read correctly. On the final files, with English voices, Route 1's patched base and update boot Inazuma Eleven 1, 2 and Ogre on Azahar, New Game in Inazuma Eleven 1 and 2 reaches the opening scenes, the scout result lists in both games and the three-button screen after them read correctly, and in Inazuma Eleven 2 I saved, restarted, continued and played a few minutes, including a battle. Route 2's install-over file installed (from Azahar's command line, not the Install CIA menu), showed `Test  4`, and the Inazuma Eleven 2 scout list and the Inazuma Eleven 1 team picker read correctly. Every file inside the four Route 3 zips matches what I built. The HOME Menu banner, icon and Manual are English inside the patched file (I checked the file, not HOME itself). On a real 3DS (my own original 3DS, eShop base v2.5.0) I tested build 2.1: Route 2 with the English-voices file reached the game select in English with `Test  2` in the bottom right corner, then the Inazuma Eleven 1 title screen and save-slot screen in English, and Inazuma Eleven 1 as far as the clubroom with English text and English voices. On the same console, Route 3's base pack with English voices played into the start of all three games in English with no crash, and Inazuma Eleven 1 the same again with Nintendo's v1.4.0 update installed. Later I played Route 3's base pack of build 3 with English voices on the same console, and opening Equip from Friends in Inazuma Eleven 1 crashed there, which 3.1 fixes.

On my original 3DS with the install-over file (Route 2), English voices, all three games start and show the `Test  4` stamp. The scout screens and saving or loading haven't been tried there yet.

Not checked yet: the final Japanese-voice files and games without the v1.4.0 update haven't been run, and Routes 1 and 3 of build 4 haven't been on a real 3DS. Build 3.1 has only been on one, briefly, with Route 3's base pack and English voices (the Equip screen and the version stamp), and build 3 only on that one, with Route 3. The Route 3 zips haven't been run as zips. A few of the new fixes are on screens I couldn't reach in my own test, so I haven't seen them: the "X joined you!" popup in Inazuma Eleven 1, Inazuma Eleven 1's binder page for a school with a long name, the "Wild 2yr" label, Inazuma Eleven 2's Connection Map card, Inazuma Eleven 2's Commands screen with an eight-letter short name, the player profile and formation blurbs with their last letters, the captain pick screen, the first name-entry screens in Inazuma Eleven 2 and 3 (their files changed in this build), an accented line in an Ogre match, the accented capital È, and from build 4 the item pickup messages and the training "cleared!" pop-up in Inazuma Eleven 2, the result cards in Ogre, the team name and emblem confirm cards, Inazuma Eleven 1's key item message and the OK button on Inazuma Eleven 3's binder outside Ogre. Apart from the runs above, it's tested on Azahar only. If you try it on a console, please tell me your 3DS model, its firmware version and whether you installed the update. The encrypted hashes on the [hashes page](HASHES.md) come from one console, so if you're one of the first to try it, please also tell me your encrypted base CIA's SHA-256, whether it matches or not.

Routes 2 and 3 were tried on Azahar, with both English and Japanese voices. On a real 3DS, Route 3 needs the base pack (see the [install guide](INSTALL.md#route-3-luma-pack)). Whichever route you use, please tell me which one, your console and how it went. A report from a real 3DS is the most useful thing you can send.

If you tried build 1 or 2 on a console, the console skipped my update. On Route 2 you saw the plain Japanese game, and on Route 1 my patched base game ran on its own, a version I'd only checked as far as the first text box of each game. Azahar doesn't check this, which is why my tests missed it. Build 2.1 fixed it and later builds keep the fix. On Route 2 the game select shows `Test  4` once the update is in use; if it still shows Ver.1.1, the update isn't in use.

If you hit a crash, garbled text or a line that doesn't fit its box, I'd like to hear about it. A screenshot and where in the game it happened is plenty.

## Please check these if you get there

I don't have saves that far in or a second console, and on a real 3DS I've only got as far as the Inazuma Eleven 1 clubroom, so I haven't seen these. If you get there, please tell me how they look:

- New in 4: the name tags over players on the pitch in Inazuma Eleven 1 and in Inazuma Eleven 3 (Spark and Ogre). From kick-off, check that names like Simmons, Waldon, Swing, Bloom and Timmy read evenly and that the game carries on. I've seen it on Azahar, not on a real 3DS.
- New in 4: in Inazuma Eleven 2, recruit a player. The reward box should read the item name and then "obtained!" (a manual reads "manual obtained!"), and talking to a recruited player should give "I heard that <name> is somewhere in <place>." with the name in place. I haven't seen this on screen.
- New in 4: in Inazuma Eleven 2's Naniwa underground training facility, clear a course. The "<Course> cleared!" pop-up should be centred and not squashed. I haven't seen this on screen.
- New in 4: the scout search screens in Inazuma Eleven 1 and 2 on a real 3DS, and whether saving and loading work there.
- Inazuma Eleven 3 (Spark and Ogre) scout lists: I only fixed "Search again" in Inazuma Eleven 1 and 2, so please tell me if the buttons at the bottom of these don't read on one line.
- New in 4: Inazuma Eleven 2's Organise team screen. The orange "Friends" label shouldn't touch the L button. I haven't seen this on screen yet.
- New in 4: Inazuma Eleven 3 (Spark and Ogre), load and save screen. A slot card should show "0 Wins" and "4 mins" with a visible gap before the word, and a full card ("128 Wins", "999 hrs 59 mins") should still fit its panel. I haven't seen this on screen yet.
- New in 3.1: Inazuma Eleven 1's Equip screen from Friends on a real 3DS with Route 3's base pack, or Route 1 without the update installed. It crashed in build 3. In 3.1 it opens, on Azahar and on my original 3DS.
- New in build 3: Inazuma Eleven 1's binder (the Rival Teams page for Royal Academy, Brainwashing, Shuriken, Kirkwood, Inazuma Kids, Umbrella and Veterans), the scout result and headhunt result screens, a recruit's "X joined you!" popup, and the "Wild 2yr" label.
- New in build 3: name entry in all three games, with its extra row of accented letters. Try a name with an accent, and watch for a letter that won't go in once the name is full.
- New in build 3: a long player name on the VS plate before a duel, and in Inazuma Eleven 2 the Commands screen with a recruited player who has an eight-letter short name.
- New in build 3: Inazuma Eleven 2's Organise team screen with long names, from both the story menus and the Multiplayer one.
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
- A real 3DS on Route 1 or Route 3: whether all three games boot, and on Route 1 whether the HOME Menu banner and HOME Manual look right.
- On any route, on a real 3DS: the team names and Objective line before an Inazuma Eleven 2 match.

## Known problems

- In Inazuma Eleven 1's binder list, a few long rival team names (Inazuma Kids FC, Brainwashing, Street Sally's, Royal Academy and Raimon Veterans) run under the page counter at the top right.
- Some letters in Inazuma Eleven 2's blog have an uneven gap after them, for example the letter a.
- Some long special-move names can be cut off on the bonus screen after a match.
- When you quit a game back to the collection menu, the loading logo is still Japanese. I've seen it on a real 3DS in Inazuma Eleven 1, 2 and 3. The logo shown when a game starts is English.
- Some Special Move, item and player profile descriptions still have a word with a slightly wider gap between two of its letters. A few words in the small font are the same.
- Some Inazuma Eleven 2 pictures and messages on the local wireless and StreetPass screens may still be Japanese. In build 3 I've seen the ones a single console reaches (team name and emblem, Organise team, and the StreetPass sign-up question) and they're in English. The rest need a second console, so I haven't seen them.
- On Inazuma Eleven 2's "Organise team" screen, very long player names are still shortened, though far fewer than before.
- Accented letters in a name take the room of two ordinary ones, and once a name is full, pressing another key does nothing.
- On a game without this build, a name with an accented letter shows unrelated Japanese characters. That includes older builds and the Japanese original, and could include another player's console over wireless or StreetPass.
- Team names can't have accented letters, and one other name entry screen in the second and third games doesn't offer them either.
- Searching for a player by name won't find anyone if you type an accented letter.
- The first text box of Ogre's opening has "-- A" left at the end of its first line.
- If you continue a save from the unpatched Japanese Inazuma Eleven 1 or 3, the place name in the top left and the Task line should now be English straight away. I've only seen that on one Inazuma Eleven 1 test save, so if yours still starts in Japanese, please tell me. New games and saves made with the patch aren't affected, and Inazuma Eleven 2 isn't either.
- On Inazuma Eleven 3, a few long names use the short forms from the official European release to fit, like "Stonew'l".
- Routes 2 and 3: the HOME Menu banner and HOME Manual stay Japanese on these routes. I've seen that on Route 3 on an original 3DS, and I expect the same on Route 2. Use Route 1 if you want them.
- Route 3: the English title in HOME's Data Management only appears for extra data created after you install the pack.
- On a real 3DS, Route 3's with_update pack crashes right after the Inazuma Eleven 1 opening video, because the console runs the base game's code. Use the base pack on a console; the with_update pack is for Azahar with the update installed.
- A tester's console crashed when choosing side tackle in the first Inazuma Eleven 1 match. That was Route 1 with build 2, while the console was skipping my update and running my patched base game on its own. From 2.1 on, the console uses the update, so I expect it's gone, but I haven't checked, so please tell me if it still happens.
- Routes 2 and 3: I couldn't judge the voices on Azahar, only the screen. I've heard the English voices on Routes 2 and 3 on an original 3DS, but not the Japanese voices on either.
- Route 1: I checked the English HOME banner, icon and Manual inside the patched game file, but I haven't seen them in HOME on a real 3DS. If yours looks wrong, tell me what you see.
