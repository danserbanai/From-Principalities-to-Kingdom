# Installing From Principalities to Kingdom

*From Principalities to Kingdom - a Romanian Victoria 2 flavour mod.* Formerly "Romanian Chronicle 1836-1936".

> **The launcher name changed in v1.0.0.** The mod now appears in the launcher as **"From Principalities to Kingdom (HPM)"** or **"From Principalities to Kingdom (GFM)"**. Before, it was "HPM - Romanian Chronicle 1836-1936" or "GFM - Romanian Chronicle 1836-1936". The folder names (`HPM_RomanianChronicle`, `GFM_RomanianChronicle`), event ids and flags are unchanged. After updating, tick the new name.

## What you need
- **Victoria 2: Heart of Darkness**, patched to 3.04. The launcher may still say "Latest version is 3.03"; that is normal.
- **One base mod**, already installed and working:
  - **Historical Project Mod 0.4.6** (HPM). Use the HPM build.
  - **Greater Flavor Mod** (GFM). Use the GFM build.

  The two builds are not interchangeable.
- Optional: the **Research & Population** add-on for the same base mod. It is a boost for role players who want an easier run as Romania, not a cheat pack.

## Downloads ([GitHub release](https://github.com/danserbanai/From-Principalities-to-Kingdom/releases/latest))

| File | What it is | Launcher name |
|---|---|---|
| `FromPrincipalitiesToKingdom_HPM.zip` | The mod, HPM build | From Principalities to Kingdom (HPM) |
| `FromPrincipalitiesToKingdom_GFM.zip` | The mod, GFM build | From Principalities to Kingdom (GFM) |
| `FromPrincipalitiesToKingdom_ResearchPopulation_HPM.zip` | Optional add-on, HPM | From Principalities to Kingdom - Research & Population (HPM) |
| `FromPrincipalitiesToKingdom_ResearchPopulation_GFM.zip` | Optional add-on, GFM | From Principalities to Kingdom - Research & Population (GFM) |

Each zip holds exactly one `.mod` file and one folder. Both go straight into the game's `mod` folder.

## Step 1. Find the game's `mod` folder
Victoria 2 loads mods from its **install folder**, not from Documents.
- **Steam:** in the Steam library, right-click Victoria 2 > Manage > Browse local files. The usual path is `C:\Program Files (x86)\Steam\steamapps\common\Victoria 2\mod\`.
- **GOG / Paradox store / disc:** the folder that contains `v2game.exe` (for example `C:\GOG Games\Victoria 2\`), then `mod\`.
- **Not here:** `Documents\Paradox Interactive\Victoria II\` only holds saves, logs and caches. Mods copied there are ignored.

You are in the right folder if it already contains your base mod: `HPM.mod` and the `HPM` folder, or `GFM.mod` and the `GFM` folder.

## Step 2. Copy the files
1. Open the zip, for example `FromPrincipalitiesToKingdom_HPM.zip`.
2. Drag its **two items** straight into `mod\`: `HPM_RomanianChronicle.mod` and the folder `HPM_RomanianChronicle`.
3. If you are updating, delete the old `HPM_RomanianChronicle` folder and `.mod` first, then copy the new ones.

The result must look like this (HPM example):
```
Victoria 2\mod\HPM.mod
Victoria 2\mod\HPM\...
Victoria 2\mod\HPM_RomanianChronicle.mod
Victoria 2\mod\HPM_RomanianChronicle\events\rtl_Chronicle.txt   (and the other files)
Victoria 2\mod\RomanianChronicle_RP_HPM.mod                       (optional add-on)
Victoria 2\mod\RomanianChronicle_RP_HPM\...                       (optional add-on)
```

## Step 3. Tick the mods in the launcher
Start `victoria2.exe`. In "Select mod to play", tick **all** of these:
- [x] Historical Project Mod 0.4.6 (or Greater Flavor Mod)
- [x] From Principalities to Kingdom (HPM) (or (GFM))
- [x] From Principalities to Kingdom - Research & Population (HPM). Optional.

**Ticking only the base mod and the add-on is the most common mistake.** The game then runs without any of this mod's events. If a tick doesn't stay, click it again; this is a known launcher quirk. Then click "Start Victoria 2".

## Step 4. Start a new game and confirm
- Start a **new game** on 1 January 1836. Old saves load, but events whose date has passed will not fire.
- In the first days, a popup **"From Principalities to Kingdom is loaded"** appears, whatever country you play. That confirms the mod is active.
- Play **Wallachia** or **Moldavia** for the main content. The yearly events fire for Wallachia, Moldavia and later Romania. If you play the country that holds Transylvania, Bukovina, Bessarabia or the Banat (usually Austria, Hungary or Russia), you see a few owner-side events.
- Before 1837 there is a decision **"Disable From Principalities to Kingdom"**. Do not take it if you want the events.
- Research & Population add-on: its decisions are offered only before 1 January 1837, and nothing happens until you take one.

## Troubleshooting

| What you see | Cause and fix |
|---|---|
| No "is loaded" popup and no events | The mod is not ticked (Step 3), or is in the wrong folder (Step 1). |
| Console `event 880020001 WAL` says "no event with that id" | Same as above: the game did not load the files. |
| The mod is missing from the launcher list | The `.mod` file is not directly in `mod\`. Windows "Extract All" adds an extra folder named after the zip; move the two items up out of it. Also turn on "File name extensions" in Explorer and check that the file is not called `...mod.txt`. |
| The repository's `HPM\` folder was copied into `mod\` | That puts the files inside the base mod's own `mod\HPM\` folder. Copy only the two items from inside it, or use the release zip. |
| Raw text like `EVTNAME880020001` | The `localisation` folder is missing from `mod\HPM_RomanianChronicle\`. Copy the whole folder again. |
| The launcher shows "HPM - Romanian Chronicle 1836-1936" | That is an old version. Delete it and install the release (Step 2). |
| Your base mod's name differs | Open `mod\HPM.mod`; the first line should be `name = "Historical Project Mod 0.4.6"` (for GFM, `name = "Greater Flavor Mod"`). If yours differs, put that exact name inside `dependencies = { "..." }` in `HPM_RomanianChronicle.mod`. |
| Crash or other errors | Send `Documents\Paradox Interactive\Victoria II\logs\error.log` and a screenshot of your `mod\` folder and of the launcher. |

**Console test:** press `~` in game and type `event 880020001 WAL` (or `event 880025002 MOL`). The event should pop up.

**Multiplayer:** every player needs the same files and the same mods ticked, or the checksums will not match.

## Uninstall
Delete `HPM_RomanianChronicle.mod`, the `HPM_RomanianChronicle` folder and, if installed, the `RomanianChronicle_RP_HPM` files from `mod\`. The GFM files use the same names with `GFM`.
