# Victoria 2 modding pitfalls: review for From Principalities to Kingdom

Review date: 8 December 2026. Covers v1.1.0.

## Summary

From Principalities to Kingdom already avoids most of the classic Victoria 2 modding traps: it is a purely additive submod, its text is plain ASCII, every event checks its tag first and fires only once, and every flag it reads is also set. The biggest remaining risk is that nothing has been played in game yet, so event timing, AI choices and the war branches are only checked on paper.

Three smaller issues stand out from a scan of the GFM build (527 events, 12 decisions):

- **68 events are still gated only by date** ("none (date only)" in the v1.1.0 gate table). Most are harmless flavour, but they are where anachronism can still creep in.
- **About 20 events change a hard-coded province without checking that Romania owns it.** If Bucharest, Iasi or Cluj belong to someone else at that moment, the modifier lands on the other country's province.
- **Updating mid-campaign changes the checksum** and can shift how existing saves behave. This is expected, but players are not told.

## Pitfalls at a glance

Sorted with the open and partly handled items first.

| Pitfall | Why it bites | This mod | Status | Next step |
| --- | --- | --- | --- | --- |
| No in-game testing | Static checks cannot see timing, AI picks, popup text or war outcomes | Nothing played yet; release notes say so | Open | Run the test plan in Next steps |
| Date-only gates (anachronism) | Events fire on the calendar even when the game has gone another way | 68 events still test only the date, mostly flavour | Partly handled | Add one game test to each Context or news event in that list |
| Province effects on foreign land | A hard-coded province id hits whoever owns it, not Romania | About 20 events add modifiers to Bucharest, Iasi, Cluj, Budapest and others without an ownership check | Open | Use `random_owned = { limit = { province_id = N } ... }` or add `owns = N` to the trigger |
| AI behaviour | AI picks options by `ai_chance` and decisions by `ai_will_do`; cores and casus belli can start wars | Weights favour the historical option; owner-side events touch AI Austria, Hungary, Russia | Partly handled | Watch two observer runs to 1920 |
| Save compatibility | Renumbered events or renamed flags break running campaigns; any change alters the checksum | Ids and flags kept stable since v1.0.0 | Partly handled | Say in release notes whether an update is safe mid-campaign |
| Base-mod drift | A GFM or HPM update can rename tags, provinces, modifiers, pictures or its own flags | Extra checks pass against the bases used at build time | Partly handled | Re-run the extra checks on every new GFM release |
| Event pacing | Too many popups in one year feels like spam | 7 or fewer per year, about 10 in 1918 | Partly handled | Check 1848 and 1918 in a test run |
| File encoding | The game reads Windows-1252; UTF-8 or a BOM garbles text or breaks parsing | All event and localisation files are plain ASCII | Handled | Keep ASCII; Romanian s and t with comma are not in Windows-1252 |
| Braces and syntax | One missing brace silently drops the rest of a file | Quality gate checks braces on every build | Handled | None |
| Trigger cost (MTTH polling) | Every MTTH event is checked for every country, so slow triggers cause lag | 507 polled events, each starting with a tag test | Handled | Keep the tag test first |
| Flag hygiene | Flags read but never set leave events dead; typos fail silently | 75 semantic flags, all set and read; earlier phases had gaps that were fixed | Handled | Keep the flag check in the gate |
| Event id collisions | A reused id overwrites another mod's event without warning | All ids in the 880 million range, checked by the gate | Handled | None |
| Overwriting base files | Replacing a base file drops base content and breaks on base updates | Purely additive; no `replace_path`; GFM's own Romania events untouched | Handled | None |
| Localisation | Missing keys show raw text; duplicate keys depend on load order | Unique `rtl_` keys, correct column count | Handled | None |
| Missing assets | Pictures, modifiers or CB types not in the base fail silently | Extra checks cover pictures, modifiers, reforms, CB types | Handled | None |
| Install mistakes | Wrong folder or a `.mod` dependency name that does not match exactly | INSTALL.md covers both, plus a load-check popup | Handled | None |

## Notes by area

### Testing

Static checks are the mod's strongest point and its blind spot. The quality gate catches syntax, ids, flags and missing assets, but Victoria 2 reports almost nothing at runtime: a trigger that can never be true just never fires, and a wrong-scope effect often does nothing without an error. Console `event <id> ROM` tests text and effects, not whether the trigger ever becomes true. Only a played or observed campaign shows timing, pacing and AI choices.

### Railroading and anachronism

v1.1.0 fixed the main complaint: Context and Milestone events now need a game situation (vassal status, Treaty of Paris, parliament, a war, ownership of a city). What is left are 68 events with "none (date only)" in the gate table. Most are cultural flavour, such as a poet's birth or a new school, and those are fine on a date. The ones worth a second look are news or political items whose story assumes a world state, for example "Peasants Refuse the Corvee" (1847) and "The Rural Law" (1864, also a decision). A good rule: if the text names a political outcome, gate it on that outcome; if it names a person or a building, the date is enough.

### Scope errors and province effects

In Victoria 2, `664 = { ... }` acts on province 664 whoever owns it. About 20 events add modifiers such as `war_torn` or `rebuilding_city` to Bucharest (664), Iasi (670), Cluj (654), Budapest (641) and others, and their triggers check the tag but not ownership. In a game where Romania lost Iasi or never took Cluj, the modifier lands on a foreign province. Examples: 880025054, 880025215, 880028002, 880025009. Cores and casus belli on Bessarabia (676-678) are meant to target foreign land, so those are correct. The fix is small:

```
random_owned = { limit = { province_id = 664 } add_province_modifier = { name = war_torn duration = 1825 } }
```

`random_owned` only looks at provinces the country owns, so the effect is skipped when Romania does not hold the city. Event 880025077 already uses this pattern. Adding `owns = 664` to the trigger also works, but then the whole event waits for ownership.

### Trigger cost and MTTH

Every event without `is_triggered_only` is polled for every country, so 507 polled events across 200-plus countries add up. The mod handles this the right way: the first line of each trigger is a tag test, which fails at once for every other country, and `fire_only_once` stops checks after firing. Keep this order in any new event, and avoid `any_country` or `any_owned_province` scans near the top of a trigger.

### Flags

The mod uses about 1,480 global flags (a done flag plus one per chosen option for each event), all prefixed `rtl_`. Earlier phases had flags read but never set (11 in phase 1, 2 in phase 4); phase 6 and the current build have none. Global flags are the right choice here, because Wallachia, Moldavia and Romania share one story and the tag changes at union.

### Compatibility with GFM and HPM

The mod adds files and replaces none, which is the safest pattern. The GFM build skips moments GFM already covers (Islaz, Cuza's reforms, 1866) through its compat event file. The ongoing risk is base updates: GFM releases are irregular, and a release can rename a modifier, picture or province, or add its own Romanian event. Re-run the extra checks against each new GFM release before telling players it works.

### Save compatibility

The game stores fired events and flags in the save. Keeping ids and flag names unchanged since v1.0.0 means a v1.0 save keeps its history under v1.1. Two cautions: a changed trigger can make an event fire that never could before, or never fire again; and any changed file changes the checksum, so multiplayer players must all update together. INSTALL.md says a new game is best; it does not say whether updating mid-campaign is safe.

### Localisation

Keys are unique and prefixed, and every line has the right number of columns. Plain ASCII avoids the encoding trap: the game reads Windows-1252, which has no comma-below s or t, so Romanian names lose their diacritics either way. Missing keys show as raw text such as `EVTNAME880020001`, which the install guide already explains.

### AI behaviour

AI Romania takes the historical option most of the time (75 / 25 weights), which keeps an AI-run Romania close to history. Three things need watching in play: the casus belli and cores (Bulgaria 1900, Transylvania, Bessarabia) may pull AI Romania into wars at odd moments; the Bessarabia transfer depends on Russian war exhaustion; and owner-side events change AI Austria, Hungary and Russia, which affects every player, not just Romania.

### Memory and stability

GFM is heavy and the game is 32-bit, so its community advice is to enable Large Address Aware. This mod adds only text, so it does not change memory use in a way that matters.

## Next steps

In order of value for v1.1.x:

- [ ] Play or observe one campaign as Wallachia to about 1880 and note every event that fires early, late or not at all.
- [ ] Run two observer games (AI Romania) to 1920 on GFM and HPM, checking wars started by the mod's casus belli, the Bessarabia transfer and the Great War branches.
- [ ] Guard the roughly 20 province effects on Bucharest, Iasi, Cluj, Budapest and others with an ownership check.
- [ ] Go through the 68 date-only events and add a game test to any that names a political outcome.
- [ ] Add a province-ownership check to the quality gate, so new events cannot reintroduce the foreign-province problem.
- [ ] Add one line to each release note on whether the update is safe for a running campaign.
- [ ] Re-run the extra checks against each new GFM release before announcing support.

## Sources

Victoria 2 community documentation is old and thin; most current knowledge lives on the Victoria 2 Modding Discord. Mod-specific figures come from a scan of the GFM build in this repository and from BUILD_NOTES.md, the phase quality gates and the v1.1.0 event gate table.

- [Victoria 2 Modding Tools and Guides](https://jmanthunder.github.io/Victoria-2-Modding-Tools-and-Guides): Windows-1252 encoding, validators, event best practice
- [Vic2 wiki: Event modding](https://vic2.paradoxwikis.com/Event_modding): MTTH, `is_triggered_only`, flags
- [Vic2 wiki: List of effects](https://vic2.paradoxwikis.com/List_of_effects): effect quirks such as `province_event`, `treasury` overflow, `release_vassal`
- [GFM troubleshooting tips (ModDB)](https://www.moddb.com/mods/gfm/tutorials/troubleshooting-tips): memory, Large Address Aware, clean installs
- [GFM downloads (ModDB)](https://www.moddb.com/mods/gfm/downloads): irregular release cadence
