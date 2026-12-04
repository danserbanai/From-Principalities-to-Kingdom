# Installing the Romanian Chronicle (step by step)

The console answer "no event with that id" means the game did not load the submod. Follow these steps exactly.

## 1. Find the right mod folder
Victoria 2 reads mods from the **game install folder**, not from Documents.
- Steam: right-click Victoria 2 in the library > Manage > Browse local files. That opens e.g.
  `C:\Program Files (x86)\Steam\steamapps\common\Victoria 2\`. The mod folder is `...\Victoria 2\mod\`.
- GOG / other: the folder that holds `v2game.exe`, then `mod\`.
- `Documents\Paradox Interactive\Victoria II\` is only for saves, logs and caches. Mods placed there are ignored.

You are in the right place if `mod\` already holds `HPM.mod` and the `HPM` folder.

## 2. Put the files there
Open `RomanianChronicle_HPM_phase6.zip` (or copy from the repo's `HPM/` folder). It holds two items:
- `HPM_RomanianChronicle.mod`
- the folder `HPM_RomanianChronicle`

Drag **both items** straight into `mod\`. Afterwards `mod\` must look like this:
```
mod\HPM.mod
mod\HPM\...
mod\HPM_RomanianChronicle.mod
mod\HPM_RomanianChronicle\events\rtl_Chronicle.txt   (and the other files)
```
Common mistakes:
- Windows "Extract All" creates `mod\RomanianChronicle_HPM_phase6\HPM_RomanianChronicle...`, one level too deep.
- Copying the repo's `HPM` folder itself into `mod\` puts the files inside the base mod's own `mod\HPM\` folder.
- A `.mod` file saved as `HPM_RomanianChronicle.mod.txt` (turn on "File name extensions" in Explorer to see it).

## 3. Check the base mod's name
Open `mod\HPM.mod` in Notepad. The first line must read `name = "Historical Project Mod 0.4.6"`.
If it says anything else, open `mod\HPM_RomanianChronicle.mod` and change the text inside `dependencies = { "..." }`
to the exact same name.

## 4. Launch
Start the launcher (`victoria2.exe`), open the mod list and tick **both** "Historical Project Mod 0.4.6" and
"HPM - Romanian Chronicle 1836-1936". If the tick doesn't stay, click it again (known launcher quirk). Start a **new game**.

## 5. Confirm
- In the first days of 1836 a popup "Romanian Chronicle is loaded" appears.
- Or press `~` and type `event 880020001 WAL`: the 1836 chronicle event should appear.
If neither works, send `Documents\Paradox Interactive\Victoria II\logs\error.log` and a screenshot of your `mod\` folder.
