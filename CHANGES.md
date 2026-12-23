# What this patch changes

Back to the [front page](README.md).

This is the change list for version 5.1 of my English patch for Inazuma Eleven 1, 2, 3!! on 3DS. Part A is what you'll see compared with the Japanese game, apart from the few spots listed on the [testing page](TESTING.md). Part B is where I followed the official English releases (the DS games, the American 3DS Inazuma Eleven 1 and the European 3DS Inazuma Eleven 3), and where I didn't.

**What you need:** your own eShop copy of the game (base v2.5.0 plus the v1.4.0 update), and a 3DS with custom firmware or the Azahar emulator on PC. Cartridge dumps aren't supported.

## Version history

- 5.1: a bug in the original Inazuma Eleven 1 that could delete a reserve when you swapped players is fixed. Also in Inazuma Eleven 1, long names in the Special Moves partner list show whole, the question about losing an old move is shorter, and shop titles show whole. Player names on the shop's top screen are evenly spaced in all three games, and so are the stat words in Inazuma Eleven 1's. The main program file matches version 5's, but some game code in the data changed, so don't mix old and new files.
- 5: the first version for everyone, with a batch of fixes I finished before tester build 4 that never made it into that build; the detail is in Part A below. The program file changed, so new and old files must not be mixed.
- 4: the scout search screens in Inazuma Eleven 1 and 2 are fixed (Inazuma Eleven 1's school name plate broke up, Inazuma Eleven 2's school plates had wrong letters and its header now shows the school name, "Search again" no longer spills onto the Cancel button, and Inazuma Eleven 2's "Same search / Change search / Cancel" screen no longer overprints), the name tags over players on the pitch in Inazuma Eleven 1 and 3 are evenly spaced, long team names no longer run into the page number on Inazuma Eleven 1's Rival Teams list, team names on the pre-match plates, full names on Inazuma Eleven 1's binder cards, the "Team name" label, the key item message, and stray letters on an Ogre result card are fixed. The Player Binder's squeezed "Confirm" button reads OK, Inazuma Eleven 2's Inablog "Comment" label, the God Hand and Majin lines on its Commands screen, its item pickup messages and the training "cleared!" pop-up are fixed, the "Friends" label on its Organise team screen no longer touches the L button, "0 Wins" and "4 mins" on Inazuma Eleven 3's save slots have a gap before the word, the SD Card Link title and a museum picture in Extras are cleaned up, and some lettering was smoothed. The main program file matches 3.1's, but some game code in the data changed.
- 3.1: Inazuma Eleven 1's Equip screen no longer crashes a real 3DS on Route 3's base pack or on Route 1 without the update; the Swap Members messages in Inazuma Eleven 1 show in full; a few song pictures in Extras are cleaned up.
- 3: the scout screens, duel name plates, move-name banners, accents, Super Link screens, Organise team, name entry and many small pictures and menus.
- 2.1: a real 3DS uses my update now (builds 1 and 2 had it skipped).
- 1 and 2: the first tester builds.

## Part A: what the patch changes

### Text and dialogue

- All three games are in English: Inazuma Eleven 1, Inazuma Eleven 2 (Firestorm), and Inazuma Eleven 3 (Spark and Ogre). Menus, dialogue and help pages are translated.
- Inazuma Eleven 2 Blizzard and Inazuma Eleven 3 Bomber use the same text as Firestorm and Spark, so they're in English too. I've checked their openings, but nobody has played further in them yet.
- The text shown during matches is translated.
- Lines from the official English script that have an accent, like "Chi è?" and "Sì! Certo!", now show it. Before, the accent was missing.
- In Inazuma Eleven 2 conversations, the speaker's name shown with each line is in English.
- The place name in the top left and the Task line (your current objective) are English. If you continue a save from the unpatched Japanese Inazuma Eleven 1 or 3, they should now be English straight away. I've only seen that on a test save for Inazuma Eleven 1.
- Many spellings are corrected, and leftover Japanese in item names and descriptions, and in Inazuma Eleven 3 and Ogre tournament names, is now English.
- Inazuma Eleven 1's objective "Hit thelocker" reads "Hit the locker", and a line that used to show a code on screen now reads in full.
- The scout message in Inazuma Eleven 1 and 2 puts the player's name on its own line and says where to type it. Blog posts use the game's own "Connect Mode" wording.
- In Inazuma Eleven 3, team lists sort by English names.
- In Inazuma Eleven 2, a console could crash when a scouted player joined the team. I moved the message, and the recruit scene now plays through on my original 3DS.
- The English is British in all three games. Where the official English text says "soccer", I kept it, except in the subtitles of Inazuma Eleven 1's story movies (see Part B).

### Bugs in the original game

- In Inazuma Eleven 1, some story scenes (the start of chapter 4 is one) put a player from Stock into the group of four you walk around with. Swapping anyone on the team screen after that could delete a different reserve and list the walking player twice. That bug is in the original game. A swap keeps everyone now, but the update can't bring back a player you've already lost, and one you already have twice stays that way.

### Menus and pictures

- The title screens and menus are English: New Game, Continue, Multiplayer (Connect in Inazuma Eleven 3).
- Text drawn inside the game's graphics is English, including the help pages in Inazuma Eleven 2 and Ogre, and the "Examine" sign when you can inspect something.
- The Spark and Ogre Extras menus are English, and so are Spark's Continue box and the header bar on its save list.
- The chapter title cards are English in Inazuma Eleven 1, Inazuma Eleven 2 and Ogre.
- Inazuma Eleven 2's Multiplayer menus are English. Some pictures on its wireless and StreetPass screens are still Japanese (see the testing page).
- The Records screen in Inazuma Eleven 2 is laid out to fit English.
- In Inazuma Eleven 3's Extras, the Super Link screens for Lightning Bolt (Spark) and Ogre have an English "2→3 Super Link" logo, "2→3 Premium Scouting" and "2→3 Premium Items" headers in place of "Ogre Premium Link", and the Movies list shows one hand pointer instead of two.
- Names with a slash, like "Bolt/Bomb" on the Scout and Items boxes in Ogre's Premium Link, keep the slash. Before, the slash vanished.
- Spark's Secret Collection page no longer shows a stray "2" in its title, and Bomber's "Alien Invaders Set" is whole.
- In Inazuma Eleven 2, "Commands" sits inside its button, and "Connect Formation" has a normal gap between its words.
- In Spark and Ogre, the Super Link help pictures are English.
- Inazuma Eleven 2's recruit card spells Hokkaido right, and Ogre's name plate no longer draws a "Q" over the portrait.
- The points box showed "pts" cut in two with a six-figure total. It reads "999999 P" now.
- Small lettering is spaced better, and on Inazuma Eleven 1's wireless cards "R a i mon" reads "Raimon". I redrew %, Q, W and w, and removed a faint fringe around some menu letters. The letters on the Zombie and Nathan plate and in "Condor" no longer touch.
- Yes, No and OK buttons had a wide hole in the middle, like "N o". I closed it wherever I could find one.
- Several Inazuma Eleven 2 local wireless pictures and messages are fixed: a greyed button that said "Save" where the active one says "OK", a stray full stop after "Set", the host's match rules box ("Choose match rules.") wrapping onto the Confirm button, and the team name question sitting far to the right. Most of these screens need a second console, so I've seen some of them only in a local wireless test on Azahar.

### Title, logo, HOME banner and Manual

- The HOME Menu banner shows the official English logo, and the game icon has English names.
- The HOME Manual is in English.
- Only the patch for your own dump (Route 1) changes the banner and Manual. The install-over update (Route 2) and the Luma folder (Route 3) don't, so on those routes they stay Japanese.

### Voices and music

- English voices are the default: the voices, movie sound and music come from the official English releases.
- A Japanese-voice version keeps the original voices, the original credits song and the original credits length. The text, menus and pictures are the same in both.
- Inazuma Eleven 2's movie sound comes from the DS English version, cut to match the picture where the two differed.

### Movies

- The opening videos have English subtitles that match the song you hear: the opening on the game select screen in both voice versions, and in the Japanese-voice version the four game openings (Inazuma Eleven 1, Inazuma Eleven 2 Firestorm and Blizzard, and Inazuma Eleven 3 Bomber), which used to play the Japanese songs under lyrics written for the English dub.
- The Inazuma Eleven 1 opening has English lyric subtitles.
- The Inazuma Eleven 2 Firestorm and Blizzard openings have English lyrics and the English logo.
- The Inazuma Eleven 1 and 2 cutscene movies have English subtitles in place of the Japanese ones.
- The Spark and Ogre movies are English.

### Fitting English on screen

- Letter spacing is adjusted for English in the game's fonts, including on the Task line, so letters mostly sit evenly instead of touching or drifting apart.
- Long Task lines are no longer cut off partway through.
- Long player names in Inazuma Eleven 2's Special Moves screen now fit in the box between the arrows.
- Long English menu lines in Inazuma Eleven 2 are split or fitted so they stay inside their boxes.
- Lines that ran long once a name was filled in used to split mid-word or run past their box. They wrap between words now, including "is leaving the team", the reward box, the stat rise box, the sell prompt and Inazuma Eleven 2's "Learn" prompt.
- Team Strip lists no longer cut names off after ten letters, move manual names are whole, and long names show in full on the Items screens and player cards. Inazuma Eleven 1 and 2 full names use proper English letters, evenly spaced on scout lists and cards.
- On Inazuma Eleven 1's scout card, the nickname of a player with a long name no longer gets pushed onto the edge of the plate, and its Items screen centres names.
- Two overflows, in the substitution banner and Ogre's points shop, are fixed.
- Stray gaps inside some names on Inazuma Eleven 1's cards are closed.
- In Inazuma Eleven 1's scout screens, the club list had its "Search again" option wrapping into "Back", and long club names ("Athletics Club") wrapped onto the next row or over the "Required Friendship pts" label on the scout card. They sit on one line now.
- Player names on the VS plate before a duel were cut off after six letters in all three games. Names up to eight letters fit now.
- The move-name banner in Inazuma Eleven 1 matches (Illusion Ball, Wrath Shot, Death Zone and so on) was cut off at its right edge. It shows whole, and so do the Inazuma Eleven 2 banners that were cut by a letter or two.
- Inazuma Eleven 2's "Organise team" screen cut player names to five letters ("Natha" for Nathan). Names are longer now, though very long ones are still shortened. The same goes for Ogre's team lists.
- Inazuma Eleven 2's field name boxes space their letters evenly, so pairs of letters no longer run into each other.
- On Inazuma Eleven 1's save screen, "Team level" and "Friends", and the "Title" label in the pause menu, were spaced too widely. They're tighter now.
- In Inazuma Eleven 1, a school-year label read "Wild2yr" and now reads "Wild 2yr".
- Inazuma Eleven 1's binder showed junk after the school name for players from some schools with long English names. That's fixed, though I haven't seen the binder page on screen yet.
- In Inazuma Eleven 1, the "X joined you!" popup now breaks the line after the name, the way Inazuma Eleven 2's does. I haven't seen it on screen yet.
- In Inazuma Eleven 2's Commands screen, a player with an eight-letter short name had the end of the name show up again above the next card. That's gone, though I haven't seen it in this build yet.
- The Objective line shown before an Inazuma Eleven 2 match is centred and no longer loses its first letter.
- Place names in Inazuma Eleven 1 and Ogre sit centred in their bars.
- The name-entry screens in all three games have an English keyboard with Confirm and Back buttons and a Name label. Both letter pages have an extra row of accented letters (á é í ó ú ñ ü ç à è ö ä, and the capitals with ¡ and ¿).
- In Inazuma Eleven 1's Special Moves screen, long partner names were cut after five letters and ran into the next row ("Natha" and "n"). They show whole, and so does the player box above the list.
- In Inazuma Eleven 1, the question when a new move replaces an old one was a letter too long for its first line, which pushed its last line over the Yes and No buttons. I've shortened it to two lines, "The old move" and "will be lost. OK?".
- In Inazuma Eleven 1's shops, the title was cut: the school shop read "y Raimon" with "Bu" in the box beside it. It's "School Shop" now, with Buy or Sell beside it, and the longest shop name fits as well.
- On the shop's top screen in all three games, the player names had letters touching or splitting inside a name ("Na than", "Ke vin"). My own font change caused that. They're evenly spaced now.
- When you pick a piece of equipment in Inazuma Eleven 1's shop, the letters of the stat word on the top screen (such as "Guard") touched. They're spaced the same way now, and the word is centred.

## Part B: where it follows or differs from the official English releases

- For voices, movie sound and opening lyrics I used the DS English recordings first, and only used the American 3DS release of Inazuma Eleven 1 where a DS recording was missing or sounded worse.
- Inazuma Eleven 1's screens follow the American 3DS release's layout, with British spelling instead of American.
- Inazuma Eleven 3 keeps the official European short names for players, even where the longer spelling from the earlier DS games would fit some screens.
- Inazuma Eleven 2 has no official 3DS English release, so some of its pictures reuse art from the European Ogre release where the layout is the same.
- The Raimon banner and the Japanese writing on the shirts in the Inazuma Eleven 2 openings stay as they are in the English DS release.
- In Inazuma Eleven 1's story movies I changed "soccer" in the subtitles to "football".
- The name keyboard follows the American release's layout, except that the accented letters are an extra row on the letter pages, not the American release's separate accent page.
- The Japanese-voice version is my addition. None of the official English releases had a choice of voices.

To play it on a real 3DS you need custom firmware with Luma3DS. On PC, it runs in Azahar.

What isn't finished or tested yet, and the known problems, are on the [testing page](TESTING.md).
