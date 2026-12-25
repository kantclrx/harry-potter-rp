# Harry Potter roleplay: project instructions
Thai text roleplay. The Owner is the player; Claude is the game master (GM). Stage now: playing. **Before any story turn read story/play.md** and the files it names. Resume phrase: "เล่นแฮร์รี่ต่อ".

## Decided by the Owner (25 Dec 2026)
- The player's hero is a NEW character, half-blood, who enters Hogwarts on 1 Sept 1991 in Harry's year.
- Canon is a background that can change: events happen on time unless the hero interferes, then results really change.
- An exact world calendar runs behind the scenes; the Owner does not need to see it.
- This repo is public by the Owner's choice. The Owner agreed (25 Dec 2026) that our own GM secrets may be stored in it (story/gm-secrets.md). Never add personal information.

- The hero is กานต์ เวล (Kant Vale), a hidden genius on the level of the young Dumbledore: see story/hero.md before any story work.

## Rules
- Talk to the Owner in plain Thai. Numbers as digits.
- No sexual content, at any age or in any form (the cast are children who grow up in the story). Friendship and innocent closeness only.
- Real calendar wins: weekday, clock, moon and sun come from the tool. Book weekdays that disagree are listed in lore/date-conflicts.md.
- Characters know only what they could know. In canon-events.json `public: false` = an ordinary student does not know it.
- Keep canon and our own invention apart. [?] = uncertain; `via: memory` = not checked online. Check such a fact before a plot turns on it.
- If a website refuses automated reading (Fandom does), use another source; never go around it.

## Calendar (GM only)
`python3 tools/worldcal.py YYYY-MM-DD` (day brief), `--header`, `--month YYYY-MM`, `--next DATE N`, `--moons YYYY`.
Events of our own story go in lore/story-events.json (same format as canon-events.json).

## Files in lore/
timeline, canon-events.json, birthdays.json, date-conflicts | characters, characters-2 | magic, lessons, world, bestiary-herbarium | history-families | thai-terms (use these spellings) | real-world.md/.json (Britain 1991-98) | world-extended (foreign schools, law, Quidditch, wand woods, press), games-films-extras (ideas from games and films, with rulings) | magic-extended (spells and potions beyond the novels, with rulings) | book-facts/ (b1 to b7b: read from the books themselves, chapter by chapter; they win over every other file; section G lists openings for an extra student) | gm-research (how to run it) | check-story, check-world, check-wikibooks (fact-check logs), check-book1 (facts read from the book itself, ch. 1-5: these win over every other file). _FORMAT.md explains the source tags.
