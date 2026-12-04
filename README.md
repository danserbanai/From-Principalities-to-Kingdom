# From Principalities to Kingdom

*A Romanian Victoria 2 flavour mod* (formerly "Romanian Chronicle 1836-1936"). In the launcher it appears as **From Principalities to Kingdom (HPM)** or **(GFM)**.

**Download:** the [latest release](https://github.com/danserbanai/From-Principalities-to-Kingdom/releases/latest). **Install:** see [INSTALL.md](INSTALL.md).

An event and decision expansion for Romania (Wallachia, Moldavia, United Principalities, Romania) covering 1836 to 1936, with 313 new events on top of the 207 shipped Chronicle events (521 in all, counting the load-check notice). It comes in two builds, one for each base mod, plus an optional research and population add-on.

> **Warning: not tested in game.** Everything here passed a static quality gate (encoding, braces, localisation, event ids, flags, `.mod` files), but event timing, AI choices, on-screen text, the Bessarabia transfer and the Great War branches have not been played. Expect rough edges and please report what you find.

All packages need **Victoria 2: Heart of Darkness 3.04**.

## What is in this repository

| Folder | What it is | Base mod it needs |
|---|---|---|
| `HPM/` | From Principalities to Kingdom, HPM build (`HPM_RomanianChronicle/` + `HPM_RomanianChronicle.mod`) | Historical Project Mod 0.4.6 |
| `GFM/` | From Principalities to Kingdom, GFM build (`GFM_RomanianChronicle/` + `GFM_RomanianChronicle.mod`) | Greater Flavor Mod (current master, Dec 2026) |
| `addons/research-population-pack/HPM/` | Optional cheat add-on: research and population bonuses for Romania, opt-in by decision, nothing military | Historical Project Mod 0.4.6 |
| `addons/research-population-pack/GFM/` | Same add-on, GFM build | Greater Flavor Mod (current master, Dec 2026) |
| `docs/` | Build notes, the event logic plan, the event expansion table (xlsx) and the add-on research notes | n/a |
| `tools/` | `build_cheats_pack.py`, the script used to generate the add-on (not needed to play) | n/a |

The HPM and GFM builds are **not interchangeable**: use the one that matches your base mod. Each package folder has its own `README.txt`, `CHANGED_FILES.md` and `QUALITY_GATE.txt` with details.

## Install

0. Step-by-step guide with the usual mistakes: [INSTALL.md](INSTALL.md). Mods go in the game install folder (`...\steamapps\common\Victoria 2\mod\`), not in Documents.
1. Copy the package folder and its `.mod` file into `Victoria 2/mod/`. For example, for HPM copy `HPM/HPM_RomanianChronicle/` and `HPM/HPM_RomanianChronicle.mod`, so you end up with `mod/HPM_RomanianChronicle/` next to `mod/HPM_RomanianChronicle.mod`.
2. Make sure the base mod (HPM 0.4.6 or GFM) is installed in `mod/` as well.
3. In the launcher, tick the base mod **and** "From Principalities to Kingdom (HPM)" or "(GFM)". Ticking only the base mod (and the add-on) is the most common mistake.
4. Optional: also copy the matching Research & Population Pack (`addons/research-population-pack/<BASE>/`) and tick it. Its decisions are only available before 1 January 1837, and it does nothing until a human player opts in.
5. Start a **new game**. Old saves load, but events whose date has passed will not fire.

## If no event appears

1. In the first days of a new game a notice **"From Principalities to Kingdom is loaded"** pops up for the human player, whatever country you play. No notice means the submod is not loaded.
2. Check the layout: `Victoria 2/mod/` must hold `HPM_RomanianChronicle.mod` (or `GFM_...`) and the folder `HPM_RomanianChronicle/` side by side, with `events/` directly inside that folder. Do not copy the repository's `HPM/` folder itself into `mod/`, because that would land inside the base mod's own `mod/HPM/` folder. Windows "Extract All" adds an extra folder named after the zip; move the two items up out of it.
3. Tick both the base mod and the Chronicle in the launcher, and start a new game.
4. The events fire for Wallachia, Moldavia or Romania. Do not take the decision "Disable From Principalities to Kingdom" (offered before 1837).
5. Console test (`~`): `event 880020001 WAL` or `event 880025002 MOL`. Nothing at all means the files are not loaded; raw keys such as `EVTNAME880020001` mean the `localisation` folder is missing.
6. Logs: `Documents/Paradox Interactive/Victoria II/logs/error.log`.

## Compatibility notes

- The Research & Population Pack overrides `common/triggered_modifiers.txt` of the base mod (a full copy with `rtl_ck_` blocks appended). Any other mod that overrides the same file conflicts with it.
- In GFM, GFM's own Romania content (the 1848 revolution, Balta Liman, Cuza's reforms, Become Romania) is left untouched, and the Chronicle adds no event that repeats it.
- Multiplayer: every player must load the same packages.

## Further reading

- `docs/BUILD_NOTES.md`: what the final build contains and where it deviates from the plan.
- `docs/Romanian_Chronicle_event_logic_plan.md`: the full design, including suggested in-game tests (sections 8 and 10.5).
- `docs/Romanian_Chronicle_event_expansion_table.xlsx`: one row per new event.

## Credits

Built on the Historical Project Mod (arkhometha and the HPM team) and the Greater Flavor Mod (the HFM/GFM teams). This repository contains only the submod files, not the base mods.
