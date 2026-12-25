# Fact check of story files (25 Dec 2026)

Method: compared the files with each other and against the pages under Sources. Books were not opened; "book" below means the checker's memory of the text. fandom.com not used. Weekday labels in timeline.md were recomputed: no wrong ones.

## Corrections made
| File | Old | New | Basis |
|---|---|---|---|
| timeline.md | Nimbus ~Thu 19 Sep 1991 | ~Fri 20 Sep (as canon-events) | PS calendar |
| timeline.md | Lockhart / Mandrakes ~Thu 3 Sep 1992 | Wed 2 Sep | book (Howler and first lessons same morning); matches canon-events. CoS calendar says 3 Sep |
| timeline.md | dormitory ransacked "~Mar" | ~Fri 7 May 1993 | book: evening before the match. Lexicon CS14 confirms only that it precedes the 8 May attack |
| canon-events.json | ransacking 1993-05-08 | 1993-05-07 | same |
| canon-events.json | Cloak/Mirror, Ron at Mirror, Dumbledore at Mirror: 25, 26, 27 Dec at 00:00 | same dates, 23:59 | 00:00 put each the night before (PS calendar) |
| canon-events.json | Norbert collected 9 May 00:00 | 9 May 23:59 | midnight ending Saturday; 150 points lost 01:00 on the 10th (PS calendar) |
| timeline.md | PoA exams 6-9 Jun, climax ~Thu 9 Jun 1994 | 3-6 Jun, climax 6 Jun | canon-events and date-conflicts.md already use 6; book: appeal on the sixth |
| timeline.md | GoF leaving feast "late Jun" 1995 | ~2-3 Jul | GoF calendar: feast 2 Jul, train 3 Jul |
| timeline.md | Decree 23 ~8 Sep 1995 | ~9 Sep | canon-events (book Monday) |
| characters.md | Walburga "dead by 1991 [?]" | d.1985 | history-families.md, from Rowling's Black tree |
| characters-2.md | Draco flees Forest "Nov 1991" | May 1992 | PS calendar (26 May) |
| history-families.md | Flint "6th year" | 5th year in 1991-92 | characters.md and characters-2.md (later printings; early ones say sixth) |
| lessons.md | Hermione 112% [B1] | marked [?] | book placement not confirmed |

## Open contradictions (suggested ruling)
1. Bill / Charlie birth years: birthdays.json 1971 / 1973 (Lexicon pages confirm these as the Lexicon's analysis); characters.md "c.1970 / c.1972 [?]". Lexicon also has Charlie leaving school in 1990, part-way through, while history-families.md says he left in 1991. Ruling: use 1970 / 1972 (Charlie simply finishes school June 1991) and change birthdays.json; not changed, it is a choice.
2. Quirrell: birthdays.json 26 Sep; characters.md "Birth not stated". Ruling: day 26 Sep, year not stated. (birthday not rechecked)
3. McGonagall: characters.md born 1935; birthdays.json has month-day only. Lexicon says "approximately 1935". Ruling: keep 1935 as approximate.
4. Gryffindor v Ravenclaw final 1996: canon-events 25 May, OotP calendar 1 Jun. Ruling: keep, approximate.
5. Ron's second wand: book willow; Rowling's site ash (Lexicon). Ruling: book.

## Unverified
- canon-events.json: 79 of 478 entries are `via: memory` (48 of the 195 between 1 Jun 1991 and 30 Jun 1993). 68 entries in that range are inferred weekly lessons. Those on the Lexicon PS and CoS calendars agree on date; the rest were not checked.
- Not opened: PoA and Deathly Hallows calendars, so Year 3 and Year 7 rest on the earlier pass. The GoF, OotP and HBP calendars were checked for major dates only, not every entry.
- Looks, families, houses, school years of the main people: checked for consistency and against memory, no error seen; only Ron and McGonagall re-opened online.
- history-families.md (minister list, Black tree) and lessons.md detail: consistency and memory only.
- Chapter numbers in canon-events `source` fields.

## Sources opened
- https://www.hp-lexicon.org/calendars-harry-potter-novels/day-day-calendar-philosophers-stone/
- https://www.hp-lexicon.org/calendars-harry-potter-novels/day-day-calendar-chamber-secrets/
- https://www.hp-lexicon.org/calendars-harry-potter-novels/day-day-calendar-goblet-fire/
- https://www.hp-lexicon.org/calendars-harry-potter-novels/day-day-calendar-order-phoenix/
- https://www.hp-lexicon.org/calendars-harry-potter-novels/day-day-calendar-half-blood-prince/
- https://www.hp-lexicon.org/about/books/cs/cs14/
- https://www.hp-lexicon.org/character/weasley-family/bill-weasley/ , .../charlie-weasley/ , .../ron-weasley/
- https://www.hp-lexicon.org/character/mcgonagall-family/minerva-mcgonagall/
- https://en.wikipedia.org/wiki/Hogwarts_staff (first part only)
