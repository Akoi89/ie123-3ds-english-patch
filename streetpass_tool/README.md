# IE123 StreetPass Tool

A small Homebrew Launcher app for Inazuma Eleven 1･2･3!! on 3DS. Some players, keys, gear and Special Moves in all three games only unlock when you pass people on StreetPass, 45 of them for the full set, which is hard to do now. This app raises the StreetPass count in your save so the game unlocks all of it itself.

It works with the Japanese game and with my English patch. I've tested it on the Azahar emulator and on one original 3DS (installed game, English patch tester build 2.1), and a player has used it on their own 3DS with version 5. I haven't tried it with a cartridge yet.

### [⬇ Download IE123_StreetPass_Tool.3dsx](https://github.com/Akoi89/ie123-3ds-english-patch/releases/tag/streetpass-tool-1.0)

[How to use it](#how-to-use-it) · [Players](#players-you-unlock) · [Keys, gear and moves](#keys-gear-and-moves-you-unlock) · [Undoing it](#undoing-it) · [If something goes wrong](#if-something-goes-wrong) · [What's been tested](#whats-been-tested)

<img src="../images/streetpass-unlock.png" width="800" alt="Two of the game's Congratulations messages in English. One unlocks Inazuma Eleven characters from Chapter 3, the other unlocks Inazuma Eleven 2 characters and items after the credits.">

## What it does

- The game keeps how many people you've passed in `Menu.sav`, a 24-byte file in the save. The app sets that count to 48 if it's below 45, which is the most the game ever asks for.
- It changes nothing else and never touches your story saves (`ina*_save.dat`), unless you ask it to [put a whole backup back](#undoing-it).
- The next time you reach the screen where you pick a game, the game hands out the unlocks itself, one "Congratulations!" message at a time (27 of them on a save that has none yet). Each one says which chapter those players turn up from. The last one says all StreetPass characters and items are unlocked.
- If your count is already 45 or more, or everything is unlocked, it tells you and writes nothing.
- You only need to do it once. The count covers all three games and every save slot, and you can do it at any point in the story.

It only unlocks what the game ties to StreetPass. Anything that belongs to one version, or needs a link with another copy, stays as it was.

## How to use it

1. You need a 3DS with custom firmware and the Homebrew Launcher. Copy `IE123_StreetPass_Tool.3dsx` to the `3ds` folder on your SD card.
2. Back up your save with Checkpoint and copy that backup to your PC. The app makes its own backup too, but it sits on the same SD card.
3. Close the game completely (HOME, then Close).
4. Open the app from the Homebrew Launcher and press A. If you have both the installed game and a cartridge, it asks which save to use.
5. Press Y to unlock. On the next screen A backs up your save first and then unlocks; Y unlocks without a backup.
6. When it says "Done!", press START to leave, start the game and go to the screen where you pick a game. Press A on each message until they stop.

With the Japanese game the messages are in Japanese, headed `おめでとうございます！`.

## Players you unlock

There are 60 in each game: 52 spread over the chapters and 8 more after the credits. Nobody joins by themselves. The messages only make them available, and you still have to scout them.

- **Inazuma Eleven:** talk to Celia in the club room, choose Search by Name and type the name from the table. Then go outside and walk around. She phones after a minute or so to say she's found them, but only while you're walking.
- **Inazuma Eleven 2:** use Search by Name here too.
- **Inazuma Eleven 3:** find them on the Connection Map. The list is the same in Spark, Bomber and Ogre.

In the first two games, these players never come up when you search by criteria, only by name. When you type one:

- Start with a capital letter.
- The search only knows the first eight letters, so type `Vacancie`, `Pitchfor` and `Hardcase` for Vacancies, Pitchford and Hardcasel.
- It finds everyone whose name starts with what you typed, so Trum also brings up Trumper.

The names are the ones in my English patch. In the Japanese game the search wants the Japanese name in kana, so these won't find anyone there.

The count is how many people you'd have had to pass. With this app you meet all of them at once, so only the chapter matters.

| Game | You can scout them from | Count needed | Players |
| --- | --- | --- | --- |
| Inazuma Eleven | Chapter 3 | 3 | Caine, Hardy, Trum, Meades, Burns, Mate |
| Inazuma Eleven | Chapter 4 | 6 | Hockside, Twigg, Mardy, Coop, Damus, Mocking |
| Inazuma Eleven | Chapter 5 | 9 | Rassock, Tiny, Drummond, Atwater, Rio, Mose |
| Inazuma Eleven | Chapter 6 | 13 | Cave, Tooset, Straws, Marie, O'Resis, O'Miles |
| Inazuma Eleven | Chapter 7 | 19 | Vanpark, Wordsy, Priter, Scara, Gobble, Botty, Vacancies |
| Inazuma Eleven | Chapter 8 | 25 | Emarry, Shakin, McFlea, Wrought, Chapp, O'Lepsy, Freeby |
| Inazuma Eleven | Chapter 9 | 31 | Woo, Glodight, Masher, O'Rator, Fagus, Fitspire, Ambie |
| Inazuma Eleven | Chapter 10 | 37 | Able, Spoakes, Maggie, Denton, Yeller, Breaker, Verence |
| Inazuma Eleven | After the credits | 43 | Rower, LeGume, Attick, Bragg, Snap, Rush, Crocket, Bean |
| Inazuma Eleven 2 | Chapter 3 | 4 | Snap, Bean, Maggie, Breaker, Tinter, Easley |
| Inazuma Eleven 2 | Chapter 4 | 7 | Reading, Anomy, Strummon, Igma, Donce, Daguerre |
| Inazuma Eleven 2 | Chapter 5 | 10 | O'Laugh, Fudge, Checker, Burdine, Bowing, Pitchford |
| Inazuma Eleven 2 | Chapter 6 | 15 | Konik, Later, Tompkins, Pullens, Selima, Knotted |
| Inazuma Eleven 2 | Chapter 7 | 21 | Trope, Karnes, Tactor, Hand, Steed, Haskell, Stratio |
| Inazuma Eleven 2 | Chapter 8 | 27 | Haywood, Jowell, Severin, Clears, Pummel, Gaudier, Dunnit |
| Inazuma Eleven 2 | Chapter 9 | 33 | Wriston, Fakhoury, Terra, Roamer, Pagoda, Dragon, Fary |
| Inazuma Eleven 2 | Chapter 10 | 39 | Cooper, Hardcasel, Sprinton, Seating, Nighting, Breer, Dauger |
| Inazuma Eleven 2 | After the credits | 45 | Shyder, Mighty, Copple, Shorn, Baker, Brownie, Keep, Seuer |
| Inazuma Eleven 3 | Chapter 4 | 5 | Ben Curd, Jay Pan, Olivia Baker, Gem Shorn, Nancy Polearm, Prunella Keep, Lewis Brownie |
| Inazuma Eleven 3 | Chapter 5 | 8 | Connor Seuer, Kaya Haskell, Bruce Barkley, Alex Copple, Becca Pilgreen, Siria Chattsley, Darren Catt |
| Inazuma Eleven 3 | Chapter 6 | 11 | Elata Mighty, Sofia Brashier, Sabrina Carow, Bob Beelzy, Merry Piper, Doug Boateng, Chuckie Roper |
| Inazuma Eleven 3 | Chapter 7 | 17 | Ray Pier, Jen Erris, Jude Ellery, Seamus Rock, Matt Skerade, Inke Marks, Hedwig Hodge |
| Inazuma Eleven 3 | Chapter 8 | 23 | Heidi Rood, Elvis Schumacher, Julia Mason, Ria Carnival, Sue Accharin, Keshia Readingplace, Helmut Hoarder, Michael Shako |
| Inazuma Eleven 3 | Chapter 9 | 29 | Devlin Ogor, Holly Marx, Kit Fischer, Becks Binder, Demerara Kane, Tribulus Galtrop, Joy Seeker, Buff Bagenal |
| Inazuma Eleven 3 | Chapter 10 | 35 | Ghoulian Haunter, Lennon Trousers, Newt Perfect, Bjorn Villen, Urbana Street, Tiger Bleriot, Dirk Byker, Charles LeMans |
| Inazuma Eleven 3 | After the credits | 41 | Sagaminator, Ken Mayfield, Poppy Playhard, Severin Volei, Brava Hardy, Ralph Chasing, Fanella Waftgood, Monarch Rome |

## Keys, gear and moves you unlock

These aren't given to you either. They go on sale once you've seen the credits in that game, all in one shop. Before that, the shop doesn't list them. The price is in brackets.

| Game and shop | Keys and tickets | Gear | Special Move manuals |
| --- | --- | --- | --- |
| **Inazuma Eleven**<br>Raimon's school shop, first floor | Gym storeroom key (6,000)<br>Tower hut key (6,000) | Three star kit (3,840)<br>Princely kit (4,480)<br>Flame bracelet (3,500)<br>Inazuma bracelet (4,000) | Dark Tornado (3,000)<br>The Galaxy (8,000) |
| **Inazuma Eleven 2**<br>G-Mart by the station | Secret warehouse key (6,000)<br>Lighthouse room key (6,000) | Inazuma boots (5,500)<br>Inazuma gloves (6,000)<br>Future kit (7,000)<br>Cosmos bracelet (4,000) | God Knows (8,000)<br>Tri-Pegasus (10,000)<br>Meteor Blade (10,000)<br>Inazuma-1 Drop (25,000)<br>Triple God Hand (25,000)<br>Neo Galaxy (30,000) |
| **Inazuma Eleven 3: Spark and Bomber**<br>Kool Kit, at the back of the shopping area | Club room key (6,000)<br>Sweet shop key (6,000)<br>Ticket of Darkness (3,000)<br>Allstars Ticket (10,000) | Piranha boots (5,000)<br>Fighter boots (5,000) | Iron Wall (2,600)<br>God Hand X (3,200)<br>Giant Spider (3,600)<br>Pegasus Shot (4,200)<br>Barbarian Shield (4,200)<br>Celestial Smash (10,000)<br>Excalibur (10,000)<br>Super Elastico (10,000)<br>Emperor Penguin X (12,000)<br>Supernova (14,000)<br>Brave Shot (16,000)<br>Emperor Penguin No. 3 (16,000)<br>God Break (16,000)<br>Chaos Break (18,000) |
| **Inazuma Eleven 3: Ogre**<br>Kool Kit, at the back of the shopping area | Club room key (6,000)<br>Sweet shop key (6,000)<br>Ticket of Darkness (3,000)<br>Allstars Ticket (10,000) | Piranha boots (5,000)<br>Fighter boots (5,000) | Doom Spear (3,600)<br>Electrap (3,600)<br>Giant Spider (3,600)<br>Celestial Smash (10,000)<br>Devil Ball (10,000)<br>Heaven's Ascent (10,000)<br>Samba Strike (10,000)<br>Double Jaw (12,000)<br>Maximum Fire (12,000)<br>The Dawn (12,000)<br>Brave Shot (16,000)<br>Doom Break (18,000)<br>Shadow Ray (18,000) |

In Inazuma Eleven 3, the club room key opens the storage room in the club room, and the sweet shop key opens the side gate by the Raimon gym. Going by their descriptions, the two tickets are for extra competition routes.

## Undoing it

Backups go to `sd:/3ds/IE123_StreetPass_Tool/backups/<date_time>/`. To put one back, run the app, press X and pick the folder.

- **Y** puts back only `Menu.sav` and keeps your progress.
- **A** puts back every file in the backup, so anything you've played since is lost.

Either way, your save as it is right then gets backed up first. I've only tested the Y restore, on Azahar.

The app makes its backup just before it unlocks. If you go back to that backup, the old StreetPass count comes back with it, so run the app again afterwards.

## If something goes wrong

If the app can't do something safely, it prints a line starting with `STOPPED:` and writes nothing more.

- **"no save found for the game":** start the game once and save, or put the cartridge in, then try again.
- **"the save has a sub-directory":** there's a folder inside the save, and the game's own save only has files in it. It can happen when a backup is put back with an extra folder in it. Restore a backup that only has the files, then run the app again.
- **"write failed", "commit failed" or "read-back differs":** the change may not have gone in properly. Put your backup back before you play.
- **No messages in the game:** they show on the screen where you pick a game, not inside a game. Close the game completely and start it again.
- **Celia can't find a player:** check the spelling and the chapter in the table. She won't find anyone from a later chapter than the one you're in.
- **The shop doesn't have the items:** they need the credits of that game, not only the StreetPass count. Finishing one game doesn't open the shop in the others.

If you're still stuck, open an [issue](https://github.com/Akoi89/ie123-3ds-english-patch/issues) and tell me what the `STOPPED:` line says.

## What's been tested

- **My original 3DS:** the unlock without a backup, and the messages afterwards.
- **A player's 3DS:** the messages for all three games, and the new items in Inazuma Eleven's school shop after the credits.
- **Azahar:** the unlock with and without a backup, all 27 messages, putting back `Menu.sav`, and Search by Name in Inazuma Eleven. Celia found Caine with the count raised and found nobody without it. I didn't go on to recruit him.
- **Not tested:** a cartridge, putting back a whole backup, and scouting or shopping for any of this in Inazuma Eleven 2 and 3. I read those lists out of the game's own code and tables, so if something isn't where this page says, please tell me.

## On a PC

If you'd rather edit a save on a Windows PC, DOS Inazuma's [StreetPass Activator](https://dosinazuma.wordpress.com/2021/09/04/inazuma-eleven-123-streetpass-activator-v1/) sets the same count. You point it at a folder with your save in it, so on a 3DS you'd copy the save off and back with Checkpoint. It doesn't make a backup. Its readme says it was made for the game without the update. I've read what it does but haven't run it.

## Building it

With devkitARM and libctru from devkitPro, run `sh build.sh` from the devkitPro msys2 shell. It builds in `/tmp` and copies the .3dsx to `build/`. The release file was built from this source, sha256 `22cef3e3632980de0339067d8c7d88e562cde4343a4756453c0b9b48bd25f9b7`.

## Credits

- The `Menu.sav` layout, the unlock table and the lists on this page come from reading the game's own code and data. OkdakSempai's StreetPass Activator (DOS Inazuma) does the same job on a PC; I didn't use any of its code.
- devkitPro, devkitARM and libctru.
- The tooling was written with LLM assistance (Claude, through Claude Code).

This is a fan project. It isn't affiliated with or endorsed by Level-5 or anyone who owns the game.
