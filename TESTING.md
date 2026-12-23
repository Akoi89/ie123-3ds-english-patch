# Testing status and known problems

Back to the [front page](README.md).

## Testing status

New in 5.1: on the Azahar emulator I've seen the new overwrite question, Inazuma Eleven 1's shop names and all three games starting in the final files (the English-voice Luma packs; on the base pack I only started Inazuma Eleven 1). I saw the team screen fix, the partner list, the school shop title, the other two games' shop names and four of the seven stat words working in test builds just before it, and the school shop's Buy title on my original 3DS in one of those too. I've also started the final 5.1 files of every route on Azahar with both voice sets, and opened all three games in each, apart from Route 3's English base pack as above. On my original 3DS I ran 5.1's English-voice Route 2 update and tried the team screen fix with a save set up to hit the bug: after a swap, and again after saving, closing the game and reopening it, all 32 players were there and nobody was listed twice. I haven't run 5.1's other patch files on a console yet. The patch checks below were rerun for 5.1. The rest of this section was measured on version 5.

Finished: every patch rebuilds its target byte for byte from my own dump, from a second independent decrypt, and from copies with the file header scrambled, and a patch run on a source it wasn't made for stops with the checksum error, as it should. On Azahar, version 5's game select shows `v5.13m`, and the changes since tester build 4 were looked at on screen wherever a save reached them: the Team Strip lists in Inazuma Eleven 1 and 2, long names on both games' Items screens, the scout mail and blog lists, the Yes, No and OK buttons in the shops and in "Learn this move?", the Trade complete help pictures, the Accessories box, Inazuma Eleven 2's recruit popup, Ogre's shop prompt, the Super Link help pictures in Spark and Ogre (through a test-only copy, because none of my saves had that page unlocked) and Inazuma Eleven 1's two wireless team cards (two emulators joined). Earlier rounds covered Inazuma Eleven 1's player card and Swap Members, Equip and Special Moves screens, the bonus screen after a match in Inazuma Eleven 1 and 2, Inazuma Eleven 2's blog, Inazuma Eleven 1's trade and match refusal boxes, three Inazuma Eleven 2 dialogue boxes that used to run together, Inazuma Eleven 3's "Is that OK?" line, Inazuma Eleven 1's "maid cafe" line and Ogre's Film Link screen.

What I haven't seen on screen yet: the final centred position of the team name on Inazuma Eleven 1's wireless cards (I saw the version just before, which sat a little left of centre), the "is leaving the team" line, Ogre's stat-up and quiz lines, a six-figure points total, Inazuma Eleven 3's scout card names (checked through a test entry only), the substitution fix (checked by running the banner code against real player names, not by playing a substitution), the after-match fix in Inazuma Eleven 3 and in the Japanese-voice files (checked by running the code), and a few shout bubbles in matches ("Come on!", "Oh no...", "Move up!"). The small text spacing change reaches every screen that uses small lettering, so a real 3DS is where I most want a second pair of eyes on it.

On my original 3DS (eShop base v2.5.0) I ran the final version 5 files on all three routes: Route 1 (patch your own dump) and Route 2 (install-over update) with English voices, and Route 3 (Luma base pack, update deleted) with Japanese voices. On Route 1 I went through the HOME Manual, the videos and the menus of every game, and the English HOME Menu voice and text came up as they should. On Route 2 I watched the game select opening with its new subtitles, and on Route 3 the game select opening and all four game openings with theirs. Earlier on that console, a late build of the English-voice Route 2 update played through the recruit scene in Inazuma Eleven 2 that crashes a console without the fix (the popup read "Add the new team member." and the game carried on). I haven't run these on a console myself with version 5 yet: Route 1 and Route 2 with Japanese voices, Route 3 with English voices, long play and saves, StreetPass and local wireless (I don't have a second console), and the other items below.

People on Discord have been testing the earlier tester builds on their own New 3DS and New 2DS consoles and on Azahar, and a lot of the fixes in version 5 came from bugs they found and reported, including a crash that only happened on a real console.

NightTunes02 has played Inazuma Eleven 1 to the end of chapter 10, the last one, on their own 2DS with version 5, and is now on the postgame. One of their players went missing along the way and the game crashed before the last match, so they finished it with a save I repaired. Their reports led me to the team screen bug that 5.1 fixes.

Apart from the runs above, version 5 is tested on Azahar only, and I played only as far as my saves reach. If you try it on a console, please tell me your 3DS model, its firmware version and whether you installed the update. The encrypted hashes on the [hashes page](HASHES.md) come from one console, so if you're one of the first to try it, please also tell me your encrypted base CIA's SHA-256, whether it matches or not.

On Azahar I started version 5's final files on every route with both English and Japanese voices, apart from Route 3's base packs, and the runs on my real 3DS above cover all three routes. On a real 3DS, Route 3 needs the base pack (see the [install guide](INSTALL.md#route-3-luma-pack)). Whichever route you use, please tell me which one, your console and how it went. A report from a real 3DS is the most useful thing you can send.

If you tried build 1 or 2 on a console, the console skipped my update. On Route 2 you saw the plain Japanese game, and on Route 1 my patched base game ran on its own. Azahar doesn't check this, which is why my tests missed it. Build 2.1 fixed it and later builds keep the fix. On Route 2 the game select shows exactly `v5.1`, with nothing after it, once the new update is in use. `v5.13m` is the older version 5. If it still shows Ver.1.1, the update isn't in use.

If you hit a crash, garbled text or a line that doesn't fit its box, I'd like to hear about it. A screenshot and where in the game it happened is plenty.

## Please check these if you get there

I don't have saves that far in or a second console, so I haven't seen these. If you get there, please tell me how they look:

- New in 5.1: in Inazuma Eleven 1, after the start of chapter 4, swap a player on the team screen and look through Friends. Nobody should be missing, and nobody should be listed twice. I've seen that work on Azahar, and on my original 3DS with the English-voice Route 2 update, both with a test save and not in normal play. If you lost a player on an older version, they won't come back.
- New in 5.1: the player names on the shop's top screen in Inazuma Eleven 3 with a large team, when the list fills two columns. I've only seen one column.
- New in 5: quit a game back to the collection menu, in each of the three games. The loading logo should be English. I've seen it on Azahar and on my original 3DS.
- New in 5: in Inazuma Eleven 2, win a scouting battle and let the new player join. The "Add a player" popup should read "Add the new team member.", its OK button should sit tight, and the game should carry on. I've seen this once on a real 3DS; I'd like to know about other saves and the Japanese-voice and Luma files.
- New in 5: Yes, No and OK buttons in boxes: the shops, "Learn this move?" in Inazuma Eleven 2, the Help pictures called Trade complete, "Loading complete" and "Save complete". The letters should sit together, with no wide gap like "N o" or "O K".
- New in 5: the Items screen in Inazuma Eleven 1 and 2, in the four-player view with long names such as Samantha Moonlight or Charlie Boardfield. Every letter should show in both columns, and each name should sit in the middle of its bar.
- New in 5: Inazuma Eleven 1's scout message after a StreetPass and the blog's new player and item posts in all three games. The name should be on its own line, and the post titles should say "Connect Mode".
- New in 5: Inazuma Eleven 1's local wireless, the You and Partner team cards. The team name should read "Raimon" as one word, centred like You and Partner. This needs a second console.
- New in 5: Spark and Ogre, Help, the Super Link page (it needs the page unlocked). The English logos and "SUPER LINK" should be whole. In Ogre's points shop, the "Equip to other players?" prompt should show three whole rows and the game should carry on.
- New in 5: in Inazuma Eleven 3, make a substitution in any match with English-named players. The banner should show and the game should carry on. On a real 3DS it could crash before; I found that by reading the code and haven't seen it happen.
- New in 5: Inazuma Eleven 3's scout card, if you reach it through the recruit machine in the caravan: the school and club names whole on one row, and no Japanese line above the player's name. I haven't reached it in normal play.
- New in 5: the bonus screen after a match in Inazuma Eleven 3, and in any game with the Japanese voices, when a long special move is learnt. The name should sit inside its bar and nothing white should sit over the next card. I've seen Inazuma Eleven 1 and 2 on Azahar, not these.
- New in 5: Inazuma Eleven 2's blog after a player is scouted or recruited. The post opens with the player's name and the spacing is even. I've only seen it on test saves.
- New in 5: in Inazuma Eleven 1, open a player's card from Swap Members. The small line should be the short name and the big line the full name, with nothing clipped.
- New in 5: in Inazuma Eleven 1, local wireless with a second console, trading with fewer than twelve players and a match with fewer than eleven. The refusal boxes should say so.
- New in 5: Inazuma Eleven 2 dialogue that used to repeat or stop partway. I've looked at a few on screen, not all of them.
- New in 5: in Inazuma Eleven 1 and 2, open the Team Strip (kit) list. Every kit name should show whole on one row, with nothing cut off or overlapping the next one. I haven't seen the final list on a real 3DS.
- New in 5: when a player with a long name leaves your team in the story (Inazuma Eleven 1, 2 and Ogre have this line). The "<name> is leaving the team." line should read in full, the name on one row and the rest on the next.
- New in 5: small text spacing in all three games. Look at the small lettering in Special Move, item and player profile descriptions, on the name plates and on the title screen. Letters shouldn't touch and no gap should look wide. I'd like a real 3DS look at this one.
- New in 5: Inazuma Eleven 1's player card, from Swap Members or a binder. The name on the first row should be spaced evenly with no letters touching.
- New in 5: Inazuma Eleven 1 and 2 player names in full on scout cards, lists and the Swap Members screen, like Samantha Moonlight or Charlie Boardfield. The first and family name should have a clear gap and nothing runs off the row. On Inazuma Eleven 1's scout card the nickname should sit centred under the full name.
- New in 5: move manual names. In Inazuma Eleven 1, 2 and 3, a long manual name in the item list or on the confirm box shouldn't be cut off, and the "Learn this move?" screen in Inazuma Eleven 2 should read in full.
- New in 5: in Inazuma Eleven 1, recruit a player with a long full name; the "<name> is going with you." line should wrap between words.
- New in 5: the pause menu points box with a very large total (six figures). It should read like "999999 P" and nothing should be cut in two.
- New in 5: Ogre's stat-up line ("<name>'s <stat> rose by <n>.") after a stat rises, and the quiz screen's instruction ("See the top screen and answer all <n> questions!"). Both should sit in their box with no word cut.
- New in 5: Inazuma Eleven 2 and 3 item names: "Prestige Points" and the shield charms in Inazuma Eleven 2, "Helio's kit" in Inazuma Eleven 3. Also use a manual such as Eternal Blizzard's in Inazuma Eleven 2 and check that it teaches the move.
- New in 5: Inazuma Eleven 3's player lists, sorted by name with each sort option. The names should follow English order, and the card shouldn't have a kana line.
- New in 5: one long line of dialogue in each game that has a player or place name in it. It should wrap between words and stay inside its box.
- New in 5: Inazuma Eleven 2 item descriptions and Inazuma Eleven 3's gloves, and the SD card "data corrupted" box if you can trigger it. They should be in English.
- New in 5: Ogre's Extras, Film Link screen. The reward prompt, the question prompt and the Character A/B and Manual buttons should be in English.
- New in 5: the upgrade mark beside long move names on Ogre's move plates should sit clear of the last letter. I haven't seen it on screen yet.
- New in 5: in Inazuma Eleven 1's scout search, typing Dot, Ei, Nino or Ringo should find them once your story has reached that point. I haven't seen it on screen yet.
- New in 4: the name tags over players on the pitch in Inazuma Eleven 1 and in Inazuma Eleven 3 (Spark and Ogre). From kick-off, check that names like Simmons, Waldon, Swing, Bloom and Timmy read evenly and that the game carries on.
- New in 4: in Inazuma Eleven 2, recruit a player. The reward box should read the item name and then "obtained!" (a manual reads "manual obtained!"), and talking to a recruited player should give "I heard that <name> is somewhere in <place>." with the name in place.
- New in 4: in Inazuma Eleven 2's Naniwa underground training facility, clear a course. The "<Course> cleared!" pop-up should be centred and not squashed.
- New in 4: the scout search screens in Inazuma Eleven 1 and 2 on a real 3DS, and whether saving and loading work there.
- Inazuma Eleven 3 (Spark and Ogre) scout lists: I only fixed "Search again" in Inazuma Eleven 1 and 2, so please tell me if the buttons at the bottom of these don't read on one line.
- New in 4: Inazuma Eleven 2's Organise team screen. The orange "Friends" label shouldn't touch the L button.
- New in 4: Inazuma Eleven 3 (Spark and Ogre), load and save screen. A slot card should show "0 Wins" and "4 mins" with a visible gap before the word, and a full card ("128 Wins", "999 hrs 59 mins") should still fit its panel.
- Inazuma Eleven 1's Equip screen from Friends on Route 1 without the update installed. It crashed in build 3 and is fixed from 3.1; I've seen it fixed on Azahar and on my original 3DS.
- Name entry in all three games, with its extra row of accented letters. Try a name with an accent, and watch for a letter that won't go in once the name is full.
- A long player name on the VS plate before a duel, and in Inazuma Eleven 2 the Commands screen with a recruited player who has an eight-letter short name.
- Inazuma Eleven 2's Organise team screen with long names, from both the story menus and the Multiplayer one.
- Later Inazuma Eleven 1: a match with a goal shout, half time, the second half or extra time, the Items rows and Play Records.
- Later Inazuma Eleven 2: the training result labels and the Friends page.
- Inazuma Eleven 3 (Ogre and Spark) past the first chapter: the team screens, the pre-match team intros, Continue after a lost match, a team of 11 or more players, the Spark Premium Link screen and the Spark Extras.
- A save from the unpatched Japanese Inazuma Eleven 2: whether the first screen after Continue shows the English place name and Task line. For Inazuma Eleven 1 and 3, see Good to know.
- Inazuma Eleven 3 Bomber and Inazuma Eleven 2 Blizzard: they share their files with Spark and Firestorm and their openings are in English, but nobody has played further on them yet.
- The Ogre Info, Records and Album pages.
- The names on the match screen in the bigger font, especially letter pairs like "co", "as" and "ea". They should sit close without touching.
- Anything over local wireless with a second console: hosting, joining, trading, team plates on linked screens and the result screens, in all three games.
- StreetPass.
- A real 3DS with the voices I haven't run there: Route 1 or Route 2 with Japanese voices, or Route 3 with English voices. Whether all three games start and play.
- On any route, on a real 3DS: the team names and Objective line before an Inazuma Eleven 2 match.

## Known problems

- A few words in the small font still have a slightly loose gap between two letters. That includes some Special Move, item and player profile descriptions, and a few letters on Inazuma Eleven 1's player card ("Ji m", "K evin").
- A few Yes, No and OK buttons may still have a wide gap in the middle. I fixed every one I could find, but some sit on screens that need a second console or a late save, and a few help pictures I left alone.
- In Inazuma Eleven 2's blog, a player's name or nickname can have a wide gap before a "k", as in Shopkeeper or Bookworm.
- Some long special-move names on the bonus screen after a match are squeezed to fit their bar. I've seen that in Inazuma Eleven 1 and 2.
- Two Inazuma Eleven 2 help pictures (the team match screens) show Japanese team names inside their screenshot. The rest of the help pictures are English.
- The captions in Inazuma Eleven 3's promo videos (the ones in the bonus menu) are part of the video and are still Japanese.
- Some Inazuma Eleven 2 pictures and messages on the local wireless and StreetPass screens may still be Japanese. I've seen the ones a single console reaches (team name and emblem, Organise team, and the StreetPass sign-up question) and they're in English. The rest need a second console, so I haven't seen them.
- On Inazuma Eleven 2's "Organise team" screen, very long player names are still shortened, though far fewer than before.
- The first text box of Ogre's opening has "-- A" left at the end of its first line.
- A tester's console crashed when choosing side tackle in the first Inazuma Eleven 1 match. That was Route 1 with build 2, while the console was skipping my update and running my patched base game on its own. From 2.1 on, the console uses the update, so I expect it's gone, but I haven't checked, so please tell me if it still happens.

## Good to know

These aren't bugs. Some follow the official English releases, some are how a route or the name entry works, and some are notes on what I've checked.

- In dialogue, the letters "a" and "t" sit a little further apart than most pairs, as in "tha t". The official English release spaces them the same way.
- Three Inazuma Eleven 1 team names have a lowercase "shadow" ("Dark shadow", "Shearer shadow", "Wintersea shadow"). That is how the official DS release spells them too.
- Accented letters in a name take the room of two ordinary ones, and once a name is full, pressing another key does nothing.
- On a game without this patch, a name with an accented letter shows unrelated Japanese characters. That includes older builds and the Japanese original, and could include another player's console over wireless or StreetPass.
- Team names can't have accented letters, and one other name entry screen in the second and third games doesn't offer them either.
- Searching for a player by name won't find anyone if you type an accented letter.
- If you continue a save from the unpatched Japanese Inazuma Eleven 1 or 3, the place name in the top left and the Task line should be English straight away. I've only seen that on one Inazuma Eleven 1 test save, so if yours still starts in Japanese, please tell me. New games and saves made with the patch aren't affected, and Inazuma Eleven 2 isn't either.
- On Inazuma Eleven 3, a few long names use the short forms from the official European release to fit, like "Stonew'l".
- Routes 2 and 3: the HOME Menu banner and HOME Manual stay Japanese on these routes. I've seen that on Route 3 on an original 3DS, and I expect the same on Route 2. Use Route 1 if you want them.
- Route 3: the English title in HOME's Data Management only appears for extra data created after you install the pack.
- On a real 3DS, use Route 3's base pack. The with_update pack is for Azahar with the update installed. On a console it can crash right after the Inazuma Eleven 1 opening video, because the console runs the base game's code.
- Routes 2 and 3: I couldn't judge the voices on Azahar, only the screen. On my original 3DS I've heard the English voices on Route 2 (and on Route 3 with earlier builds), and the Japanese opening songs on Route 3. I haven't heard the Japanese voices in play on either route.
- Route 1: the English HOME Menu voice, text and Manual came up right on my original 3DS. If yours, or the banner or icon, looks wrong, tell me what you see.
