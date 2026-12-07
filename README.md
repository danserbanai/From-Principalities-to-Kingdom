# From Principalities to Kingdom

### *A Romanian Victoria 2 flavour mod, 1836-1936*

> *Dreptate, Frăție.* ("Justice, Brotherhood.")
> Motto of the Wallachian revolutionaries, 1848

**1 January 1836.** Two small principalities sit on the lower Danube: **Wallachia** and **Moldavia**. Each has a prince confirmed by the Sultan, a constitution written under a Russian consul's eye, and boyars who quarrel over both. Across the Carpathians, Romanians in Transylvania, the Banat and Bukovina live under the Habsburgs. Across the Prut, Bessarabia has been Russian since 1812.

A hundred years later there is a **Kingdom of Romania** with a king, a constitution, a land reform behind it and borders its founders hardly dared imagine. Between those two dates come:
- a failed revolution and a double election;
- a prince deposed and a foreign prince crowned;
- a war of independence and a peasant revolt drowned in blood;
- a world war that nearly destroyed the country and then doubled it.

**From Principalities to Kingdom** tells that century as you play it. It adds 521 events and 12 decisions for Wallachia, Moldavia, the United Principalities and Romania. Each event checks the state of *your* game, so history can bend, stall or never happen. Since v1.1.0 no event tests only the date: milestones arrive when your game reaches them, and what never happens stays silent.

**[Download the latest release](https://github.com/danserbanai/From-Principalities-to-Kingdom/releases/latest)** · **[Install guide](INSTALL.md)** · Formerly "Romanian Chronicle 1836-1936"

> **Not yet tested in game.** Every package passed a static quality gate: encoding, braces, localisation, event ids, flags and `.mod` files, with no blockers or majors. Nobody has played these yet: event timing, AI choices, on-screen text, the Bessarabia transfer and the Great War branches. Expect rough edges, and please report what you find.

---

## What the mod adds

### A chronicle for every year
**101 yearly events, one for each year from 1836 to 1936.** Each one is written from the reference works listed under Sources and offers a historical choice and an alternative. Your choices set flags that later events read, so some decisions come back years afterwards: an emancipation left unfinished, or a Cuza loyalist plot after the 1866 coup.

### 313 new events on top of that
The expansion follows an event table of 281 rows. It covers:
- **The road to Union.** The 1848 revolutions in Bucharest and Iasi, Balta Liman, the Ad Hoc Divans, Cuza elected twice, and the secularisation of the monastery estates.
- **Independence and Kingdom.** The 1877-78 war, the Congress of Berlin and its conditions, Dobruja, the crown of 1881, and the politics of Liberals and Conservatives.
- **Land and its discontents.** The Rural Law of 1864, the 1888 rising, the land act of 1889, the Great Peasant Revolt of 1907 and the King's promise of land to the soldiers.
- **The lands beyond the borders.** News from Transylvania, the Banat, Bukovina and Bessarabia: the Memorandum and its trial, a university in Cernauti, the Sfatul Tarii.
- **The Great War, two ways.** Romania can enter on the Entente side: Sibiu, the Flamanda manoeuvre, Targu Jiu and Ecaterina Teodoroiu, Marasesti, Into Budapest. A separate branch, **Alongside the Central Powers**, opens a war for Bessarabia instead (Across the Prut, The Peace in the East).
- **Greater Romania.** The Union of 1918, Trianon, the land reform and the Little Entente, the Constitution of 1923, the return of Carol II, Grivita, and Titulescu's dismissal in 1936.
- **Hard chapters, told plainly.** Twenty sensitive episodes (pogroms, the far right, the minorities) are written in neutral, sourced language. The AI chooses the historical option.

### Effects that follow history
Where history changed the map or the state, the mod does too:
- suffrage reforms in 1917/1919
- cores on Transylvania and Bessarabia, and a claim to the Banat
- casus belli (Bulgaria 1900, the owner of Transylvania, the owner of Bessarabia)
- the 1921 alliance with Poland
- one carefully gated province transfer: Bessarabia in 1918, after the Sfatul Tarii's request, and only if Russia is exhausted and not at war with Romania

### Both principalities, or one Romania
**If the Union never happens,** Wallachia and Moldavia each get their own versions of the key events. **When both exist,** a shared event fires once, for whichever qualifies first.

### Owner-side events
**19 events for whoever holds Transylvania, Bukovina, Bessarabia or the Banat,** usually Austria, Hungary or Russia. The other side of the border sees history too.

### 12 decisions
The Rural Law of 1864 · Free Compulsory Primary Schooling · Secularise the Dedicated Monasteries · Found the Universities of Iasi and Bucharest · Found the Romanian Academy · Adopt the Leu · Found the National Bank · Create the State Railways (CFR) · The King Carol I Bridge at Cernavoda · Modernise the Port of Constanta · Spiru Haret's School Reform · The Land Reform of 1921

A start-of-game decision lets you switch the chronicle off.

### Optional: Research & Population add-on
**An optional boost for role players who want an easier run as Romania. It is not a cheat pack.** It has three tiers of research and population bonuses, with nothing military. A human player switches it on by decision before 1837; until then it does nothing.

---

## Timeline highlights

| Year | Event |
|---|---|
| 1836 | Assembly Against the Prince |
| 1838 | The Great Vrancea Earthquake |
| 1848 | The Revolution of 1848 |
| 1856 | The Treaty of Paris |
| 1859 | Cuza Elected Twice |
| 1864 | The Rural Law |
| 1866 | A Foreign Prince |
| 1877 | Independence! |
| 1878 | The Congress of Berlin |
| 1881 | The Kingdom of Romania |
| 1907 | The Great Peasant Revolt |
| 1913 | The Peace of Bucharest |
| 1916 | War for Transylvania |
| 1917 | Marasesti |
| 1918 | The Great Union |
| 1919 | Into Budapest |
| 1921 | Land Reform and the Little Entente |
| 1923 | The Constitution of the Union |
| 1930 | Carol II Returns |
| 1936 | Titulescu Dismissed |

The full year-by-year list, with sources, is in `HPM/HPM_RomanianChronicle/TIMELINE.md`.

---

## Requirements
- **Victoria 2: Heart of Darkness 3.04**
- **One base mod:**
  - **Historical Project Mod 0.4.6** (HPM) → use the HPM build
  - **Greater Flavor Mod** (GFM), current version from December 2026 → use the GFM build

  The two builds are not interchangeable.

## Quick install
1. Download the zip for your base mod from the [latest release](https://github.com/danserbanai/From-Principalities-to-Kingdom/releases/latest).
2. Unzip it into the **game install folder's** `mod\`, for example `...\steamapps\common\Victoria 2\mod\`. Do not unzip it into Documents.
3. In the launcher, tick **both** your base mod **and** "From Principalities to Kingdom (HPM)" or "(GFM)". Ticking only the base mod is the most common mistake.
4. Start a **new game** and play Wallachia or Moldavia. A popup saying **"From Principalities to Kingdom is loaded"** in the first days confirms the mod is active.

Full guide, with Steam and GOG paths, the folder layout and troubleshooting: **[INSTALL.md](INSTALL.md)**.

## What is in this repository

| Folder | What it is |
|---|---|
| `HPM/` | The mod, HPM build (`HPM_RomanianChronicle/` + `.mod`) |
| `GFM/` | The mod, GFM build (`GFM_RomanianChronicle/` + `.mod`) |
| `addons/research-population-pack/` | The optional add-on, HPM and GFM builds |
| `docs/` | Build notes, the event logic plan, the event table (xlsx), release notes, add-on research notes |
| `tools/` | The script that generates the add-on (not needed to play) |

Each package folder has its own `README.txt`, `CHANGED_FILES.md` and `QUALITY_GATE.txt`.

## Compatibility
- **Overlay submod.** It overrides no base-mod file. Folder names, flags (`rtl_*`) and event ids (`8800xxxxx`) are unchanged from the Romanian Chronicle, so old installs upgrade in place.
- **GFM.** Built for the current GFM ([Historical-Expansion-Mod/Greater-Flavor-Mod](https://github.com/Historical-Expansion-Mod/Greater-Flavor-Mod), December 2026). GFM tells some Romanian stories itself: 1848, Balta Liman, Vogoride's election, Cuza's double election, Cuza's reforms and the fall of Cuza in 1866. The GFM build reads GFM's own flags, so when GFM has told one of those stories, a short chronicle note replaces the matching yearly event and the 1848 chains stay silent. Nothing shows twice. GFM's Romania decisions (Islaz, Roma emancipation, Cuza's reforms, Become Romania) are untouched.
- **The add-on** overrides `common/triggered_modifiers.txt`: a full copy of the base file with `rtl_ck_` blocks appended. Any other mod that overrides the same file will conflict with it.
- **Multiplayer:** every player must load the same packages.
- **Saves:** start a new game. Old saves load, but events whose date has passed will not fire.

## Sources
The events draw on:
- Keith Hitchins, *The Romanians, 1774-1866* (1996)
- Keith Hitchins, *Rumania, 1866-1947* (1994)
- Kurt W. Treptow (ed.), *A History of Romania* (2001)
- Giurescu & Matei, *Chronological History of Romania* (1974)
- Nicolae Iorga's studies
- the sources cited in each event's entry in `TIMELINE.md` and in the event table in `docs/`

## Credits
Built on the **Historical Project Mod** (arkhometha and the HPM team) and the **Greater Flavor Mod** (the HFM/GFM teams). This repository contains only the submod files, not the base mods.

Further reading:
- `docs/BUILD_NOTES.md`: what the build contains and where it departs from the plan.
- `docs/Romanian_Chronicle_event_logic_plan.md`: the full design, with suggested in-game tests.
