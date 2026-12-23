# Recon map: Netflix (web)

Scope: The core watching loop on the web: profile selection, the browse home, title details, the player, search, My List and continue watching. Sign-up, billing, downloads and TV apps are out of scope.
For: A demo clone that runs in the browser under its own brand (working name: **Perde**), with original, fictional content.
Date: 2026-11-28

> Note: this recon draws on the publicly known behaviour of the web app and its help center. No pages were opened, no source code or network traffic was read, and no account was used in this session. Screenshots were not taken, so `replica/screens/` is empty.

## Sources

| # | source | URL | notes |
| --- | --- | --- | --- |
| 1 | help center | https://help.netflix.com/ | profiles, My List, maturity ratings, playback controls, keyboard shortcuts |
| 2 | pricing / plans page | https://www.netflix.com/signup/planform | plans gate screen count and quality; not cloned |
| 3 | marketing site | https://www.netflix.com/ | core loop in their words: unlimited films and series, cancel anytime |
| 4 | public walkthrough videos | (YouTube, "netflix web ui tour") | hover cards, details modal, player controls |
| 5 | user's own account | none | not used |

## Core loop

Pick a profile, find something to watch from personalized rows or search, play it, and pick it back up later from "Continue watching".

## Screens

| ID | screen | route / how to reach | purpose | key components | states seen |
| --- | --- | --- | --- | --- | --- |
| S01 | Profile picker | app start, "Change profile" | choose who is watching | profile tile, "Add profile", "Manage profiles" | 1 profile, several profiles, manage mode |
| S02 | Profile editor | S01 manage mode | name, avatar, kids profile | text input, avatar picker, toggle, delete | new, edit |
| S03 | Home (browse) | after S01 | discovery | top nav, hero billboard, title rows, Top 10 row, Continue watching row | filled, kids profile, first visit (no continue row) |
| S04 | Series / Films | nav | same as S03, filtered by type | genre picker, rows | filled |
| S05 | Title details modal | click card / "More info" | decide whether to watch | hero, play, add to list, rating, metadata, episode list, season picker, more like this | film, series, in my list |
| S06 | Hover card | hover a card | quick preview without opening | enlarged card, play, add, more info, match %, maturity, genre tags | default |
| S07 | Player | Play | watch | video, back, play/pause, ±10 s, volume, timeline, skip intro, next episode, fullscreen | playing, paused, intro, ending (next-episode countdown) |
| S08 | Search | search icon in nav | find a title by name, genre or cast | search input, result grid | empty query, results, no results |
| S09 | My List | nav | titles the user saved | grid | empty, filled |
| S10 | New & Popular | nav | what's new, Top 10 | Top 10 row, "coming soon" | filled |

## Flows

```
F01 Pick a profile and start watching a title from the hero
    S01 -> S03 -> S07
    happy path clicks: 2
    edge: kids profile only sees 7+ titles

F02 Find a title, read about it and play it
    S03 -> S06 (hover) -> S05 -> S07
    happy path clicks: 2-3
    edge: series starts at episode 1 or at the last unfinished episode

F03 Continue an unfinished title
    S01 -> S03 (Continue watching row) -> S07 (resumes at saved second)
    happy path clicks: 2
    edge: title finished (>95%) -> it leaves the row; last episode finished

F04 Watch a series back to back
    S07 -> end of episode -> "Next episode" countdown -> S07 (next episode)
    happy path clicks: 0
    edge: last episode of the season / of the series

F05 Save to My List and find it later
    S06 or S05 "+" -> S09
    happy path clicks: 2
    edge: remove from list, empty list

F06 Search
    S03 -> S08 -> S05 -> S07
    happy path clicks: 3 plus typing
    edge: no results, Turkish characters (ı/i, ş/s)

F07 Add a kids profile
    S01 -> manage -> S02 -> S01
    happy path clicks: 4
```

## Components

| component | variants | states | used on |
| --- | --- | --- | --- |
| Top nav | transparent over the hero, solid after scrolling | active link | S03, S04, S08–S10 |
| Hero billboard | film, series | — | S03, S04 |
| Title card | standard, Top 10 (big rank number), continue (progress bar) | default, hover, focus | S03, S04, S08–S10 |
| Row (horizontal carousel) | standard, Top 10 | scroll arrows, first/last | S03, S04, S10 |
| Hover card | — | appear delay | S03, S04 |
| Modal | title details | open, closed | S05 |
| Episode item | — | watched, partially watched | S05 |
| Player controls | — | visible, auto-hidden after 3 s | S07 |
| Profile tile | normal, add, editing | hover, focus | S01, S02 |
| Button | primary (play), secondary (more info), round icon | default, hover, focus, active | all |
| Toast | — | appear, dismiss | add/remove from list |

## Inferred data model

```
Profile     id, name, avatar, is_kids
            evidence: S01, S02, help "profiles"            confidence: high
Title       id, type (film | series), name, year, maturity, genres[], cast[],
            description, duration_min (film), seasons[] (series)
            evidence: S05, S06                              confidence: high
Episode     id, title_id, season, number, name, duration_min, summary
            evidence: S05 episode list                      confidence: high
ListItem    profile_id, title_id, added_at
            evidence: S09, "+" button                       confidence: high
Progress    profile_id, title_id, episode_id?, position_s, duration_s, updated_at
            evidence: continue row progress bar, S07 resume confidence: high
```

Relationships: Profile 1-n ListItem, Profile 1-n Progress, Title 1-n Episode (series), Title 1-n Progress.

## Feature matrix

See `features.csv`. Must: 16, should: 9, could: 4, skip: 7.

## Out of scope (cannot or should not be cloned)

- The licensed film and series catalogue, its posters, trailers and artwork. The clone uses original fictional titles with generated artwork.
- The Netflix name, logo, red brand color, "N" mark, the intro sound and any marketing copy.
- The recommendation engine and real viewing data. The clone uses simple rules (genre, recency).
- Payments, plans, DRM, adaptive streaming, downloads, TV/console apps.

## Size

Screens 10, flows 7, entities 5. Hard parts: the player (controls, resume, next-episode countdown), hover cards that do not jump around inside horizontal rows, and generating varied original artwork without image assets. Size: **S** for a single-page browser demo with local data; **L** for a real product with streaming, accounts and billing.
