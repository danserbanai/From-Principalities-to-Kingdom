# From Principalities to Kingdom: Research & Population add-on, an optional role-play boost (design notes)

Presentation (Dan, 4 Dec 2026): the add-on is an optional boost for role players who want an easier run, **not a cheat pack**. All player-facing text says so. Internal names (`rtl_ck_` flags, `rtl_Cheats.txt`, this file name) are unchanged.

**Base correction (4 Dec 2026):** the GFM build was first made from the old chaotea/vic2-GFM (Dec 2022). It is now rebuilt from current GFM, Historical-Expansion-Mod/Greater-Flavor-Mod at 9a35e18 (3 Dec 2026), whose `triggered_modifiers.txt` adds e.g. `south_american_player`, `liberian_ai` and `the_statue_of_liberty` that the old copy would have removed. Current GFM has **no URP tag** (WAL+MOL become ROM directly), so the GFM build checks WAL, MOL and ROM only; older notes below that mention URP refer to the old GFM. The GFM loc file is now `0000000_rtl_ck.csv` (current GFM's lowest is `000000_*`). The HPM build was re-checked against arkhometha master 09afcba, still the latest.

Status: **built and pushed, 4 Dec 2026.** This file started as the research and design note; it is now updated to match what was shipped. The builds are `addons/research-population-pack/{HPM,GFM}/` in the HPM-RomanianFlavour repo (zips in `cheats-pack/` here). Both pass the quality gate with 0 blockers and 0 majors. Nothing has been tested in game.

**What was built, in short:** nine `rtl_ck_*` triggered modifiers (research, population and assimilation, three tiers each) appended to a full copy of each base's `common/triggered_modifiers.txt`; the decisions "Romania Boost: Light / Medium / Strong", "Human Romania Only", "AI Romania Only", "Add Faster Assimilation" (off by default) and "Turn Off"; human players only, before 1837 (Turn Off at any time). Three confirmation popups (events 880030001-880030003, one per tier, no effects). No literacy grant. Each build ships README.txt (with "How to confirm it works"), INSTALL.txt (with a load check), CHANGED_FILES.md and QUALITY_GATE.txt.

Original research scope (4 Dec 2026): Scope is what Dan asked for: research buffs and population buffs for Romania (WAL, MOL, ROM, plus URP in GFM), nothing military. Mobilisation was in the brief, but it is a military buff, so it is left out.

What was checked:

- The Vic2 wiki pages *List of modifiers* and *List of effects*, read today.
- HPM, current `master` of arkhometha/Historical-Project-Mod: `common/event_modifiers.txt`, `static_modifiers.txt`, `triggered_modifiers.txt`, `technology.txt`, `nationalvalues.txt`, `issues.txt`, `defines.lua`, `inventions/`, `decisions/` (Setup, Crimean War, Balkans, NV_Changes), `events/`, `localisation/`, and the WAL, MOL and ROM history files.
- GFM, current `master` of chaotea/vic2-GFM: the same common files, `decisions/000_options.txt`, `common/on_actions.txt`, `events/`, `decisions/`, and the WAL, MOL, ROM and URP history files.
- The existing plan in this folder, which supplied the `rtl_` flag and id conventions.

---

## 1. Recommendation in one paragraph

Ship the buffs as a **separate optional overlay**, "Romanian Chronicle - Research & Population Pack", with one build for HPM and one for GFM. It overrides a single base file, `common/triggered_modifiers.txt`, and appends nine `rtl_ck_*` triggered modifiers to it. Each modifier switches itself on or off every month from global flags that a few **human-only decisions** set. There is a tier decision (Light, Medium, Strong), a scope decision (Romania whoever plays it, only when a human plays it, or only when the AI plays it), an optional assimilation toggle, and an off switch. Because the trigger is evaluated monthly and lists all four tags, union and tag changes (WAL+MOL becoming ROM, URP becoming ROM) need no extra script. The Chronicle itself stays unchanged, and a player who doesn't install the pack gets no change at all.

---

## 2. What the engine offers

### 2.1 Modifier keys (verified on the wiki and in the base files)

| Purpose | Key | Scope | Verified use in the bases | Note |
|---|---|---|---|---|
| Flat research | `research_points` | country | `fukoku_kyohei` = 1, static `great_power` = 1.5, `civ_nation` = 1 | Points per day. It is strong for a small country: +1/day is the same flat bonus a Great Power gets. |
| Research % | `research_points_modifier` | country | `educational_reform` 0.10, `dar_al_funun` 0.20, difficulty `very_easy_player` 0.5 | Applied after the flat sources. |
| Education | `education_efficiency_modifier` | country | `reading` 0.05, `philantropic_work` 0.10, triggered `educational_spen` 0.3 | Literacy grows faster. Literacy drives research through the static `average_literacy` (research_points = 4, scaled by literacy). |
| Literacy and consciousness | `literacy_con_impact` | country | `reading` 0.1, `nv_autocracy` -0.25 | **Not a buff.** It makes literacy raise consciousness more. Leave it out. |
| Pop growth | `global_population_growth` | country | health-care triggered modifiers +0.001 to +0.004; `global_baby_boom` +0.008 (HPM) or +0.006 (GFM) | These are the units to calibrate against. Good health care, fully funded, is +0.004. |
| Pop growth | `population_growth` | province | `government_sanitarium` 0.001, `baby_boom` 0.005 | Needs `add_province_modifier` on each province. |
| Pop growth | `pop_growth` | invention-only | HPM `inventions/industry_inventions.txt` (0.0001 to 0.0002) | Don't use it in event or triggered modifiers. |
| Immigration | `global_immigrant_attract` | country | `small_immigration_boom` 1.0, `great_power` 0.2 | 1.0 = +100% attractiveness. |
| Emigration | `immigrant_push` | province | potato blight 0.5 | It *increases* emigration. Don't use it. |
| Assimilation | `global_assimilation_rate` | country | `the_statue_of_liberty` 0.5, `divided_society` -1.0 | Makes minorities in Romanian provinces become Romanian faster. See 6.4. |

### 2.2 One-off effects (no new modifier needed)

| Effect | Scope | Syntax | Use for the pack |
|---|---|---|---|
| Research points | country | `research_points = 500` | Grants points to the current project. A flat amount is worth far more in 1836 than in 1900. |
| Years of research | country | `years_of_research = 0.5` | Used by HPM itself (`events/Revolution_Event.txt`, event 800149). It scales with the country's own research rate, so it suits a "catch-up" grant better. |
| Free technology | country | `activate_technology = <tech>` | The most blatant cheat. It skips prerequisites. It's listed here for completeness, but it isn't recommended. |
| Tech school | country | `tech_school = culture_tech_school` | HPM schools give ±5 to 15% per category. It's a side-grade, not a buff. |
| Literacy | pop | `any_pop = { limit = { has_pop_culture = romanian } literacy = 0.05 }` | +5 points of literacy. WAL and MOL start at **4%**, ROM at 21% (both bases), so this has a large effect early. |
| Pop size | pop | `reduce_pop = 1.05` | Per the wiki, a value above 1 grows the pop. It's an instant +5%, but it looks arbitrary in play. |
| Life rating | province | `life_rating = 2` | It raises growth and attractiveness permanently, and stays with the province if it's lost. |
| Assimilation | province | `assimilate = yes` | Converts every pop in the province at once. Too blunt, and sensitive. Don't use it. |
| Reforms | country | `social_reform = low_health_care` | It's real (+0.002 growth once funded), but it costs money and changes politics. Not a clean buff. |

### 2.3 Ways to deliver a lasting buff

| Mechanism | File | Override needed? | Behaviour |
|---|---|---|---|
| Triggered modifier | `common/triggered_modifiers.txt` | Yes: the single file, copied from the base (HPM 12.6 KB, GFM 31.7 KB) | "Checked for each country once a month and then applied" (the file's own header). It turns itself off when the trigger fails. HPM already uses `ai = yes` and `ai = no` inside these triggers. |
| Event modifier | `common/event_modifiers.txt` | Yes: the single file (HPM 47 KB, GFM 92 KB) | Added with `add_country_modifier`. The wiki notes that it "won't replace or extend an already existing modifier". It must be removed by script, and can be lost when a country is inherited. |
| Reuse a base modifier | none | No | The name and strength are fixed, and base events may add or remove the same name (see 3.3). |
| On-actions | `common/on_actions.txt` | Yes: single file | GFM's yearly and quarterly pulses are mostly commented out. There's no reason to touch it. |

Vic2 replaces these registry files whole; it never merges them. Any new modifier name therefore means shipping a full copy of the base file, which is a different file for HPM and GFM.

---

## 3. Base-mod facts that shape the design

### 3.1 Romania at start (identical in HPM and GFM)

- WAL and MOL: literacy 0.04, `nv_autocracy`, `school_reforms = no_schools`. Capitals: WAL 664; MOL 670 in GFM.
- ROM: literacy 0.21, same national value and schools, capital 664. GFM's URP history file matches ROM.
- Union in HPM: `decisions/Crimean War.txt` uses `inherit = MOL` (or WAL) and then `change_tag = ROM`. In GFM the Crimean War decisions also `change_tag = ROM`, and `decisions/Balkans.txt` turns URP into ROM. The inherited principality disappears together with its modifiers, which favours triggered modifiers over added ones.

### 3.2 What a buff stacks with

- Difficulty static modifiers (both bases): `very_easy_player` +50% research, `easy_player` +25%, `hard_ai` +50%, `very_hard_ai` +100%. The pack stacks on top of these. Tell players so in the README.
- The Chronicle's own timed modifiers: `educational_reform` (+10% research) and `reading` (+5% education). New `rtl_ck_*` names stack with them without interfering.
- HPM's health-care triggered modifiers, worth +0.001 to +0.004 growth once funded.

### 3.3 Existing modifiers you could reuse (Alternative A)

| Modifier | HPM | GFM | Shown in game as | Problem |
|---|---|---|---|---|
| `dar_al_funun` | +20% research | same | The Tehran college | The name is wrong for Romania. |
| `educational_reform` | +10% research, +0.01 consciousness | same | Educational reform | The Chronicle already uses it as a timed modifier. Base scripts remove it: 8 places in HPM (Revolution_Event, China, Colonies, SWI and others) and 9 in GFM. |
| `philantropic_work` | +10% education, +0.05 consciousness | same | Philanthropic Work | Consciousness side effect. |
| `reading` | +5% education, +0.1 literacy-consciousness | same | Reading | The Chronicle already uses it. |
| `global_baby_boom` | +0.008 growth | **+0.006** | "Baby Boom" | The bases differ, and it's very strong if permanent. |
| `global_baby_boom_small` | does not exist | +0.002 | | GFM only. |
| `small_immigration_boom` | +100% immigration attraction | same | "Immigration Boom" | Used by South American and English events. |
| `total_reform` | +75% education + military | **+25%** + military | | The bases differ and it has military side effects. Don't use it. |

### 3.4 Options, flags and ids

- Base game options: HPM `decisions/Setup.txt` and GFM `decisions/000_options.txt`. Both gate options with `ai = no`, `has_country_flag = country_looking_through_options` and `NOT = { year = 1837 }`. GFM also hides some options when `has_global_flag = you_are_playing_mp` is set.
- The Chronicle's opt-out `rtl_disable_chronicle` (in `decisions/rtl_Options.txt`) uses the same `ai = no` before-1837 pattern and sets the global `rtl_chronicle_disabled`.
- **Free id block:** 880029000-880029999 has no hits in HPM or GFM `events/`. (GFM's nearest is 888880100.) The Chronicle uses 880020000-880024028, and the plan reserves 880025001-880028xxx. ~~Use **880029001-880029099** for the pack.~~ **Superseded:** the Chronicle's owner-side events now use 880029001-880029224, and the pack ships no events, so it needs no id block.
- Side finding for the main plan (11.2, "still open"): GFM's `GreatWar_Events.txt` and `CBsAndCores.txt` also use the country flag `in_great_war`, so the HPM-style gate can be used in GFM too.

---

## 4. Recommended design

### 4.1 Packaging

```
mod/RomanianChronicle_RP/               (HPM build)
  common/triggered_modifiers.txt        full copy of HPM's file + rtl_ck_* blocks appended at the end
  decisions/rtl_Cheats.txt
  localisation/000_rtl_ck.csv           (GFM build: 00000_rtl_ck.csv)
  README.txt, INSTALL.txt, CHANGED_FILES.md, QUALITY_GATE.txt
RomanianChronicle_RP.mod
  name = "Romanian Chronicle - Research & Population Pack"
  path = "mod/RomanianChronicle_RP"
  dependencies = { "<base name>" }        (as built: base only, the pack works with or without the Chronicle)
```

- Two builds, because the overridden file differs (HPM 12.6 KB, GFM 31.7 KB, and 1,219 diff lines between them). Never port the override from one base to the other.
- Both bases are effectively frozen (HPM's last release is 0.4.6.3 from 2020; GFM's last commit is from Dec 2022), so the risk of the override going stale is low.
- Add the new blocks at the **end** of the copied file, so a future rebase is a plain append.
- No `user_dir`. The pack shares the base's saves.
- Why not put this inside the Chronicle: the override would then be forced on every Chronicle player, and the Chronicle's promise of "no base file overridden" would break.

### 4.2 Flags (global, `rtl_ck_` prefix)

| Flag | Meaning |
|---|---|
| `rtl_ck_t1`, `rtl_ck_t2`, `rtl_ck_t3` | Tier. Exactly one is set while the pack is on. |
| `rtl_ck_human_only` | Buff only when a human plays the Romanian tag. |
| `rtl_ck_ai_only` | Buff only when the AI plays it ("make AI Romania stronger"). |
| (neither of the two above) | Buff Romania whoever plays it. |
| `rtl_ck_assim` | Separate opt-in for the assimilation part. |
| `rtl_ck_dec_<name>` | Repeat guards for one-off decisions, following the Chronicle's `rtl_dec_<name>` pattern. |

Turning the pack off is the decision that clears the tier flags (`clr_global_flag`). It's the only place where the Chronicle's "never cleared" convention is broken on purpose, and it's safe here because no event reads these flags as history.

The pack ignores `rtl_chronicle_disabled`, so a player can disable the events and still keep the buffs.

### 4.3 Triggered modifiers (appended to the copied file)

HPM build:

```
rtl_ck_research_t2 = {
    trigger = {
        has_global_flag = rtl_ck_t2          # cheapest test first: false for everyone in normal games
        OR = { tag = WAL tag = MOL tag = ROM }   # GFM build: add tag = URP
        OR = {
            AND = { NOT = { has_global_flag = rtl_ck_human_only } NOT = { has_global_flag = rtl_ck_ai_only } }
            AND = { has_global_flag = rtl_ck_human_only ai = no }
            AND = { has_global_flag = rtl_ck_ai_only ai = yes }
        }
    }
    research_points = 0.5
    research_points_modifier = 0.25
    education_efficiency_modifier = 0.25
    icon = 5
}
```

The same block is written for `rtl_ck_research_t1` and `_t3`, and for `rtl_ck_population_t1`, `_t2` and `_t3` (icon 19, the health-care icon HPM uses). Assimilation gets `rtl_ck_assim_t1`, `_t2` and `_t3`, with `has_global_flag = rtl_ck_assim` added to each trigger. That makes nine blocks in total, or six without assimilation.

Leave `URP` out of the HPM file, because a tag that doesn't exist in the base is at best a line in `error.log`.

### 4.4 Suggested tier values

| | Light (t1) | Medium (t2) | Strong (t3) | What it compares to in the base |
|---|---|---|---|---|
| `research_points` (per day) | 0 | +0.5 | ~~+1.5~~ **+3.5** | `civ_nation` +1, `great_power` +1.5. **Strong set 4 Dec 2026 by Dan** to the original +1.5 plus 2, after his test (old Strong gave Wallachia 3.83 a day in total). About 1.2 / 1.9 / 6.8 a day in total for Wallachia in 1836. |
| `research_points_modifier` | +10% | +25% | +50% | `easy_player` +25%, `very_easy_player` +50% |
| `education_efficiency_modifier` | +10% | +25% | +50% | `educational_spen` (AI) +30% |
| `global_population_growth` | +0.001 | +0.002 | +0.004 | Funded health care: trinket +0.001, low +0.002, good +0.004 |
| `global_immigrant_attract` | +25% | +50% | +100% | `small_immigration_boom` +100% |
| `global_assimilation_rate` (opt-in) | +25% | +50% | +100% | `the_statue_of_liberty` +50% |

Strong roughly doubles Romania's research in the 1830s-1850s, because the flat points matter most while literacy is 4%. Medium is the tier that will feel like a "noticeable but fair" boost.

### 4.5 Decisions (`decisions/rtl_Cheats.txt`)

- `rtl_ck_enable_t1`, `_t2`, `_t3`. Potential: `ai = no`, `NOT = { year = 1837 }`, no tier flag set yet. Effect: set the tier flag. **Every human player sees them**, whatever their tag, so a player as Austria or Russia can also choose to strengthen AI Romania. That's why the scope decisions exist.
- `rtl_ck_scope_human` and `rtl_ck_scope_ai`: same potential plus a tier flag set. The default with neither is "always".
- `rtl_ck_enable_assimilation`: same window.
- `rtl_ck_disable`: available at any time to a human, while any tier flag is set. It clears all `rtl_ck_*` flags.
- All of them use `ai_will_do = { factor = 0 }` and `picture = starting_options` (a picture that exists in both bases' option decisions; check it in phase 0).
- Optional, matching HPM: also require `has_country_flag = country_looking_through_options`. **Not done:** the built decisions appear in the normal decision list, like the Chronicle's own opt-out.

### 4.6 Optional one-off event (not built)

"Schools for the principalities" fires once when a tier is enabled. It gives Romanian pops of WAL, MOL or ROM `literacy = 0.02` / `0.04` / `0.08` (by tier), and nothing else. It gives the early game an immediate push, while the lasting effects stay with the triggered modifiers. It isn't needed if Dan prefers purely ongoing buffs. **Not built:** it would be permanent and "Turn Off" could not undo it, and the 880029xxx ids now belong to the Chronicle.

### 4.7 Localisation

`000_rtl_ck.csv` (HPM) or `00000_rtl_ck.csv` (GFM). It holds the decision `_title` and `_desc` keys and one name and description per modifier, for example `rtl_ck_research_t2;Romania Boost: Research (Medium)`. **Correction:** triggered modifiers are not shown as icons in the Politics screen or in any country modifier list (unlike event modifiers), so these names are rarely seen in game. The README therefore explains how to confirm the bonus from the research points in the Technology screen, at the next monthly check. Encoding is cp1252 without BOM, in the same 14-column layout.

### 4.8 Testing

- Observer run at each tier. Compare Romania's research and population with a run without the pack, at 1846, 1866 and 1886.
- Tag changes: WAL+MOL union (HPM), URP→ROM (GFM), and a game where they never unite. The modifier should appear on the new tag within a month.
- Player→AI switch with `tag` in each scope mode. The modifier should drop within a month when the scope no longer matches.
- Run the `vic2-mod-quality-gate` on each build. It should report one OVR file only, matching its own base.

---

## 5. Alternatives

**A. No overrides: reuse base modifiers, inside the Chronicle.** One decision adds `dar_al_funun` (+20% research), `philantropic_work` (+10% education), `small_immigration_boom` and a population modifier with `duration = -1`, plus a yearly maintenance event that re-adds them after a union. It needs one build and no override. However, the names are wrong for Romania, the strengths are fixed and differ between bases (`global_baby_boom` 0.008 against 0.006), base scripts remove `educational_reform`, and it costs a maintenance event. Choose it only if "no base file touched" matters more than anything else.

**B. Override `event_modifiers.txt` instead.** It uses custom `rtl_ck_*` modifiers added with `add_country_modifier` and `duration = -1`. It works, but the file to rebase is larger (GFM 92 KB), and it needs removal script, a re-add event after the union, and an AI/player switch event. Triggered modifiers do all of that for free.

**C. One-off grants only (no override).** Repeatable decisions with cooldown flags, for example every 5 years: `years_of_research = 0.25`, `literacy = 0.03` for Romanian pops, and `reduce_pop = 1.03` on Romanian pops in owned core provinces. It needs no new modifiers and can live inside the Chronicle. However, the player has to click, the AI needs `ai_will_do` tuning, and `life_rating` or pop changes are permanent and province-bound.

**D. Do nothing new: tell players to use the difficulty setting.** `very_easy_player` already gives +50% research, but it affects any tag the player chooses and doesn't touch population. Mention it in the README either way.

**E. Hybrid:** the recommended overlay plus the event from 4.6, or plus a small set of Alternative C decisions for players who want a hands-on version.

---

## 6. Balance and conflict notes

1. **Literacy is the real lever.** At 4% literacy, education efficiency and a one-off literacy grant do more for research than any percentage modifier. Watch for a very fast climb to 50%+ at Strong.
2. **Population growth compounds.** At +0.004 (Strong), Romania gains roughly as much as from fully funded good health care for the whole game. In 100 years that's a large population difference. Strong's decision text says plainly that it makes for a much easier game.
3. **Immigration in the Balkans is weak anyway.** HPM's static `great_power` gives only +20%. The immigration line matters mostly after a union and in peacetime. The `great_war` modifier cuts immigration by -0.5 to -1.0 during the war.
4. **Assimilation is sensitive.** In Transylvania, Bukovina and Bessarabia it converts Hungarian, German, Jewish, Ukrainian and Russian pops. Given the plan's neutral wording rules (4.4, 11.1), keep it a separate, off-by-default opt-in with plain wording ("faster assimilation of minorities").
5. **Multiplayer:** the flags are global and the pack changes the checksum. Every player must load it, and any human can enable it. GFM hides some options in MP (`you_are_playing_mp`). Consider adding `NOT = { has_global_flag = you_are_playing_mp }` to the GFM enable decisions, or leaving that to the host.
6. **Save compatibility:** triggered modifiers load into an existing save and start working within a month. The enable decisions, however, only show before 1837. If Dan wants mid-game enabling, drop the year gate. The plan's convention points to keeping the gate, but this is an open question.

---

## 7. Questions for Dan (settled)

All settled on 4 Dec 2026, when Dan approved the build ("Go for cheats") with the recommended design:

1. Separate overlay with one base-file override: **yes**.
2. Tier values: **the values in 4.4**, with the middle tier named Medium.
3. Scope: **a choice** (whoever plays Romania by default, human-only or AI-only by decision).
4. Assimilation: **included, as a separate opt-in, off by default**.
5. Enabling window: **before 1837 only**; "Turn Off" works at any time.
6. One-off literacy event: **not added** (see 4.6).

Still open: a visible icon in the Politics screen would need an `event_modifiers.txt` override as well; offered to Dan, not built.

---

## Sources

- Vic2 wiki, List of modifiers: https://vic2.paradoxwikis.com/List_of_modifiers
- Vic2 wiki, List of effects: https://vic2.paradoxwikis.com/List_of_effects
- HPM repository (master): https://github.com/arkhometha/Historical-Project-Mod
- GFM repository (master): https://github.com/chaotea/vic2-GFM
- Modding hub: https://jmanthunder.github.io/Victoria-2-Modding-Tools-and-Guides
