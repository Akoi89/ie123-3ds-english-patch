# What this patch changes

Back to the [front page](README.md).

This is the change list for version 6.0 of my English patch for Inazuma Eleven 1, 2, 3!! on 3DS. Part A is what you'll see compared with the Japanese game, apart from the few spots listed on the [testing page](TESTING.md). Part B is where I followed the official English releases (the DS games, the American 3DS Inazuma Eleven 1 and the European 3DS Inazuma Eleven 3), and where I didn't.

**What you need:** your own eShop copy of the game (base v2.5.0, plus the v1.4.0 update, which is optional only for Route 3's base pack), and a 3DS with custom firmware or the Azahar emulator on PC. Cartridge dumps aren't supported.

## Version history

- 6.0:
  - On every route, the main program file changed and so did some game code in the data, so don't mix old and new files.
  - If you use Route 1 or 2, delete the folder `luma/titles/00040000000BB800` from your SD card first if it's there. It holds old Route 3 files or other mods for this game, and those can still clash with the patch and crash it. On a real 3DS, Luma3DS also wrote over some of my code whenever that folder was there. I moved the code to stop that, and 6.0 runs on my original 3DS with an empty folder there.
  - The offside, foul and result pictures in Inazuma Eleven 1 and 3 no longer have Japanese showing underneath. A few small pictures that were still Japanese or cut off are fixed too, among them "Victory!" in Ogre, and "Team Level" and the friendship and passion coins in Inazuma Eleven 2.
  - Some pages and pictures that still had Japanese on them are fully English now: Inazuma Eleven 3's Super Link pages, Ogre's Online Link page (under Extras), a help heading in Inazuma Eleven 1, some Inazuma Eleven 2 help pictures, and the card for the opening in Inazuma Eleven 2's movie viewer.
  - Inazuma Eleven 3's four "Download" help pages are numbered out of 4 now. The first three used to say 1/3, 2/3 and 3/3.
  - The song cards in Inazuma Eleven 1's museum are tidied up, with a faint smudge left on a couple.
  - Some lines named a menu, button, direction or number that doesn't match this version. They're corrected: scouting lines in Inazuma Eleven 2 and 3 say Phone or Mobile instead of "Info and then Status", Inazuma Eleven 3 says SELECT where it wrongly said START, and in Inazuma Eleven 1 Silvia no longer sends you to the governor to set up the mystery team match.
  - In Inazuma Eleven 2, hundreds of scouting directions said Fuji Forest when the player was somewhere else. They name the right place now. Some of the players you play to recruit now react to who won, and leftover placeholder lines are proper lines now.
  - Other lines that didn't match the Japanese, or had a slip in them, are corrected in all three games.
  - Menu pop-ups that lost the end of their text or broke mid-word fit now. In Inazuma Eleven 1, the "Flash Training Facility" title fits its screen and the scouting menu asks if you want to scout someone. In Inazuma Eleven 2, the return button when you pick a shot, "FIRED UP" on the scoreboard, the results plates and the Extra Route rematch screen are no longer cut off. In Inazuma Eleven 2 and 3, the small Japanese mark after the number of manuals or items you own is gone. The goal lists have more room in all three games, team titles are spelled out, some long speeches that broke at an awkward spot now split at a natural pause, and a few letter spacing gaps are evened out.
  - The save-error messages are in English. Item and player descriptions, dozens of player profiles and some lists are corrected, several pictures in Inazuma Eleven 1 have British wording, and Inazuma Eleven 3's Premium Scouting list has English team names.
  - A few small leftovers are tidied up: a line in Inazuma Eleven 3 (Spark and Ogre) that now says "football" instead of "soccer", Ogre's save warning, which started underneath its icon, and the word "talk" on one Inazuma Eleven 2 help page, which looked like "tak".
  - Movie subtitles are retimed, mostly Inazuma Eleven 3's with the Japanese voices. Also with the Japanese voices, a chapter 4 cutscene in Inazuma Eleven 1 has subtitles now, and that game's opening no longer stops before its song does. In both voice versions, Inazuma Eleven 1's chapter 1 title card matches what's said.
  - In Inazuma Eleven 3, line-up names no longer sit on top of the element icons, names on player cards sit inside their plates, long team names in the tournament bracket aren't drawn twice, the Training Facility descriptions aren't cut off, and the Move Binder's list title says "Save" where it said "Catch". Inazuma Eleven 1's line-up names are centred better.
  - 6.0 also closes off a way Inazuma Eleven 2's team code could remove a second player when you dismiss one. I haven't seen it happen in play.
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
- Inazuma Eleven 2 Blizzard and Inazuma Eleven 3 Bomber use the same text as Firestorm and Spark, so they're in English too. I've checked their openings. NightTunes02 is playing Blizzard now, but I haven't heard from anyone past Bomber's opening.
- The text shown during matches is translated.
- Lines from the official English script that have an accent, like "Chi è?" and "Sì! Certo!", now show it. Before, the accent was missing.
- In Inazuma Eleven 2 conversations, the speaker's name shown with each line is in English.
- The place name in the top left and the Task line (your current objective) are English. If you continue a save from the unpatched Japanese Inazuma Eleven 1 or 3, they should now be English straight away. I've only seen that on a test save for Inazuma Eleven 1.
- Many spellings are corrected, and leftover Japanese in item names and descriptions, and in Inazuma Eleven 3 and Ogre tournament names, is now English.
- Inazuma Eleven 1's objective "Hit thelocker" reads "Hit the locker", and a line that used to show a code on screen now reads in full.
- The scout message in Inazuma Eleven 1 and 2 puts the player's name on its own line and says where to type it. Blog posts use the game's own "Connect Mode" wording.
- In Inazuma Eleven 3, team lists sort by English names.
- In Inazuma Eleven 2, the lines telling you where to find a player to scout named the wrong place (Fuji Forest) for hundreds of players. They name the right one now (Nara, Nara Deer Park, Naniwa Land, Kyoto, Osaka, Ehime or Fukuoka), matching the Japanese. The official English DS game has the same mistake.
- In Inazuma Eleven 2, some players you play to recruit said things like "That sounds like fun! I'd love to!" after losing to you, or "I think I thought you were someone else" after beating you. They react to who won now. In Inazuma Eleven 1's scouting menu, "Hey! That player's already on the team!" was where the game should ask if you want to scout someone. It asks now.
- Some Inazuma Eleven 2 lines read "Placeholder text: Retry select" or "Normal conversation 1". They're proper lines now, and I corrected smaller wording mistakes in all three games.
- More script lines were saying something different from the Japanese, such as a hint that you don't have the item you need yet. They're corrected in all three games.
- Menu pop-ups and prompts that lost the end of their sentence or broke in the middle of a word fit now, such as the new member slot screen in Inazuma Eleven 1, several team and move messages in Inazuma Eleven 2, the password quiz in Inazuma Eleven 3 and the trading messages.
- Two items in Inazuma Eleven 1 (Sunglasses and Meadow wear) showed another item's name and description. Some item, move and player descriptions said the opposite of the Japanese or left out what the item does, and a few called a player "he" or "she" wrongly. Those are corrected, along with a batch of typos.
- I went back through every player profile in all three games and compared it with the Japanese. A few dozen still said the wrong thing, nearly all from the official English, and I've corrected the ones I found.
- In Inazuma Eleven 3, the characters who explain the labels on special moves skipped "Power Punch". They cover it now.
- In Inazuma Eleven 2, one Kyoto recruit had the wrong name, and the team names on the Battle Route map didn't match the ones in the match.
- In Inazuma Eleven 3, the Premium Scouting list still showed Japanese team names. They're in English now.
- The blog called every new recruit "him", and the stat-up message in Inazuma Eleven 1 and 2 said GP where the rest of the game says FP.
- The messages for a damaged or unreadable save were still Japanese. They're in English now. The heading above them belongs to the console, so it doesn't change.
- Team titles were shortened to about eleven letters ("Fitnss Fans"). They're spelled out in all three games, in the menu and on the wireless records screen.
- About sixty speeches split at an awkward spot and continued in the next text box. The split falls at a natural pause now.
- In Inazuma Eleven 3, captions such as "The Next Day" ran into the sentence after them, and the first text box of Ogre's opening ended its first line with "-- A". The caption has its own line now, except in a few boxes with no room for it.
- In Inazuma Eleven 1, the question when you discard an item dropped its "?" onto the line below. It reads "Discard this item?" now, and two other small messages with the same problem were reworded to fit.
- In Inazuma Eleven 2, a console could crash when a scouted player joined the team. I moved the message, and the recruit scene now plays through on my original 3DS.
- The English is British in all three games, though I mostly kept "soccer" where the official English dialogue says it. In Inazuma Eleven 1's pictures and story movie subtitles I changed it to "football", apart from one picture of a letter (see Part B).

### Bugs in the original game

- In Inazuma Eleven 1, some story scenes (the start of chapter 4 is one) put a player from Stock into the group of four you walk around with. Swapping anyone on the team screen after that could delete a different reserve and list the walking player twice. That bug is in the original game. A swap keeps everyone now, but the update can't bring back a player you've already lost, and one you already have twice stays that way.
- Inazuma Eleven 2 has a different mistake in its team code that could, in theory, remove a second player when you dismiss one. I never saw it happen, but I've closed it off in 6.0 in case. A team list that was already damaged isn't repaired.

### Menus and pictures

- The title screens and menus are English: New Game, Continue, Multiplayer (Connect in Inazuma Eleven 3).
- Text drawn inside the game's graphics is English, including the help pages in Inazuma Eleven 2 and Ogre, and the "Examine" sign when you can inspect something.
- The Spark and Ogre Extras menus are English, and so are Spark's Continue box and the header bar on its save list.
- The chapter title cards are English in Inazuma Eleven 1, Inazuma Eleven 2 and Ogre.
- Inazuma Eleven 1's chapter 1 title card reads "Royal Academy is Here!", which is what the voice says.
- Inazuma Eleven 2's Multiplayer menus are English. Some pictures on its wireless and StreetPass screens are still Japanese (see the testing page).
- The Records screen in Inazuma Eleven 2 is laid out to fit English.
- In Inazuma Eleven 3's Extras, the Super Link screens for Lightning Bolt (Spark) and Ogre have an English "2→3 Super Link" logo, "2→3 Premium Scouting" and "2→3 Premium Items" headers in place of "Ogre Premium Link", and the Movies list shows one hand pointer instead of two.
- Names with a slash, like "Bolt/Bomb" on the Scout and Items boxes in Ogre's Premium Link, keep the slash. Before, the slash vanished.
- Spark's Secret Collection page no longer shows a stray "2" in its title, and Bomber's "Alien Invaders Set" is whole.
- In Inazuma Eleven 2, "Commands" sits inside its button, and "Connect Formation" has a normal gap between its words.
- In Spark and Ogre, the Super Link help pictures are English, including the logos and one help page that were still Japanese before 6.0.
- Ogre's Online Link page, under Extras, is in English.
- Inazuma Eleven 3's four "Download" help pages are numbered out of 4 now. The first three used to say 1/3, 2/3 and 3/3.
- Inazuma Eleven 2's movie viewer showed the Japanese logo on its card for the opening. That card is replaced.
- A heading in Inazuma Eleven 1's help pages was still Japanese. It reads "New Team-mates" now.
- Several pictures in Inazuma Eleven 1 still had American wording. "Soccer Blog" is "Football Blog" now, the same as in Inazuma Eleven 2 and 3, and the newspaper is the "Youth Football Journal". "Overtime" is "Extra Time", "Offsides" is "Offside", and the "Defense" move pictures say "Defence".
- A few help pages in all three games had words so close together that they looked joined up. They have normal gaps now.
- Inazuma Eleven 1's help page on learning special moves told you to pick "Learn move", but the button says "Learn special move". The page uses the button's name now.
- In Inazuma Eleven 2, the message on the Connection Map when you're short of Friendship points split "Friendship" across two lines, and the one for a player who's already being scouted lost the start of its second line. I've fixed both.
- In Inazuma Eleven 1 and 2, short team names in the small battles you get into while walking around had a wide gap before "& co.". It's a normal space now.
- In Inazuma Eleven 2 and 3, a small stray Japanese mark sat after the number of manuals or items you own. It's gone.
- Some Inazuma Eleven 2 help pages still had bits of Japanese in them, such as the team names and team level in one screenshot and a line on a recruiting page. I've cleaned them up.
- In Inazuma Eleven 3 and Ogre, the help pages about the website and its passwords were blank. They're in English now.
- In Inazuma Eleven 2 and 3, the save slot of a finished game said "Ch. 1" instead of chapter 10, because the last digit was cut off. It says "Ch.10" now.
- Inazuma Eleven 1's training screen said "Defense Course" in American spelling. It's "Defence Course" now, like the rest of the patch.
- Inazuma Eleven 2's recruit card spells Hokkaido right, and Ogre's name plate no longer draws a "Q" over the portrait.
- In Inazuma Eleven 2, some English pictures were bigger than the pieces the game cuts them into, so parts were missing or turned up in the wrong place: the return button when you pick a shot, "FIRED UP" on the scoreboard, the plates on the results screen, the Extra Route rematch screen, "Start match?", "Save data?", "Transfer" and "Partner". They're whole now. In Ogre, so are "Shot Blocking!" and the binder's headings.
- In Ogre's tournaments, "Victory!" was cut to "Vic", and the stage select said "Alus Academy Pitch" for Alius.
- In Inazuma Eleven 2, the wireless team screen showed "Team L" instead of "Team Level", the Trade screen's frame had a gap on the right, and the friendship and passion coins showed Y and N instead of F and P.
- A few staff names in the collection menu's credits are spelled the way the official Ogre credits spell them, and a faint broken line through some names in Inazuma Eleven 1's credits is gone.
- The lists of goals during and after a match could lose the end of their text with several goals or long names. They have more room now, and the minute is written as "12m" instead of "12 min." in Inazuma Eleven 2 and Team Ogre.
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
- A Japanese-voice version keeps the original voices, the original credits song and the original credits length. The text and menus are the same in both, but with the Japanese voices some of the credits are still in Japanese: the voice cast in Inazuma Eleven 1 and 2, the theme songs in 2, and all the staff names in 3.
- Inazuma Eleven 2's movie sound comes from the DS English version, cut to match the picture where the two differed.

### Movies

- The opening videos have English subtitles that match the song you hear: the opening on the game select screen in both voice versions, and in the Japanese-voice version the four game openings (Inazuma Eleven 1, Inazuma Eleven 2 Firestorm and Blizzard, and Inazuma Eleven 3 Bomber), which used to play the Japanese songs under lyrics written for the English dub.
- The Inazuma Eleven 1 opening has English lyric subtitles.
- The Inazuma Eleven 2 Firestorm and Blizzard openings have English lyrics and the English logo.
- The Inazuma Eleven 1 and 2 cutscene movies have English subtitles in place of the Japanese ones.
- The Spark and Ogre movies are English.
- With the Japanese voices, many Inazuma Eleven 3 cutscene subtitles (Spark, Bomber and Ogre) followed the English dub's timing, some of them seconds early. They follow the Japanese voices now.
- With the English voices, a few lines in Inazuma Eleven 2's cutscenes appeared at the wrong moment and one was missing. One Inazuma Eleven 3 movie got two lines it didn't have.
- In both versions, a lyric in Ogre's opening flashed past too fast to read, and a typo in an Inazuma Eleven 2 cutscene is fixed.
- With the Japanese voices, a short speech near the start of one Inazuma Eleven 3 cutscene has no subtitle (two lines that the English-voice version shows).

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
- On the top screen of Inazuma Eleven 1's training courses, "Flash Training Facility" was cut at the right edge. It's whole and centred now.
- In Inazuma Eleven 3, the line-up before a match drew player names on top of their element icons. A change of mine had pushed them there.
- The names in Inazuma Eleven 1's line-up before a match are centred better on their plates.
- In Inazuma Eleven 3, player names on cards such as the recruit result, the Connection Map and the status page sat too far left, and a long one could start outside its plate.
- In Inazuma Eleven 3's tournament bracket, the end of a long team name was drawn a second time over the team next to it.
- In Inazuma Eleven 3's Training Facility, the course description "Raise Kick and Body" was cut off ("Raise Kick and Bod"). The descriptions fit now.
- In Inazuma Eleven 3's Move Binder, the list title said "Catch" where it meant saves. It reads "Save (by name)" now.
- A few letters in dialogue sat too close together or too far apart, such as the gap before a capital C, and so did a set of item, profile and menu messages. They're evened out.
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
- In Inazuma Eleven 1's story movie subtitles and pictures I changed "soccer" to "football", apart from one picture of a letter, where the official English says "soccer" too.
- The name keyboard follows the American release's layout, except that the accented letters are an extra row on the letter pages, not the American release's separate accent page.
- The Japanese-voice version is my addition. None of the official English releases had a choice of voices.

To play it on a real 3DS you need custom firmware with Luma3DS. On PC, it runs in Azahar.

What isn't finished or tested yet, and the known problems, are on the [testing page](TESTING.md).
