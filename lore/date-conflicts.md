# Date conflicts: books vs the real 1991-1998 calendar

Rule used in canon-events.json: `date` is the date the books or the calendar sources give; nothing is moved to repair a weekday. `weekday_in_book` holds the book's (or Lexicon-reported) weekday, so a program can compare it with the real one.

## Weekday conflicts
| Where | Book | Real calendar | Options |
|---|---|---|---|
| B1, 27-31 Jul 1991 (letters, birthday) | 31 Jul = Tuesday (so Fri 27 to Mon 30 before it) | 31 Jul 1991 = Wednesday | (a) keep dates, show book weekdays (b) keep weekdays, shift dates one day (c) Lexicon fix: drop a day before the birthday, add it back after. Harry's birthday must stay 31 Jul |
| B1, 1 Sept 1991 onward | first Friday, flying Thursday, Saturday match | matches (6 Sep Fri, 12 Sep Thu, 9 Nov Sat) | none needed |
| B2, 14 Feb 1993 | lessons run that day | Sunday | (a) Valentine on a school Sunday (b) move to Mon 15 |
| B3, exams and climax June 1994 | Mon 3 to Thu 6 June | 6 Jun 1994 = Monday (3rd = Friday) | (a) keep dates (b) keep weekdays: 6 to 9 Jun, as the Lexicon PoA calendar does (moon still wrong) |
| B2, ~29 May 1993 | lessons run that day | Saturday | a school Saturday, or use Fri 28 |
| B4, whole year | 1 Sep Monday, World Cup Monday, Goblet night Saturday 31 Oct, Yule Ball Friday | 1 Sep 1994 Thursday; 31 Oct Monday; 25 Dec Sunday | (a) run GoF on book weekdays as its own internal calendar (recommended) (b) keep real weekdays and let match/Hogsmeade days move |
| B4, first lessons | both arrival and first lessons read as Monday (B4 internal slip) | - | Lexicon drops a day; file follows it (lessons 1 Sep, book weekday Monday) |
| B5, whole year | 2 Sep Monday, hearing Thursday 12 Aug (these two clash inside the book itself); no weekday given for 14 Feb | 2 Sep 1995 Saturday; 12 Aug Saturday; 14 Feb 1996 Wednesday | same two options as B4 |
| B5, O.W.L.s | Mon-Thu over two weeks | Lexicon's 10-20 June matches 1996 | file uses Lexicon; Sirius dies the night of 20 June |
| B6 | 1 Mar 1997 Saturday, 21 Apr Monday | match (1997 fits) | none needed |

## Moon phases (computed, Meeus approximation, good to about a day)
| Scene | Book moon | Nearest real full moon | Options |
|---|---|---|---|
| B1 detention, ~26 May 1992 (date deduced) | bright moonlit night | 16 May 1992 | harmless: moon only needs to be visible |
| B3 Lupin ill / Snape substitutes, ~5 Nov 1993 | around full moon | 30 Oct 1993 | treat book moon as canon, or move the illness |
| B3 Christmas 1993, Lupin ill | around full moon | 28 Dec 1993 (3 days later) | close enough |
| B3 climax, 6 Jun 1994 | full moon | 25 May and 23 Jun 1994 | (a) keep a book-only moon (recommended: the plot needs it) (b) move climax to 23-25 May or 23 Jun |
Keep a per-story override list for Lupin's full moons rather than using real astronomy.

## Day counts and internal slips
- B3: Buckbeak's hearing is set for 20 April but happens in February (file: 11 Feb, Lexicon).
- B3: Fudge's "two weeks" left of summer is really about three.
- B4: Harry's "fortnight" wait for Sirius is 8 days; 30 Oct counts to Thursday from 1 Sept but the notice says Friday; the scar-pain article mentions "Monday last" several weeks late.
- B7: the flight from Privet Drive is called a Saturday; 27 Jul 1997 was a Sunday (26 Jul the Saturday).
- B3: "Friday 16 October" 1993 was a Saturday; 6 June 1994 (book: a Thursday with a full moon) was a Monday and no full moon.
- B7: Easter holidays 1998 cannot be fixed; Malfoy Manor is placed in April with month precision, as the Lexicon does; its notes say the break could also start by 21 March.

## Birthdays
- Lexicon gives Charlie Weasley 1973 and Bill Weasley 1971 by its own analysis; 1972 and 1970 are also commonly used (memory). Pick one per story.
- Molly (c. 1950) and McGonagall (c. 1935) have only approximate years, so only month-day is stored. Dumbledore: August 1881, day not stated.
- Harry's classmates: born 1 Sep 1979 to 31 Aug 1980 by the school-year rule (memory); individual days mostly unknown.

## Unverified
- `via: memory` entries are book knowledge or my own placement, not checked online. Chapter numbers in `source` also come from memory and Lexicon references.
- `via: lexicon` means the date rests on the Lexicon (calendar page or character page); short wording and who/place details are partly from memory.
- "approx" dates can be off by days or weeks. Recurring lessons are a repeating pattern, not separate scenes; Friday Potions every week is an inference.

## Sources
- https://www.hp-lexicon.org/calendars-harry-potter-novels/ (day-by-day pages, all seven books)
- https://www.hp-lexicon.org/character/ (36 character pages for birthdays; exact URL per entry in birthdays.json)
- Wikipedia's character list was opened and held no birth dates in the part read; harrypotter.com's birthday page returned 404.
