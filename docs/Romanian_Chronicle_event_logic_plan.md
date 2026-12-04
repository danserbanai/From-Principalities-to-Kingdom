# Romanian Chronicle 1836-1936: logic plan for the event expansion

Status: planning document only. No mod code has been written. It covers the 281 proposed rows (ids 880025001-880025281, as in column A of `Romanian_Chronicle_event_expansion_table.xlsx`) and how they should connect to the 207 existing events, the 7 chains, the 12 decisions and the main Victoria 2 game paths, for both the HPM 0.4.6 and the GFM version of the submod.

What was checked for this plan:

- Both shipped packages were read file by file (events, decisions, localisation names, README, TIMELINE). Every flag name, id range and trigger pattern quoted below was taken from those files.
- The two packages were compared with `diff`. The only differences are the URP tag (GFM) and the localisation file prefix (see 1.6).
- The base mods themselves (HPM 0.4.6 and GFM) were **not** available in this session. Anything about their tags (Austria, Hungary, Austria-Hungary, Russia, USSR, Bulgaria, Serbia, Greece, Poland) and their province ids, apart from province 674 which the existing decisions use, is a guess and is marked as unverified.

Short legend used throughout:

- "yearly X" means the existing chronicle event of year X (id 880020000 + X - 1835).
- `rtl_nx_NNN` means a flag of new row 880025NNN (see 2.3).
- Path letters A-G refer to section 3. Class codes (P, R, RM, D, N, W, O, C, PRE, M, S) refer to section 2.4.
- `P_CLUJ`, `P_CHISINAU` and similar are placeholders for province ids that must be looked up in each base mod (section 1.6).

**Read sections 11 and 10 first.** Section 11 records Dan's decisions of 4 Dec 2026 and the Great War design; section 10 is an independent review. Both override earlier sections where they differ (11 wins over 10).

Contents: 1. Existing architecture | 2. Conventions for new events | 3. Game paths A-G | 4. Thematic sub-chains | 5. Flag dictionary | 6. Conflicts, loops and pitfalls | 7. Dependency maps (Mermaid) | 8. Build order and tests | 9. Open questions | 10. Independent review corrections | 11. Dan's decisions and the Great War design | Appendix A. All 281 rows

---

## 1. The existing architecture, as implemented

### 1.1 Files and id ranges

| File | Ids | Count | How it fires |
|---|---|---|---|
| events/rtl_Chronicle.txt | 880020001-880020101 | 101 | `year = Y`, `NOT = { year = Y+5 }`, `NOT = { has_global_flag = rtl_Y_done }`, MTTH 4 months, `fire_only_once = yes` |
| events/rtl_Disunited.txt | 880021056-880021189 (id = 880021000 + (Y-1835)*2, +1 for MOL) | 42 | one event per principality, `tag = WAL` or `tag = MOL`, `NOT = { exists = ROM }` (GFM also `NOT = { exists = URP }`), `NOT = { has_global_flag = rtl_Y_done }`, MTTH 4 months |
| events/rtl_Chains.txt | 880022000-880022602 | 21 in 7 chains | step 1: `has_global_flag = rtl_<anchor>_done`, `NOT = { has_global_flag = rtl_ch_<c>_started }`, 5-year window, MTTH 3 months. Later steps: `is_triggered_only = yes`, trigger re-checks tag and `rtl_ch_<c>_started`, called from both options of the previous step with `country_event = { id = ... days = N }` |
| events/rtl_Consequences.txt | 880023500-880023514 | 15 | `has_global_flag = rtl_Y_a` or `rtl_Y_b`, a 1-3 year window, `NOT = { has_global_flag = rtl_cq_<n>_done }`, MTTH 4 months |
| events/rtl_Extra.txt | 880024001-880024028 | 28 | `NOT = { has_global_flag = rtl_ex_<slug> }`, 5-year window, MTTH 6 months |
| decisions/rtl_Decisions.txt | 12 decisions | 12 | year window, `war = no`, money/prestige; ten of them set `rtl_Y_done` and `rtl_Y_a` or `_b` |
| decisions/rtl_Options.txt | rtl_disable_chronicle | 1 | `ai = no`, before 1837; sets `rtl_chronicle_disabled` |

Every event trigger and decision potential checks `NOT = { has_global_flag = rtl_chronicle_disabled }`, including the triggered-only chain steps.

Chain timing as shipped (delays in days, from the option of the previous step): 1848w 20 / 90 / 400; 1848m 15 / 450; union 60; cuza 300 / 330; indep 90 / 45; rev1907 10 / 150; ww1 150 / 400. Chain AI weights are 60/40 or 55/45; yearly events 75/25 (option A historical); extras 75/25.

### 1.2 Tags actually used

- 1836-1861 yearly events use the tags of the principality concerned plus ROM: `WAL/ROM`, `MOL/ROM` or `WAL/MOL/ROM`.
- From 1862 (880020027) every yearly event is `tag = ROM` only (HPM) or `OR = { tag = ROM tag = URP }` (GFM). In a game where the principalities never unite, only the 42 disunited events fire after 1862.
- The extras are **not** tag ANY. Extras 880024001 and 880024014-880024016 are `MOL/ROM`, 880024017-880024019 are `WAL/MOL/ROM`, and all others (including the Transylvania, Bukovina and Bessarabia news from 1868 on) are `ROM` only (+URP in GFM). Nothing in the mod fires for Austria, Hungary, Russia or any other tag.
- No foreign tag is referenced anywhere in either package. There are no `relation`, `war_with`, `is_vassal`, `owns` (except 674 in two decisions), `controls`, province-scope or country-flag conditions or effects.

### 1.3 Flags actually used (all global, never cleared)

| Pattern | Set by | Read by |
|---|---|---|
| `rtl_<Y>_done`, `rtl_<Y>_a`, `rtl_<Y>_b` | yearly options; ten decisions also set `_done` plus `_a` or `_b` | yearly trigger (`_done`), disunited trigger (`_done`), chain step 1 (`_done`), consequences (`_a`/`_b`), decision potentials (`_a`/`_b`) |
| `rtl_<Y>_alt`, `rtl_<Y>_alt_a`, `rtl_<Y>_alt_b` | disunited options | yearly trigger for the years that have a disunited twin (`NOT rtl_Y_alt`), decision potentials (`NOT rtl_Y_alt_a`) |
| `rtl_ch_<c>_started`, `rtl_ch_<c>_s<step><A/B>`, `rtl_ch_<c>_done` | chain options | chain steps (`_started`); the `_s..` and `_done` flags are currently not read by anything |
| `rtl_cq_<n>_done` | consequence options | the same consequence (repeat guard) |
| `rtl_ex_<slug>` | extra options | the same extra (repeat guard) |
| `rtl_dec_<name>` | decisions | the same decision (repeat guard) |
| `rtl_chronicle_disabled` | rtl_disable_chronicle | everything |

Chain names: 1848w, 1848m, union, cuza, indep, rev1907, ww1. Extra slugs: dacia, strousberg, strikes88, cholera13, minorities19, cluj19, strike20, pcr21, carolrenounce, albaiulia28, maniuquits, guard32, montreux36, bukovina1775, bessarabia1812, bukovina49, bukdiet61, sibiudiet63, pumnul66, natlaw68, miercurea69, czernowitz75, pardon95, pnr05, bessmove05, apponyi07, tisza10, sfatul17.

### 1.4 Decisions that stand in for yearly options

These matter because a new row must not pay the same benefit a second time.

| Decision | Window | Sets | Hidden when |
|---|---|---|---|
| rtl_dec_secularise_monasteries | 1863-1874 | rtl_1863_done, rtl_1863_a | rtl_1863_a or rtl_1863_alt_a |
| rtl_dec_rural_law_1864 | 1864-1879 | rtl_1864_done, rtl_1864_a | rtl_1864_a or rtl_1864_alt_a |
| rtl_dec_primary_schools_1864 | 1864-1899 | only its own flag; raises school_reforms from no_schools to low_schools | taken |
| rtl_dec_universities | 1860-1879 | rtl_1860_done, rtl_1860_b | rtl_1860_b |
| rtl_dec_romanian_academy | 1866-1889 | only its own flag | taken |
| rtl_dec_adopt_leu | 1867-1889 | rtl_1867_done, rtl_1867_a | rtl_1867_a |
| rtl_dec_national_bank | 1880-1899 | rtl_1880_done, rtl_1880_a | rtl_1880_a or rtl_1880_alt_a |
| rtl_dec_state_railways | 1880-1899 | rtl_1880_done, rtl_1880_b | rtl_1880_b or rtl_1880_alt_b |
| rtl_dec_cernavoda_bridge | 1890-1904, owns 674 | rtl_1895_done, rtl_1895_a | rtl_1895_a |
| rtl_dec_port_of_constanta | 1896-1911, owns 674 | rtl_1896_done, rtl_1896_a | rtl_1896_a or rtl_1896_alt_a |
| rtl_dec_haret_school_reform | 1897-1911 | rtl_1897_done, rtl_1897_a | rtl_1897_a or rtl_1897_alt_a |
| rtl_dec_land_reform_1921 | 1921-1934 | rtl_1921_done, rtl_1921_a | rtl_1921_a |

Consequence for new events: `rtl_Y_done` and `rtl_Y_a` do **not** prove that the yearly event fired; a decision may have set them. New events that read them must word their text so that it fits both cases (for example "after the reform", not "after the debate in parliament").

### 1.5 Behaviour of the existing mod that the new rows must take into account

1. **Nothing checks the real game state.** Yearly 1877 (Independence), 1878 (Berlin), 1916 (War for Transylvania), 1918 (Great Union), 1919 (Into Budapest), 1920 (Trianon) and the ww1 chain fire for ROM in their window whether or not Romania is at war, independent or owns the provinces. The new rows include real war, ownership and vassal events, so they need state checks the old ones do not have. Mixing the two styles is acceptable, but it means a neutral Romania can receive yearly 1916 plus the ww1 chain and **not** the new war rows. Section 6.4 lists optional retrofits.
2. **Flags are global.** If WAL and MOL both exist, a `WAL/MOL/ROM` event fires for whichever state meets the MTTH first and the other never sees it. The disunited file avoids this by having one event per principality.
3. **Triggered-only chain steps re-check the tag.** If the tag changes during a chain (GFM: URP becomes ROM by decision around 1866-1878), the next call fails silently and the chain stops. New chains that can span a tag change must list every possible tag.
4. **Effects are flavour only.** The vocabulary is: prestige, treasury, research_points, plurality, badboy, `any_pop` consciousness and militancy (filtered by `has_pop_culture = romanian` and sometimes `has_pop_type`), and timed country modifiers that exist in the base: customs_union, begin_revolution, military_reform, educational_reform, central_bank_established, economic_boom, drive_to_reunify, war_propaganda, national_instability, national_confusion, great_depression, reading. One conditional-effect trick is already used (decision rtl_dec_primary_schools_1864): `random_owned = { limit = { owner = { ... } } owner = { ... } }`. No base file is overridden.
5. **Year windows are five years.** An event can slip up to five years past its date. Follow-up events must have windows at least as long as the event they follow, or they can expire before their parent fires.

### 1.6 HPM versus GFM

Verified in the packages:

| Item | HPM | GFM |
|---|---|---|
| United Romanian tags | ROM | ROM and URP (every trigger written `OR = { tag = ROM tag = URP }`) |
| Disunited guard | `NOT = { exists = ROM }` | `NOT = { exists = ROM }` and `NOT = { exists = URP }` |
| Union mechanism (from README) | WAL+MOL become ROM at the Treaty of Paris (base file decisions/Crimean War.txt) | WAL+MOL become URP at the Treaty of Paris; URP becomes ROM with the base 'Become Romania' decision, about 1866-1878 |
| Localisation files | localisation/000_rtl*.csv | localisation/00000_rtl*.csv |
| Dobruja | province 674, given to Romania at Berlin by the base (README) | same |

Not verified (base mods not available in this session):

- Austria, Hungary and Austria-Hungary. In vanilla-derived mods Austria is usually AUS and Hungary HUN; whether Austria-Hungary is AUS renamed or a separate tag (some mods use KUK) is unknown for both bases. Russia is usually RUS; whether a Soviet state is a separate tag (SOV) or RUS with a new government is unknown. TUR (Ottomans), BUL, SER, GRE, POL, YUG, CZH are guesses.
- Province ids for Braila, Galati, Bucharest, Iasi, Ploiesti, Cluj, Sibiu, Timisoara, Oradea, Sighet, Cernauti, Chisinau, Ismail, Silistra and Pokuttya. HPM and GFM may differ.
- Whether southern Bessarabia (Ismail, Cahul, Bolgrad) is handed to Moldavia/Romania in 1856 and back to Russia in 1878 by either base.
- Whether either base has a scripted Great War, a scripted Greater Romania union, or a scripted USSR.
- The names of voting and school reforms in each base (the decision already uses `school_reforms = no_schools` and `social_reform = low_schools` in both packages, so those two exist).

**Rule that follows from this:** new triggers should test ownership, control, war and vassal status with province ids and the known Romanian tags (`owns`, `controls`, `is_vassal`, `war`, `P = { owner = { war_with = ROM } }`), never with a foreign tag. Foreign tags may appear only in effects such as relations, and only after they are confirmed in both bases.

---

## 2. Conventions for the new events

### 2.1 Ids

- Keep the proposed ids 880025001-880025281 as final ids, even when rows are dropped. Gaps are harmless and the flag names below depend on the id.
- Disunited mirrors of a new row (class D with mirror pair): WAL version 880026NNN, MOL version 880027NNN, where NNN is the last three digits of the row id. Example: 880025143 has mirrors 880026143 (WAL) and 880027143 (MOL).
- Glue events proposed by this plan that are not in the table: 880028001 upward (only three are proposed, section 4.19).
- The quality gate must confirm that none of these ranges collide with the base mods. The 8800xxxxx block is not used by the existing submod outside 880020000-880024028.

### 2.2 Files

Suggested new files, so the existing ones stay untouched in phase 1: `events/rtl_X_Principalities.txt` (1836-1861), `events/rtl_X_Kingdom.txt` (1862-1913), `events/rtl_X_War.txt` (1914-1920), `events/rtl_X_Interwar.txt` (1921-1936), `events/rtl_X_News.txt` (all class N rows), `events/rtl_X_Mirrors.txt` (880026xxx/880027xxx). Localisation `000_rtl_x*.csv` for HPM and `00000_rtl_x*.csv` for GFM.

### 2.3 Flags

All new flags are global, use the `rtl_` prefix and are never cleared (same as now). Anything that can change back (war, occupation, ownership) is tested directly in triggers and never stored in a flag, with one exception (`rtl_ww_capital_lost`, a historical record that the capital fell).

- Mechanical flags for every row: `rtl_nx_NNN_done` (set by both options), `rtl_nx_NNN_a`, `rtl_nx_NNN_b`. Every trigger checks `NOT = { has_global_flag = rtl_nx_NNN_done }`. Mirrors set `rtl_nx_NNN_alt`, `rtl_nx_NNN_alt_a`, `rtl_nx_NNN_alt_b`, like the existing disunited events, and the ROM event checks `NOT = { has_global_flag = rtl_nx_NNN_alt }`.
- Semantic flags (section 5) are added only when a flag is set by more than one event, read across threads, or already named in the row. Single-source links between neighbouring rows read the mechanical flag (for example 880025146 reads `rtl_nx_143_done`).
- Chains built from new rows follow the existing chain pattern: `rtl_ch_<name>_started`, `rtl_ch_<name>_done`. New chain names: tr1848, ww1b, u1918.

### 2.4 Trigger classes (column "Class" in Appendix A)

| Class | Meaning | Tags (HPM; GFM adds URP wherever ROM appears) | Extra conditions |
|---|---|---|---|
| P | principality-era row (before 1862) | as in the row: WAL/ROM, MOL/ROM or WAL/MOL/ROM | standard window |
| R | needs a united Romania | ROM | none beyond its gate |
| RM | regional flavour that also makes sense in a never-united game | region tag + ROM (MOL/ROM or WAL/ROM) | since WAL/MOL cannot exist beside ROM, one event covers both cases |
| D | economy or peasant row that should also reach WAL/MOL in a never-united game | broadened tags WAL/MOL/ROM in one event, or a WAL/MOL mirror pair (marked "mirrors") | mirrors use `NOT = { exists = ROM }` (+URP in GFM) |
| N | news from beyond the border | WAL/MOL/ROM (+URP) | `NOT = { owns = <regional province> }`, and the province owner is not a Romanian-culture state; 2-year window |
| W | needs a war state | as above | `war = yes`, `war_with`, `controls`, or `P = { owner = { war_with = ROM } }` |
| O | needs Romania to own a province | as above | `owns = 674`, `owns = P_CLUJ` and so on |
| C | triggered-only chain step | as the chain | `is_triggered_only = yes`, caller named in Appendix A |
| PRE | must come before an existing yearly event | as above | see 6.9 |
| M | better merged into an existing or another new event | n/a | see 6.6 |
| S | sensitive row; build in phase 5 only after the wording decision | as above | neutral text, see 4.4 |

Counts over the 281 rows: P 46, R 139, RM 12, D 15, N 69, W 22, O 30, C 6, PRE 8, M 8, S 20 (a row can have several codes).

### 2.5 Windows, MTTH and AI weights

- Standalone rows: `year = Y`, `NOT = { year = Y+3 }` (three years, not five, to reduce pile-ups); MTTH 4 months, or 6 months for P3 flavour.
- News (N): two-year window, MTTH 3 months, so the news does not arrive years late.
- War rows (W): one-year window plus the war condition, MTTH 1-2 months.
- Follow-ups that read `rtl_Y_done` of an existing yearly event: window from Y to Y+6, so they survive a late parent.
- AI weights: option A (historical) 75, option B 25, as in the yearly events; 60/40 for chain steps. Exceptions: sensitive rows (4.4) and rows where option A is a costly gamble (war rows), where the weight should depend on money or war exhaustion with `modifier` blocks.

### 2.6 Effects

- Stay inside the vocabulary of 1.5.4 for phase 1. Several rows propose effects the mod has never used:
  - relations with foreign tags (very many rows): allowed only after the tag is confirmed in both bases and with an `exists` guard;
  - province modifiers (free ports, Prahova oil, Bucharest lighting, war damage): the base must already define a suitable modifier, because adding new modifiers means overriding `common/event_modifiers.txt`, which would make the submod overwrite a base file in both versions (see 6.10);
  - reforms (880025219 suffrage, 880025234 universal suffrage): reform names must be checked per base, and reforms are a game-changing effect, unlike the current flavour policy;
  - borders, cores, units, manpower and capitals (880025118 colonists, 880025205, 880025212, 880025215, 880025221, 880025223, 880025238): these conflict with the README promise "Nothing changes tags, borders or wars" and are an open question (9.1). The plan assumes they are rewritten as flavour (prestige, war_exhaustion, plurality, militancy, existing modifiers).
- Ideology or party effects ("+fascist support", "+liberal support") should be written as pop effects on Romanian pops; the exact syntax must be checked with the vic2-hpm-submod skill before coding.

### 2.7 The ten-events-per-year cap

The project owner asked for at most ten events per year. Counted for one country (yearly event + extras + chain steps that land in that year + consequences + new rows):

| Year | Existing | New rows | Total | Status |
|---|---|---|---|---|
| 1848 | 4 | 9 | 13 | over the cap |
| 1916 | 2 | 7 | 9 | near the cap |
| 1917 | 4 | 5 | 9 | near the cap |
| 1918 | 1 (+1 ww1 step 3 if it slips) | 8 | 9-10 | near the cap |
| 1919 | 3 | 6 | 9 | near the cap |

All other years stay at 7 or fewer. 1848 is brought down to 9 by the merges in 4.5 (880025035 and 880025036 folded into 880025034, 880025039 moved to phase 5, 880025040 moved to an 1849 window). 1916-1919 stay within the cap only because many rows there are gated on war or ownership and will not all fire in the same game. The three-year windows of 2.5 matter here: with five-year windows, the 1916-1919 rows can stack into 1919-1920.

---

## 3. The game paths and where the new rows attach

General rule for player versus AI, true for every path below:

- Every event fires for AI and human Romanian states alike. Only the opt-out decision is player-only.
- The AI picks options by `ai_chance` (75/25 historical in yearly-style rows, 60/40 in chains). Because all flags are global, the AI's picks shape later branches just as a player's would. In an all-AI game, roughly one branch in four leaves the historical line at each fork, so the alternative events will be seen in observer runs too.
- The real-state gates (war, ownership, vassal, control) are decided by what the AI or the player actually does in the base game. An AI Romania that never joins the Great War follows the neutral branch automatically.
- If the player is not Romanian, they see nothing from this mod (unless the optional owner mirrors of 6.8 are built), but the flags still accumulate.

### 3.A Organic Statute era and 1848 (1836-1855, WAL and MOL separate)

**Entry.** WAL and/or MOL exist; no ROM. Yearly 1836-1855 already alternate between WAL/ROM, MOL/ROM and WAL/MOL/ROM tags.

**New rows.** 34 rows of path A (Appendix A), mostly class P, plus the Transylvanian news of the same years (path E). Key groups:

- Wallachia: 880025001 Braila free port, 880025017 Russian inquiry (PRE, yearly 1842), 880025020 Trandafiloff affair (P1), 880025026 loyal assembly, 880025029 church Roma (needs rtl_1843_done), 880025032 Cismigiu (M), 880025037 'Awaken, Romanian!', 880025047 tariff, 880025049 tenants law, 880025054 Oltenita and 880025056 Cetate (need rtl_1853_done), 880025066 kerosene lamps, 880025067 first oil statistics.
- Moldavia: 880025002 Iasi conservatory, 880025004 Galati free port, 880025005 Kogalniceanu in Berlin, 880025009 newcomers (S), 880025010 confederative conspiracy (Low confidence), 880025012 writers run the theatre, 880025015 arts and crafts school, 880025018 Kogalniceanu lecture, 880025021 Propasirea, 880025027 Iasi merchants, 880025046 gendarmerie, 880025050 Transylvanian school inspector, 880025052 French son-in-law, 880025059 Steaua Dunarii, 880025060 normal school.
- Both: 880025008 Balta Liman treaty, 880025011 Tanzimat, 880025024 Paris students, 880025030 corvee refusal, 880025040 cholera, 880025053 Sulina silting, 880025057 Russians withdraw.

**Depends on.** rtl_1840_done (880025013), rtl_1843_done (880025029), rtl_1848_done (880025033 chain start, 880025037, 880025049), rtl_1849_done (880025045), rtl_1853_done (880025054, 880025056), rtl_1854_done (880025057), rtl_ex_dacia (880025012).

**Divergence.**

- Both principalities exist (the normal case). WAL-only rows fire for WAL, MOL-only rows for MOL, shared rows for whichever state fires first. For a player in Moldavia, a shared row such as 880025030 can be taken by AI Wallachia. If that is unwanted, give the P1/P2 shared rows a WAL/MOL mirror pair (open question 9.3).
- Only one principality exists (the other annexed or never released): rows tagged for the missing principality simply never fire. No harm.
- Option B of yearly 1848 (rtl_1848_b) does not stop chain 1848w (it only needs rtl_1848_done), and it should not stop the new tr1848 chain either. The new rows read option flags only for text and effect variants.
- The 1848 pile-up is handled in 2.7 and 4.5.

### 3.B Union of the principalities (1856-1866)

**Entry.** Yearly 1856-1861 are `WAL/MOL/ROM`; from 1862 everything is ROM-only. In HPM, ROM normally exists from 1856. In GFM, URP exists from 1856 and becomes ROM between about 1866 and 1878.

**New rows.** 880025059 Steaua Dunarii, 880025062 Danube Commission (P1), 880025063 free press, 880025064 caimacams, 880025065 death of Grigore Ghica, 880025068 regencies of three, 880025069 electing the assemblies (PRE, yearly 1859), 880025070 Focsani commission, 880025071 Floresti camp, 880025072 Galati riot (S), then the ROM-only Cuza years: 880025077 one parliament, 880025078 Russian arms for Serbia, 880025079 Costangalia, 880025080 Bucharest conservatory, 880025082 church without Constantinople, 880025083 Bucharest market riot (PRE, yearly 1866), 880025085 Zappas inheritance, 880025086 Iasi separatists (P1), 880025087 synagogue riot (S), 880025088 investiture.

**Union formed (historical).**

- HPM: ROM already exists when 880025064, 880025068, 880025069 and 880025070 fire. Their texts must describe "the union process" in a way that also reads correctly for a state that the game already calls Romania (the existing yearly 1857-1861 have the same issue and handle it in text).
- GFM: they fire for URP. Every ROM-only new row from 1862 must include URP, otherwise the whole Cuza block (880025077-880025088) never fires in GFM until URP becomes ROM, by which time the windows have closed. This is the single most likely GFM bug.
- 880025077 sets rtl_cen_1862 (centralise) or rtl_cen_regional; 880025086 (Iasi separatists, window 1866 only) fires sooner (shorter MTTH) after rtl_cen_1862, and 880025262 (1929 regional directorates) recalls rtl_cen_regional.

**Never united.**

- WAL and MOL keep receiving the P rows up to 1861. Rows 880025077-880025088 never fire (class R): they describe the politics of a united state.
- The existing disunited file only covers 1863-1865, 1869-1870 and later selected years. The new rows add no disunited mirrors in this block; the P1 row 880025086 is meaningless without union.
- 880025070 (Focsani commission) and 880025071 (Floresti camp) need rtl_1859_done, which fires for WAL/MOL too, so they still fire in a disunited game. Their text should not assume a common prince.

**Player versus AI.** No real-state checks needed in this block except 880025088 (investiture) and 880025108 (Herzegovina) which need `is_vassal = yes`: if a player has already won independence by force, a Turkish investiture makes no sense.

### 3.C Independence (1875-1881)

**Entry.** ROM (or URP) exists. Existing: yearly 1877 (Independence!), the indep chain (880022400-402, from rtl_1877_done), yearly 1878 (Berlin), yearly 1879 (Article Seven), consequences 880023508 (rtl_1877_b) and 880023509 (rtl_1877_a), and yearly 1881 (Kingdom).

**New rows.** 880025108 Herzegovina revolt, 880025112 Botev's steamer, 880025113 Rahova, 880025115 Davila's ambulances, 880025116 Smardan, 880025117 San Stefano (P1, PRE), 880025118 Into Dobruja (P1), 880025121 Dobruja law, 880025123 Aliens law (S), 880025124 Danube question.

**Romania wins (historical).** Gates:

- 880025113 and 880025116: `war_with = TUR` (TUR to be confirmed) or, as a fallback when the tag is uncertain, `has_global_flag = rtl_ch_indep_done`. Attach them to the indep chain by flag, not by editing 880022402 to call them.
- 880025115: rtl_1877_done and `war = yes`.
- 880025117: `is_vassal = no`, rtl_1877_done, window 1878. Its option flags (rtl_sanstefano_defiant / _yield) feed 880025191 (1908) and 880025207 (1914).
- 880025118 and 880025121: `owns = 674` and rtl_1878_done. If the base gives Dobruja to Romania by a different route or not at all, they wait or never fire, which is correct.

**Romania still a vassal.** Yearly 1877 and 1878 still fire (they do not check vassal status) and say independence was won; that is an existing inconsistency. The new rows are safe: 880025117 needs `is_vassal = no`, 880025118 needs province 674, and the war rows need an actual war. Optional retrofit R2 (6.4) adds `is_vassal = no` to yearly 1878.

**San Stefano versus Berlin.** Historically San Stefano (March 1878) came before Berlin (July 1878). Yearly 1878 fires on average about four months into the year, so 880025117 cannot reliably come first. Options in 6.9; the recommended one is a soft gate on yearly 1878 with a one-year fallback.

**Dobruja ownership.** Every Dobruja row (880025118, 880025121, 880025175, 880025207) checks `owns = 674`; 880025205 (Quadrilateral, 1913) checks a Southern Dobruja province (P_SILISTRA, to be looked up). If Romania lost Dobruja later in a war, these rows simply do not fire.

**Southern Bessarabia.** 880025102 (Ismail and Cahul riots, 1872) only makes sense while Romania holds southern Bessarabia (1856-1878). Gate it on `owns = P_ISMAIL`. If neither base gives southern Bessarabia to Moldavia in 1856, the row never fires and should be dropped.

### 3.D Kingdom era and the peasant question (1866-1914)

**Entry.** ROM or URP exists, except the D and RM rows, which also reach WAL/MOL in a never-united game.

**Spine (detail in 4.3):** yearly 1864 Rural Law (or decision rtl_dec_rural_law_1864, or disunited 880021058/059) -> consequence 880023506 (if rtl_1864_b, 1886-1888) -> 880025120 Land for young couples (1879) -> 880025143 1888 rising (P1) -> 880025146 1889 Land Act (P1) -> 880025160 Agricultural Loan Bank (1894) -> 880025164 No more large lots (1896) -> yearly 1899 Hard Times and 1903 People's Banks -> yearly 1907 revolt + chain rev1907 (+ consequence 880023511 if rtl_1907_b) -> 880025189 Iorga accused -> 880025218 King's promise (1917, P1) -> yearly 1921 / decision rtl_dec_land_reform_1921 -> 880025268 farm debt relief (1932).

**Other kingdom-era threads** in this path: economy (4.12), Danube (4.2), free ports closing (4.1), the left (4.14), the 1882-1884 constitutional revision (880025127 -> 880025132), church (880025082 -> 880025103 -> existing yearly 1885), culture (4.16), the Jewish question rows (4.4, sensitive).

**Divergence.**

- rtl_1864_b (softened Rural Law) or no rtl_pq_young_couples: 880025143 gets a shorter MTTH (fires early in its window) and harsher text. When consequence 880023506 (rtl_cq_7_done) has already fired in 1886-1888, 880025143 should present itself as the explosion of that grievance rather than a fresh surprise.
- 880025143 option A (army) sets rtl_pq_1888_crushed; option B (promise land sales) sets rtl_pq_land_promised. 880025146 fires in both cases (soft dependency): cheaper after B, harsher text after A. Hard-gating a P1 law on a P1 choice would let one click delete a key event.
- 880025146 option A (sell lots) sets rtl_pq_land_sold, which unlocks 880025164 (no more large lots) and boosts 880025160. Option B (lease to big tenants) sets rtl_pq_land_leased, which makes 880025218 in 1917 stronger.
- Never united: 880025143 and 880025146 get WAL and MOL mirror pairs (880026143/880027143, 880026146/880027146), because land is the central domestic issue for each principality. The existing 1907 disunited twins (880021144/145) already exist, so the thread is continuous in both games.

### 3.E Transylvania, Banat, Bukovina, Bessarabia news, and the 1918 union

**Entry.** Any Romanian state exists (N rows), the region is not owned by the receiving state, and its owner is not a Romanian-culture state. Existing anchors: extras 880024014-028 and yearly 1848, 1892, 1894, 1918.

**Owner checks.**

| Region | Test province | Rows |
|---|---|---|
| Transylvania | P_CLUJ (P_SIBIU for Sibiu-specific rows) | most TR rows |
| Banat | P_TIMISOARA | 880025023, 880025036, 880025096, 880025134, 880025226, 880025233, 880025240 |
| Crisana and northern Hungary | P_ORADEA | 880025200, 880025236, 880025256 |
| Maramures | P_SIGHET | 880025265 |
| Bukovina | P_CERNAUTI | 880025041, 880025099, 880025208 |
| Bessarabia | P_CHISINAU | 880025178, 880025185, 880025188, 880025195, 880025202, 880025223 |
| Southern Bessarabia | P_ISMAIL | 880025102 |

**Cases.**

1. Historical: the region belongs to Austria/Hungary or Russia until 1918. The news fires; flavour effects on Romanian pops reach the pops the receiving state actually owns (`any_pop` only touches the state's own pops). This is how the existing extras work, so "+consciousness in Transylvania" in the rows can only be approximated by a consciousness or plurality effect at home.
2. Romania already owns the region (player conquest before 1918): all news for that region stops because of `NOT = { owns = ... }`. The 1918 union chain (u1918) does not start (880025224 needs NOT owns P_CLUJ). 880025227 (Directing Council), 880025237 and 880025262 need `owns = P_CLUJ` and rtl_1918_done, so they still fire after 1918 and describe integration, which fits an early conquest too. Optional glue event 880028003 "Transylvania Is Already Ours" can replace the union narrative (4.19).
3. Austria-Hungary never forms, or Hungary became independent after 1848-49: the N rows do not name the owner tag in their triggers, so they still fire. Their texts must say "the government in Pest" or "the authorities" rather than "Vienna" where the owner may differ. The province-owner tests also cover a released Transylvania (owner culture check).
4. The owner is not at war in 1918: 880025224 (start of u1918) needs the owner of P_CLUJ to be at war (with anyone). Without a war the chain does not start and Transylvania stays foreign; yearly 1918 still fires (existing behaviour).
5. Russia never collapses: 880025223 (Into Bessarabia) needs NOT owns P_CHISINAU and rtl_ex_sfatul17. Its intended "Russia in chaos" condition cannot be tested without base-specific knowledge; a proxy is the owner of P_CHISINAU having high war exhaustion or not being at war with ROM. This must be tested in each base (open question 9.7). Its effect must stay flavour, because the base mods own the transfer of Bessarabia.

**1918 union path (u1918).** 880025224 Vaida's declaration (MTTH start; NOT owns P_CLUJ; owner at war) -> 880025225 Arad talks (C, +20 days; A rtl_tr_arad_firm, B rtl_tr_autonomy) -> yearly 1918 Great Union (existing, independent) -> base-mod territory transfer (outside this mod) -> 880025227 Directing Council (`owns = P_CLUJ`, rtl_1918_done; A rtl_tr_council, B rtl_tr_centralised) -> 880025237 end of regional councils (1920; rtl_nx_227_done) -> 880025262 regional directorates (1929). Banat: 880025226 (owns or controls P_TIMISOARA; A rtl_banat_whole, B rtl_banat_partition) -> 880025233 (1919) -> 880025240 (1920, or merged into 880025226).

### 3.F The First World War (1914-1918)

**Entry.** ROM exists (no disunited version is proposed; the existing mod has none for 1914-1918 either).

**Branches** (all tested on real state, none on flags):

| Branch | Test | Rows that fire |
|---|---|---|
| Neutral (1914 to entry, or the whole war) | `war = no` | 880025207 Tsar at Constanta (owns 674), 880025208 Russians in Cernauti (news; owner of P_CERNAUTI at war), 880025209 unionist campaign, 880025210 grain to Berlin, 880025211 Galati shooting (pre-entry, 1916) |
| Entente-style (at war with the owner of Transylvania) | `P_CLUJ = { owner = { war_with = ROM } }` | 880025212 Sibiu (starts chain ww1b) -> 880025213 Flamanda -> 880025214 Targu Jiu; 880025217 interned in Hungary |
| Bucharest occupied | `war = yes` and `NOT = { controls = P_BUCHAREST }` | 880025215 battle for Bucharest (sets rtl_ww_capital_lost), 880025216 oil fields (if owns P_PLOIESTI), 880025218 King's promise, 880025219 Iasi reform |
| Russia allied | `war = yes` and `P_CHISINAU = { owner = { NOT = { war_with = ROM } } }` | 880025220 Rakovsky freed, 880025221 Darnita volunteers |
| Central Powers side (at war with Russia) | `P_CHISINAU = { owner = { war_with = ROM } }` | none of the new rows; 880025223 may fire later; consider an alternate text pack (open question 9.6) |

**Notes.**

- Yearly 1916 and the existing ww1 chain fire in every branch (they do not check war). In a neutral game the player gets "War for Transylvania" and "Disaster at Turtucaia" without a war. Retrofit R1 (6.4) is recommended.
- 880025218 should prefer the occupied-capital branch but must not require it: a war without the loss of Bucharest can still produce the promise. Give it `war = yes` and rtl_1916_done, with a shorter MTTH after rtl_ww_capital_lost.
- 880025219 (suffrage in Iasi) and 880025234 (universal suffrage 1919) must not both apply a voting reform (6.3).
- 880025229 Spanish flu: no war gate; window 1918-1919; follows rtl_ch_ww1_done or year 1918.

**Player versus AI.** Whether the AI enters the war at all depends on the base game's alliance and crisis logic. In an AI run the neutral branch may be the most common outcome, and in that case the land promise (rtl_land_promise) is never made. 3.D and 4.3 make sure the 1921 reform still works without it.

### 3.G Interwar (1919-1936)

**Entry.** ROM exists. "Greater Romania" is not one flag; each row tests the province it is about: P_CLUJ (Transylvania), P_CHISINAU (Bessarabia), P_CERNAUTI (Bukovina), P_TIMISOARA (Banat), P_ORADEA, P_SIGHET.

**Greater Romania exists.** All O rows fire: 880025231/232 Bessarabian risings, 880025233 Timisoara, 880025236 (S), 880025237, 880025238 Bessarabian treaty, 880025240, 880025242 one currency, 880025248 Vienna conference, 880025250 MASSR, 880025256 Oradea (S), 880025260 Litvinov protocol, 880025262, 880025265 Borsa (S), 880025269 Riga talks, 880025271 Ploughmen's Front, 880025272 relations with Moscow, 880025281 Targu Mures.

**Greater Romania does not exist (no Transylvania, no Bessarabia).** Only the R rows fire: domestic politics (880025234, 880025239, 880025241, 880025243-247, 880025249, 880025251-255, 880025257-259, 880025261, 880025263-264, 880025266-268, 880025270, 880025273-279). The existing yearly 1919-1923 events still talk about Trianon and the Union (existing inconsistency; retrofit R3). Without Bessarabia, the USSR track (4.9 from 1924) is silent except 880025272 which should also need P_CHISINAU, since the 1934 rapprochement was about the Bessarabian dispute.

**Far-right track (4.7).** Runs in both cases, from rtl_jq_restrictive / 880025243 (1922) to 880025281 (1936), alongside existing extra 880024012, yearly 1933 (Duca), consequences 880023513/514 and yearly 1935.

**Economic track (4.12).** 880025261 stabilisation loan (1929) -> existing yearly 1929 Great Depression (great_depression modifier) -> 880025266 Marmorosch Blank (rtl_1929_done) -> 880025267 sacrifice curves -> 880025268 farm debt relief -> 880025280 oil peak (owns P_PLOIESTI).

**Player versus AI.** Interwar rows have many "tolerate versus repress" choices. With 75/25 weights the AI will repeat history (tolerance of the far right in several cases); this is intended, but see 4.7 for the weights of the 1936 rows.

---

## 4. Thematic sub-chains built from the new rows

Unless stated otherwise each link is a soft dependency: the later event fires anyway in its own window and only its text, effects or AI weights change with the earlier flag. Hard dependencies (the later event needs the flag to fire) are marked **hard**.

### 4.1 Free ports: 1836/1837 -> 1856 -> 1883 (thread FP)

| Order | Row | Window | Needs | Sets |
|---|---|---|---|---|
| 1 | 880025001 Braila free port (WAL/ROM) | 1836-1838 | none | A: rtl_fp_braila |
| 2 | 880025004 Galati free port (MOL/ROM) | 1837-1839 | none | A: rtl_fp_galati |
| 3 | 880025062 Danube Commission (WAL/MOL/ROM) | 1856-1859 | rtl_1856_done | bonus if either port flag |
| 4 | 880025131 Free ports close (D, mirror pair) | 1883-1885 | **hard**: rtl_fp_braila or rtl_fp_galati | none (terminal) |

- Effects: do **not** use a permanent province modifier that 880025131 must remove later. If a free-port modifier is used at all, give it a fixed duration (for example 10 years, as the row for Braila suggests) and let 880025131 be a money and prestige event that reads the flags. Removing a shared base modifier such as economic_boom would also delete booms from yearly 1869, 1872, 1874, 1880, 1882, 1895, 1896, 1904 and 1924.
- Never united: the ROM version of 880025131 closes both ports. The WAL mirror 880026131 needs rtl_fp_braila and the MOL mirror 880027131 needs rtl_fp_galati, so each principality closes only its own port.
- Ownership: each version should also check that the state still owns the port province (P_BRAILA, P_GALATI).

### 4.2 The Danube question: 1852 -> 1856 -> 1881 -> 1883 (thread DQ)

| Order | Row | Window | Needs | Sets |
|---|---|---|---|---|
| 1 | 880025053 Silting of Sulina | 1852-1854 | none | (rtl_nx_053_a read by 062) |
| 2 | 880025062 Danube Commission (P1) | 1856-1859 | rtl_1856_done | A: rtl_dq_commission_coop; B: rtl_dq_commission_defiant |
| 3 | 880025124 The Danube question | 1881-1883 | none | A: rtl_dq_defiant; B: rtl_dq_compromise |
| 4 | 880025128 London Danube conference (P1) | 1883-1885 | rtl_nx_124_done, or year 1884 as fallback | A: rtl_dq_london_refused; B: rtl_dq_london_accepted |
| 5 | yearly 1883 Secret Alliance (existing) | | | rtl_1883_a/b |
| 6 | 880025138 Customs war (1886, P1) | 1886-1888 | none | reads rtl_dq_london_refused / rtl_dq_defiant (harsher), rtl_dq_compromise / rtl_dq_london_accepted (milder) |

Branch note: 880025128 option A (refuse London) and yearly 1883 option A (secret alliance with Austria-Hungary) are both historical and both 75% for the AI. They look contradictory but are not; the text of 880025128 should say so. Existing consequence 880023510 (rtl_1883_b) stays as it is.

### 4.3 Peasant question and land: 1847 -> 1932 (thread PQ)

| Order | Row / existing | Window | Needs | Sets / reads |
|---|---|---|---|---|
| 1 | 880025030 Corvee refused | 1847-1849 | none | rtl_nx_030_a/_b |
| 2 | yearly 1848 (Islaz programme) | existing | | rtl_1848_done |
| 3 | 880025049 Peasants become tenants (WAL/ROM) | 1851-1853 | rtl_1848_done | text from rtl_nx_030_* |
| 4 | yearly 1864 Rural Law, decision rtl_dec_rural_law_1864, disunited 880021058/059 | existing | | rtl_1864_a/_b, rtl_1864_alt_a/_b |
| 5 | 880025120 Land for young couples (D, broadened) | 1879-1881 | none | A: rtl_pq_young_couples |
| 6 | consequence 880023506 Peasant grievances fester | existing, 1886-1888 | rtl_1864_b | rtl_cq_7_done |
| 7 | 880025143 1888 rising (P1, D mirror pair) | 1888-1889 | none; MTTH 2 months if rtl_1864_b or NOT rtl_pq_young_couples, else 4 | A: rtl_pq_1888_crushed; B: rtl_pq_land_promised |
| 8 | 880025146 Land Act 1889 (P1, D mirror pair) | 1889-1891 | rtl_nx_143_done, or year 1890 fallback | A: rtl_pq_land_sold; B: rtl_pq_land_leased |
| 9 | 880025160 Agricultural Loan Bank | 1894-1896 | none | bonus if rtl_pq_land_sold |
| 10 | 880025164 No more large lots | 1896-1898 | **hard**: rtl_nx_146_done and rtl_pq_land_sold | A: rtl_pq_small_lots |
| 11 | yearly 1899, 1903, 1907, chain rev1907, consequence 880023511 | existing | | rtl_1907_a/_b, rtl_ch_rev1907_done |
| 12 | 880025189 Iorga accused | 1907-1909 | rtl_1907_done | |
| 13 | 880025218 King's promise (P1) | 1917-1918 | war = yes, rtl_1916_done | A: rtl_land_promise; B: rtl_land_promise_withheld; stronger if rtl_pq_land_leased |
| 14 | yearly 1921 or decision rtl_dec_land_reform_1921 | existing | | rtl_1921_a |
| 15 | glue 880028001 The promise remembered (optional) | 1923-1925 | **hard**: rtl_land_promise and NOT rtl_1921_a | militancy of Romanian farmers |
| 16 | 880025268 Relief for indebted farmers | 1932-1934 | rtl_1929_done | reads rtl_land_promise + rtl_1921_a, rtl_land_promise_withheld, rtl_pq_small_lots |

Rules for this thread:

- No new row may set rtl_1864_*, rtl_1907_* or rtl_1921_* flags. Those belong to the yearly events and decisions. 880025146 must not "complete" a missing 1864 reform.
- 880025218 option A must not pay land-reform effects itself; the payoff stays with yearly 1921 / decision rtl_dec_land_reform_1921. Making the 1921 decision cheaper after rtl_land_promise needs a change to the existing decision (retrofit R4) and is an open question.
- If the war never happens (neutral run), rtl_land_promise is never set and the thread ends with yearly 1921 as now.

### 4.4 Jewish-question rows (thread JQ, sensitive, phase 5)

Rows: 880025009 (1838 newcomers), 880025087 (1866 synagogue riot), 880025090 (1867 expulsions), 880025102 (1872 Ismail/Cahul riots, Low confidence, needs P_ISMAIL), 880025109 (1875 moved from villages), 880025110 (1876 Yiddish theatre, flavour, not sensitive in itself), 880025123 (1881 Aliens law), 880025155 (1892 American note on the oath), 880025157 (1893 school law), 880025168 (1898 lycees), 880025170 (1899 the Walkers), 880025178 (1903 Kishinev, news, also BES), 880025181 (1904 oath abolished), then 880025243 (1922 numerus clausus), 880025247 (1923 Vacaresti plot), 880025256 (1927 Oradea), 880025265 (1930 Borsa). Existing anchors: yearly 1879 Article Seven, yearly 1902 Hay Note, extra 880024005 Minorities Treaty (1919).

Flags: two umbrella flags, both possibly set during one game: `rtl_jq_restrictive` (set by the restrictive option of 880025087, 880025090, 880025109, 880025123, 880025155, 880025157, 880025168) and `rtl_jq_order` (set by the protective option of 880025087, 880025090, 880025102, 880025155). Readers: 880025181 (fires only if 880025155 option A kept the oath, `rtl_nx_155_a`, and rtl_1902_done; text by the umbrella flags) and 880025243 (harsher text if rtl_jq_restrictive).

Design rules:

- Persecution must never be the mechanically better choice. Several rows give the restrictive option "+clergy support" or "+stability"; in this plan the restrictive options cost relations or prestige and give no positive economic effect.
- AI weights: these rows record what governments did, so option A is historical. Keep 75/25 only if the user accepts that; the alternative is 50/50 (open question 9.5).
- Text must be neutral and sourced, with contested figures given as ranges (Kishinev, Borsa, Oradea).
- Chain timing: none of these rows is a chain step; they are standalone with 3-year windows, so one choice cannot lock out the others.

### 4.5 Transylvania 1836-1849 and the new chain tr1848 (thread TR, early part)

| Order | Row | Window / delay | Needs | Sets |
|---|---|---|---|---|
| 1 | 880025003 Scholars cross the Carpathians (N) | 1836-1837 | NOT owns P_CLUJ | A: rtl_carpathian_links |
| 2 | 880025006 The Fourth Nation (N) | 1837-1838 | | |
| 3 | 880025007 Gazeta de Transilvania (N, P1) | 1838-1839 | bonus if rtl_carpathian_links | |
| 4 | 880025013 Manifesto from Transylvania | 1840-1841 | **hard**: rtl_1840_done | |
| 5 | 880025014 Language bill in Cluj; 880025016; 880025022 (Banat) | 1841-1844 | | |
| 6 | 880025019 Trouble at Blaj | 1843-1844 | | A: rtl_blaj_exiles (read by 880025050 in Moldavia, 1851) |
| 7 | 880025023, 880025028, 880025031 | 1845-1847 | | |
| 8 | **tr1848 step 1**: 880025033 Field of Liberty at Blaj (P1) | 1848-1849, MTTH 2 months | rtl_1848_done, NOT owns P_CLUJ, NOT rtl_ch_tr1848_started | rtl_ch_tr1848_started; A: rtl_tr_blaj1848 |
| 9 | **step 2**: 880025034 Cluj Diet votes union (absorbs 880025035 Mihalt and 880025036 Lugoj as text) | called +40 days | rtl_ch_tr1848_started | |
| 10 | **step 3**: 880025038 Third Blaj assembly and the legions (P1) | called +120 days | rtl_ch_tr1848_started; AI A weight up if rtl_tr_blaj1848 | A: rtl_tr_legions |
| 11 | **step 4**: 880025043 Fight for the Apuseni | called +240 days (1849) | rtl_ch_tr1848_started | rtl_ch_tr1848_done |
| 12 | 880025044 Balcescu's peace plan (N) | 1849-1850 | | A: rtl_balcescu_mediation |
| 13 | 880025045 Russian armies cross the Carpathians | 1849-1850 | rtl_1849_done | effects vary with rtl_balcescu_mediation, rtl_tr_legions |
| 14 | 880025039 Villages burn (S) | phase 5 only | | |

Tags for the chain: WAL/MOL/ROM (+URP), so it runs whichever principality got yearly 1848. Because the chain's steps are triggered-only, both options of each step must call the next step (existing convention).

rtl_carpathian_links is deliberately **not** a hard gate for the later Transylvanian rows; the row text suggests "unlocks later events", but letting one P3 choice in 1836 switch off a century of content would be a trap.

### 4.6 Transylvanian national movement 1850-1918 (thread TR, main part)

Ordered: 880025048 (1850) -> 880025051 (1852) -> 880025055 (1853) -> 880025058 (1854) -> 880025061 (1855) -> 880025073 October Diploma (1860) -> 880025075 Sibiu conference (1861) [880025076 February Patent: merge with extra 880024017 or drop] -> extra 880024018 Diet of Sibiu (1863) -> 880025081 (1864) -> 880025084 Cluj Diet undoes Sibiu (1865; reads rtl_ex_sibiudiet63) -> extra 880024020 Nationalities Law (1868) -> 880025091 Blaj Pronouncement (1868; reads rtl_ex_natlaw68) -> extra 880024021 (1869) -> 880025096 (1869) -> 880025101, 880025104, 880025107, 880025111, 880025114 (1877, needs rtl_1877_done), 880025119 -> 880025126 Memorial of 1882 (covers the 1881 founding of the National Party, which has no row of its own) -> 880025133 Tribuna (1884; A: rtl_tr_tribuna) -> 880025134, 880025136 -> 880025150 Tribuna on trial (1890; reads rtl_tr_tribuna) -> 880025152 Students' memorandum (1891, ROM; A: rtl_tr_students_backed) -> yearly 1892 Memorandum -> 880025154 The Replica (1892; rtl_1892_done; A: rtl_tr_popovici_sheltered) -> 880025156 Popovici sentenced (1893; **hard**: rtl_nx_154_done) -> yearly 1894 Memorandum Trial -> 880025159 National Party dissolved (rtl_1894_done) -> extra 880024023 (1895 pardon) -> 880025161 Congress of Nationalities (1895) -> 880025163 Millennium (1896) -> 880025167 -> 880025176, 880025177 (reads rtl_ex_pardon95) -> extra 880024024 (1905) -> 880025187 (reads rtl_ex_pnr05), 880025184 Greater Austria (1906) -> extra 880024026 (1909) -> 880025197 (reads rtl_ex_tisza10) -> 880025198 ASTRA jubilee (1911) -> 880025200 Hajdudorog (1912) -> 880025206 Debrecen bomb (1914) -> 880025217 Interned in Hungary (1916, W) -> u1918 (3.E).

Gates: every N row has the owner test of 3.E. From 1868 the existing extras are ROM-only; the new news rows are WAL/MOL/ROM. Open question 9.4 asks whether the old extras should be broadened too for consistency (retrofit R5).

### 4.7 Far right 1922-1936 (thread FR)

| Order | Row / existing | Window | Needs | Sets |
|---|---|---|---|---|
| 1 | 880025243 Numerus clausus (S) | 1922-1924 | ROM; harsher if rtl_jq_restrictive | A: rtl_fr_repressed; B: rtl_fr_lenient |
| 2 | 880025246 LANC founded | 1923-1925 | | A: rtl_fr_repressed; B: rtl_fr_lenient |
| 3 | 880025247 Vacaresti plot (S) | 1923-1925 | | A: rtl_fr_repressed; B: rtl_fr_lenient |
| 4 | 880025249 Shots in the Iasi court | 1924-1926 | | A: rtl_fr_repressed; B: rtl_fr_lenient |
| 5 | 880025251 Acquitted at Turnu Severin | 1925-1927 | **hard**: rtl_nx_249_done | stronger if rtl_fr_lenient, weaker if rtl_fr_repressed |
| 6 | 880025256 Oradea congress (S) | 1927-1929 | owns P_ORADEA | A: rtl_fr_repressed |
| 7 | 880025265 Borsa (S) | 1930-1932 | owns P_SIGHET | |
| 8 | extra 880024012 Legion enters parliament (1932), yearly 1933 Grivita and Duca, consequences 880023513/514, yearly 1935 | existing | | rtl_ex_guard32, rtl_1933_a/b, rtl_1935_done |
| 9 | 880025274 Duca trial | 1934-1936 | rtl_1933_done | |
| 10 | 880025276 Stelescu breaks with the Legion | 1935-1937 | rtl_1933_a or rtl_ex_guard32 | A: rtl_fr_repressed |
| 11 | 880025278 Murder in the hospital | 1936-1938 | **hard**: rtl_nx_276_done | A: rtl_fr_repressed |
| 12 | 880025279 Legionaries to Spain | 1936-1938 | AI weight up if rtl_fr_lenient, down if rtl_fr_repressed | |
| 13 | 880025281 Targu Mures congress | 1936-1938 | owns P_CLUJ, rtl_1935_done | A: rtl_fr_repressed |

Victoria 2 has no counters, so "how strong is the far right" is read from the two umbrella flags only: lenient and not repressed means strong; repressed and not lenient means weak; both set means mixed. That is enough for text and AI weights. The existing yearly events of 1927, 1933 and 1935 are not changed.

Note on windows: rows 11-13 have windows past 1936; the chronicle ends in 1936, so a window to 1938 only matters if the game runs longer, which is fine.

### 4.8 Oil: 1857 -> 1904 -> 1916 -> 1936 (thread OIL)

| Order | Row / existing | Window | Needs | Sets |
|---|---|---|---|---|
| 1 | 880025067 First oil statistics (P1, WAL/ROM) | 1857-1859 | owns P_PLOIESTI | A: rtl_oil_early |
| 2 | yearly 1904 Oil in Prahova (880020069), WAL twin 880021138 | existing | | rtl_1904_a/b, rtl_1904_alt |
| 3 | yearly 1924 Tatarbunary and the Mining Law | existing | | rtl_1924_* |
| 4 | 880025216 The oil fields burn (P1, W) | 1916-1917 | war = yes, owns P_PLOIESTI, NOT controls P_BUCHAREST or rtl_ww_capital_lost | A: rtl_oil_burned; B: rtl_oil_captured |
| 5 | 880025280 An oil peak | 1936-1938 | owns P_PLOIESTI | text by rtl_oil_burned / rtl_oil_captured |

The 1916 row proposes "-oil RGO for years". Without a province modifier in the base, use a country-level malus (treasury, an existing negative modifier) instead. Never remove the economic_boom of yearly 1904.

### 4.9 Bessarabia and the USSR: 1872 -> 1934 (thread BES)

1. Before 1918 (news, N, NOT owns P_CHISINAU): 880025178 Kishinev pogrom (1903, S; A: rtl_bes_refugees) -> extra 880024025 (1905) -> 880025185 'Basarabia' (1906; reads rtl_ex_bessmove05; A: rtl_bes_press_help) -> 880025188 'Basarabia' closed (1907; **hard**: rtl_nx_185_done) -> 880025195 zemstvo schools (1909) -> 880025202 centenary (1912) -> extra 880024028 Moldavian Democratic Republic (1917).
2. 1918: 880025223 Into Bessarabia (P1; NOT owns P_CHISINAU, rtl_ex_sfatul17; A: rtl_bes_intervened) -> yearly 1918.
3. After the transfer (O, owns P_CHISINAU): 880025231 Khotyn uprising (1919; harder without rtl_bes_intervened), 880025232 Bender uprising (1919), 880025238 Bessarabian treaty (1920; prestige bonus with rtl_bes_intervened), 880025248 Vienna conference (1924), yearly 1924 Tatarbunary, 880025250 MASSR (1924), 880025260 Litvinov protocol (1929; A: rtl_sov_protocol), 880025269 Riga talks (1932), 880025272 relations with Moscow (1934; text by rtl_sov_protocol).

Divergence: if Romania never gets Bessarabia, part 3 is silent and so is the USSR track. If Romania owned Bessarabia before 1918, parts 1 and 2 are silent and part 3 starts on its dates. Southern Bessarabia (880025102) is separate (3.C).

### 4.10 Aromanian question: 1905 -> 1913 (thread ARO)

880025182 Aromanian millet (P1; ROM, `is_vassal = no`, 1905-1907; A: rtl_arom_defended; B: rtl_arom_appeased) -> yearly 1912 and 1913 (Peace of Bucharest) -> 880025204 Schools for the Aromanians (1913-1915; **hard**: rtl_1913_done and rtl_nx_182_done; option A stronger after rtl_arom_defended, AI prefers B after rtl_arom_appeased). If yearly 1913 option B was chosen (rtl_1913_b), 880025204 should use the alternative wording: Romania was not at the peace table as a victor.

### 4.11 Aviation: 1910 -> 1913 (thread AV)

880025196 Vlaicu takes off (1910-1912; A: rtl_aviation) -> 880025201 Vlaicu at Aspern (1912-1913; **hard**: rtl_aviation) -> 880025203 Vlaicu dies (1913-1914; **hard**: rtl_aviation). The existing yearly 1910 (Coanda, rtl_1910_a/b) is independent; open question whether rtl_1910_a should also unlock the thread. Never united: the existing 1910 has WAL/MOL twins (880021150/151); the new rows are ROM-only (R). Making 880025196 WAL/ROM (Vlaicu flew in Bucharest) would carry the thread into a disunited Wallachia.

### 4.12 Economy (thread ECO)

880025008 Balta Liman commercial treaty (1838) -> 880025047 higher tariff (1850) -> yearly 1874 Customs Law -> 880025105 Vienna crash (1873) -> 880025138 Customs war (1886, P1; A: rtl_eco_protection) -> 880025141 Encouraging national industry (1887, P1; cheaper with rtl_eco_protection; A: rtl_eco_industry_law) -> 880025149 Going on gold (1890; needs rtl_1867_a, which yearly 1867 option A or decision rtl_dec_adopt_leu sets; A: rtl_eco_gold) -> 880025173 Carp's austerity (1900; rtl_1899_done) -> 880025180 1904 tariff (stronger with rtl_eco_protection or rtl_eco_industry_law) -> 880025183 debt conversion (1905) -> 880025242 one currency (1921; owns a new province) -> 880025261 stabilising the leu (1929, P1; bonus with rtl_1880_a and rtl_eco_gold; A: rtl_eco_stab_loan) -> yearly 1929 -> 880025266 Marmorosch Blank (1931, P1; rtl_1929_done; A: rtl_eco_bank_rescued) -> 880025267 sacrifice curves (deeper with rtl_eco_bank_rescued or rtl_eco_stab_loan) -> 880025268 (4.3). D rows (broadened tags): 880025105, 880025120, 880025138, 880025141, 880025149, 880025180, 880025193, 880025261, 880025266.

If neither yearly 1867 A nor the leu decision happened, 880025149 does not fire (**hard** gate on rtl_1867_a), because a gold standard without a national currency makes no sense.

### 4.13 Dobruja (thread DOB)

880025118 Into Dobruja (1878; owns 674, rtl_1878_done; A: rtl_dob_gentle, B: rtl_dob_colonists) -> 880025121 Dobruja law (1880; **hard**: rtl_nx_118_done; A: rtl_dob_special_regime, B: rtl_dob_full_rights) -> decisions rtl_dec_cernavoda_bridge and rtl_dec_port_of_constanta (existing) -> 880025175 Black Sea wave (1901, owns 674) -> 880025205 Settling the Quadrilateral (1913; owns P_SILISTRA, rtl_1913_done; variant by all four DOB flags) -> 880025207 Tsar at Constanta (1914; owns 674).

880025118 option B ("settle Romanian colonists, +Romanian pops") cannot move pops within the flavour policy; rewrite it as plurality and militancy effects (open question 9.1).

### 4.14 The left and labour (thread LEFT)

880025145 Socialists in parliament (1888; A: rtl_left_tolerated; PRE to yearly 1893) -> yearly 1893 -> 880025169 The 'Generous Ones' (1899; bonus with rtl_left_tolerated) -> 880025193 Orleanu law (1909) -> 880025194 Shots at Bratianu (1909; **hard**: rtl_nx_193_done; date to verify) -> 880025211 Galati shooting (1916) -> 880025220 Rakovsky freed (1917, W) -> 880025228 Typographers' strike (1918) -> extra 880024007 general strike (1920) -> 880025239 Bomb in the Senate (1920; A: rtl_left_crackdown) -> extra 880024008 Communist Party (1921) -> 880025245 Dealul Spirii trial (1922; needs rtl_ex_pcr21; bonus with rtl_left_crackdown) -> 880025271 Ploughmen's Front (1933) -> yearly 1933.

### 4.15 Centralisation and regions: 1862 -> 1866 -> 1920 -> 1929 (thread CEN)

880025070 Focsani commission (A: rtl_un_focsani) and 880025059 / 880025068 (rtl_un_unionist_press) -> 880025077 One parliament (A: rtl_cen_1862, B: rtl_cen_regional; easier with rtl_un_focsani) -> 880025086 Iasi separatists (1866; sooner with rtl_cen_1862) -> ... -> 880025227 Directing Council (rtl_tr_council / rtl_tr_centralised) -> 880025237 end of regional councils (A: rtl_cen_1920) -> 880025262 regional directorates (1929; reads rtl_cen_1920, rtl_tr_council, rtl_cen_regional).

### 4.16 Culture and the Kogalniceanu thread (thread CUL)

880025002 Iasi conservatory (A: rtl_iasi_conservatory) -> 880025012 writers run the theatre (needs rtl_ex_dacia or rtl_iasi_conservatory) -> yearly 1846 national theatre -> 880025074 arts and music in Iasi (1860). Kogalniceanu: 880025005 (sets rtl_kogalniceanu on either option, as the row asks) -> 880025018 lecture (1843) -> 880025021 Propasirea (1844) -> 880025151 Kogalniceanu dies (1891, text varies). Paris students: 880025024 (A: rtl_paris_students) -> 880025037 'Awaken, Romanian!' and 880025044 Balcescu's plan (bonus). Other culture rows are standalone (class RM where regional, so they also fire in a never-united game).

### 4.17 New chain ww1b: 1916 campaign (thread WW1)

880025212 Battle of Sibiu (start; MTTH 1 month; window 1916-1917; `war = yes`, P_CLUJ owner at war with ROM, rtl_1916_done, NOT rtl_ch_ww1b_started; morale bonus if rtl_ww_unionist_rallies) -> 880025213 Flamanda (C, +20 days) -> 880025214 Targu Jiu (C, +30 days; absorbs 880025222 Teodoroiu falls as an epilogue line) -> rtl_ch_ww1b_done. 880025215 (Bucharest) is not a chain step: it fires only if the capital is actually lost, whether or not ww1b ran.

The existing ww1 chain (Turtucaia -> Typhus -> Treasure) runs in parallel. In a full historical run that is up to six war events in late 1916, which keeps 1916 at about nine events (2.7).

### 4.18 Union chain u1918 (thread U18)

Described in 3.E. Order: 880025224 -> 880025225 (C) -> yearly 1918 -> 880025227 -> 880025237 -> 880025262; Banat 880025226 -> 880025233 -> 880025240; Bessarabia 880025223 -> 880025231/232 -> 880025238; Pokuttya 880025235 (controls the Pokuttya province, id to look up; P3, drop if the base map has no such province).

### 4.19 Proposed glue events (not in the table, optional)

| Id | Title | Window | Needs | Purpose |
|---|---|---|---|---|
| 880028001 | The promise remembered | 1923-1925 | rtl_land_promise and NOT rtl_1921_a | closes the loop if the 1921 reform was refused or skipped |
| 880028002 | Bucharest regained | 1918-1920 | rtl_ww_capital_lost and controls P_BUCHAREST | gives the occupied-capital branch an end |
| 880028003 | Transylvania is already ours | 1918-1919 | owns P_CLUJ, NOT rtl_nx_224_done, rtl_1918_done | replaces the union narrative after an early conquest |

Count: 18 sub-chains (4.1-4.18), of which 3 are new triggered-only chains (tr1848, ww1b, u1918), plus 3 optional glue events.

---

## 5. Proposed flag dictionary

All flags below are **global** (`set_global_flag`), are **never cleared**, and are read with `has_global_flag`. Global flags are chosen because the existing mod uses global flags throughout, and because a tag switch (GFM: URP -> ROM) may not carry country flags over (not verified, but global flags avoid the question).

### 5.1 Flag families

| Family | Set by | Read by | Notes |
|---|---|---|---|
| `rtl_nx_NNN_done` | both options of row 880025NNN | the row itself (repeat guard) and any follow-up listed in Appendix A | 281 flags, one per row |
| `rtl_nx_NNN_a`, `rtl_nx_NNN_b` | option A / option B of row 880025NNN | follow-ups (for example rtl_nx_155_a by 880025181); future consequence events | 562 flags; cheap, keeps the yearly convention |
| `rtl_nx_NNN_alt`, `_alt_a`, `_alt_b` | WAL/MOL mirrors 880026NNN / 880027NNN | the ROM version (`NOT rtl_nx_NNN_alt`) and follow-ups | only for the 3 mirror pairs: 131, 143, 146 |
| `rtl_ch_tr1848_started`, `rtl_ch_tr1848_done` | 880025033 / 880025043 | steps 880025034, 880025038, 880025043 | new chain |
| `rtl_ch_ww1b_started`, `rtl_ch_ww1b_done` | 880025212 / 880025214 | steps 880025213, 880025214 | new chain |
| `rtl_ch_u1918_started`, `rtl_ch_u1918_done` | 880025224 / 880025225 | step 880025225; 880028003 | new chain |
| `rtl_gl_<n>_done` | glue events 880028001-003 | the same event | optional |

The chain flags follow the existing pattern `rtl_ch_<chain>_s<step><A/B>` for the option of each step as well, for symmetry with the old chains (not read by anything yet).

### 5.2 Semantic flags (73)

| Flag | Meaning | Set by (row, option) | Read by (rows) |
|---|---|---|---|
| `rtl_arom_appeased` | Athens calmed | 880025182 B | 880025204 |
| `rtl_arom_defended` | Aromanian millet defended | 880025182 A | 880025204 |
| `rtl_aviation` | aviation funded | 880025196 A | 880025201, 880025203 |
| `rtl_balcescu_mediation` | Balcescu mediation backed | 880025044 A | 880025045 |
| `rtl_banat_partition` | Banat partition accepted | 880025226 B | 880025233, 880025240 |
| `rtl_banat_whole` | claim to the whole Banat pressed | 880025226 A | 880025233, 880025240 |
| `rtl_bes_intervened` | army sent into Bessarabia in 1918 | 880025223 A | 880025231, 880025238 |
| `rtl_bes_press_help` | Basarabia newspaper helped | 880025185 A | 880025188 |
| `rtl_bes_refugees` | Kishinev refugees admitted | 880025178 A | 880025250 |
| `rtl_blaj_exiles` | Blaj teachers given posts across the mountains | 880025019 A | 880025050 |
| `rtl_carpathian_links` | Transylvanian scholars welcomed (soft bonus only) | 880025003 A | 880025007 |
| `rtl_cen_1862` | administration centralised in 1862 | 880025077 A | 880025086 |
| `rtl_cen_1920` | regional councils abolished in 1920 | 880025237 A | 880025262 |
| `rtl_cen_regional` | regional councils kept in 1862 | 880025077 B | 880025262 |
| `rtl_church_autonomy` | church independence pressed in 1864 | 880025082 A | 880025103 |
| `rtl_dip_lean_russia` | leaned to Russia in the Bosnian crisis | 880025191 B | 880025207 |
| `rtl_dip_tsar_welcome` | Tsar welcomed at Constanta | 880025207 A | 880025209 |
| `rtl_dob_colonists` | colonisation of Dobruja | 880025118 B | 880025205 |
| `rtl_dob_full_rights` | full rights in Dobruja | 880025121 B | 880025205 |
| `rtl_dob_gentle` | gentle integration of Dobruja | 880025118 A | 880025205 |
| `rtl_dob_special_regime` | special regime for Dobruja | 880025121 A | 880025205 |
| `rtl_dq_commission_coop` | cooperated with the Danube Commission | 880025062 A | 880025124 |
| `rtl_dq_commission_defiant` | insisted on Danube sovereignty in 1856 | 880025062 B | 880025124 |
| `rtl_dq_compromise` | compromised on the Danube (1881) | 880025124 B | 880025128, 880025138 |
| `rtl_dq_defiant` | defied Vienna on the Danube (1881) | 880025124 A | 880025128, 880025138 |
| `rtl_dq_london_accepted` | accepted the London Danube decisions | 880025128 B | 880025138 |
| `rtl_dq_london_refused` | refused the London Danube decisions | 880025128 A | 880025131, 880025138 |
| `rtl_eco_bank_rescued` | Marmorosch Blank rescued | 880025266 A | 880025267 |
| `rtl_eco_gold` | gold standard adopted | 880025149 A | 880025261 |
| `rtl_eco_industry_law` | industry encouragement law passed | 880025141 A | 880025180, 880025266 |
| `rtl_eco_protection` | protectionist line in the customs war | 880025138 A | 880025141, 880025180 |
| `rtl_eco_stab_loan` | 1929 stabilisation loan taken | 880025261 A | 880025266, 880025267 |
| `rtl_fp_braila` | Braila was made a free port | 880025001 A | 880025062, 880025131 |
| `rtl_fp_galati` | Galati was made a free port | 880025004 A | 880025062, 880025131 |
| `rtl_fr_lenient` | far right treated leniently at least once | 880025243 B, 880025246 B, 880025247 B, 880025249 B | 880025251, 880025279 |
| `rtl_fr_repressed` | far right repressed at least once | 880025243 A, 880025246 A, 880025247 A, 880025249 A, 880025256 A, 880025276 A, 880025278 A, 880025281 A | 880025251, 880025279 |
| `rtl_iasi_conservatory` | Iasi conservatory funded | 880025002 A | 880025012 |
| `rtl_jq_order` | authorities protected the Jewish community at least once | 880025087 A, 880025090 B, 880025102 A, 880025155 B | 880025181 |
| `rtl_jq_restrictive` | a restrictive measure against Jews was enacted at least once | 880025087 B, 880025090 A, 880025109 A, 880025123 A, 880025155 A, 880025157 A, 880025168 A | 880025181, 880025243 |
| `rtl_kogalniceanu` | Kogalniceanu thread started | 880025005 A or B | 880025018, 880025021, 880025151 |
| `rtl_land_promise` | King promised land to the soldiers | 880025218 A | 880025234, 880025268 |
| `rtl_land_promise_withheld` | no promise made | 880025218 B | 880025268 |
| `rtl_left_crackdown` | crackdown on the left in 1920 | 880025239 A | 880025245 |
| `rtl_left_tolerated` | socialist deputies tolerated | 880025145 A | 880025169 |
| `rtl_oil_burned` | oil fields destroyed | 880025216 A | 880025280 |
| `rtl_oil_captured` | oil fields left to the enemy | 880025216 B | 880025280 |
| `rtl_oil_early` | early oil digging encouraged | 880025067 A | 880025216 |
| `rtl_paris_students` | Paris scholarships funded | 880025024 A | 880025037, 880025044 |
| `rtl_pq_1888_crushed` | 1888 rising crushed | 880025143 A | 880025146 |
| `rtl_pq_land_leased` | 1889 land leased to big tenants | 880025146 B | 880025218 |
| `rtl_pq_land_promised` | land sales promised in 1888 | 880025143 B | 880025146 |
| `rtl_pq_land_sold` | 1889 land sold in small lots | 880025146 A | 880025160, 880025164 |
| `rtl_pq_small_lots` | large-lot sales stopped | 880025164 A | 880025268 |
| `rtl_pq_young_couples` | land allotted to young couples (1879) | 880025120 A | 880025143 |
| `rtl_sanstefano_defiant` | army withdrawn to Oltenia against Russia in 1878 | 880025117 A | 880025207 |
| `rtl_sanstefano_yield` | yielded to Russia in 1878 | 880025117 B | 880025191 |
| `rtl_sov_protocol` | Litvinov protocol signed | 880025260 A | 880025272 |
| `rtl_tr_arad_firm` | no compromise at Arad | 880025225 A | 880025227 |
| `rtl_tr_autonomy` | autonomy accepted at Arad | 880025225 B | 880025227 |
| `rtl_tr_blaj1848` | Blaj assembly hailed | 880025033 A | 880025038 |
| `rtl_tr_centralised` | Transylvania centralised at once | 880025227 B | 880025237 |
| `rtl_tr_council` | Directing Council allowed to govern | 880025227 A | 880025237, 880025262 |
| `rtl_tr_legions` | volunteers crossed to Transylvania in 1848 | 880025038 A | 880025043, 880025045, 880025221 |
| `rtl_tr_popovici_sheltered` | Popovici sheltered | 880025154 A | 880025156 |
| `rtl_tr_students_backed` | students memorandum backed | 880025152 A | 880025154 |
| `rtl_tr_tribuna` | Tribuna subsidised | 880025133 A | 880025150 |
| `rtl_tr_vaida_backed` | Vaida declaration backed | 880025224 A | 880025221, 880025225 |
| `rtl_un_focsani` | Focsani commission used to unify laws | 880025070 A | 880025077 |
| `rtl_un_unionist_press` | unionist agitation favoured (two sources) | 880025059 A, 880025068 B | 880025077 |
| `rtl_ww_capital_lost` | Bucharest fell (historical record, not current state) | 880025215 both | 880025216, 880025218 |
| `rtl_ww_grain_to_berlin` | grain sold to Germany | 880025210 A | 880025216 |
| `rtl_ww_reform_iasi` | suffrage reform promised in Iasi | 880025219 A | 880025234 |
| `rtl_ww_unionist_rallies` | unionist rallies allowed | 880025209 A | 880025212 |

Every semantic flag has at least one reader. Option letters: "A or B" means both options set it.

### 5.3 Existing flags read by new rows (not changed)

| Existing flag | Read by |
|---|---|
| `rtl_1840_done` | 880025013 |
| `rtl_1843_done` | 880025029 |
| `rtl_1848_done` | 880025033, 880025037, 880025049 |
| `rtl_1849_done` | 880025045 |
| `rtl_1853_done` | 880025054, 880025056 |
| `rtl_1854_done` | 880025057 |
| `rtl_1856_done` | 880025062, 880025064 |
| `rtl_1857_done` | 880025068 |
| `rtl_1859_done` | 880025070, 880025071 |
| `rtl_1861_done` | 880025077 |
| `rtl_1863_done` | 880025082 |
| `rtl_1864_b` | 880025143 |
| `rtl_1867_a` | 880025149 |
| `rtl_1877_done` | 880025114, 880025115, 880025117 |
| `rtl_1878_done` | 880025118 |
| `rtl_1879_done` | 880025123, 880025155 |
| `rtl_1880_a` | 880025261 |
| `rtl_1892_done` | 880025154 |
| `rtl_1894_done` | 880025159 |
| `rtl_1899_done` | 880025170, 880025173 |
| `rtl_1902_done` | 880025181 |
| `rtl_1907_done` | 880025189 |
| `rtl_1913_done` | 880025204, 880025205 |
| `rtl_1916_done` | 880025212, 880025218 |
| `rtl_1918_done` | 880025227, 880025234 |
| `rtl_1921_a` | 880025268 |
| `rtl_1929_done` | 880025266, 880025267, 880025268 |
| `rtl_1933_a` | 880025276 |
| `rtl_1933_done` | 880025274 |
| `rtl_1935_done` | 880025281 |
| `rtl_ch_indep_done` | 880025113 |
| `rtl_ch_ww1_done` | 880025229 |
| `rtl_cq_7_done` | 880025143 |
| `rtl_dec_adopt_leu` | 880025149 |
| `rtl_ex_bessmove05` | 880025185 |
| `rtl_ex_dacia` | 880025012 |
| `rtl_ex_guard32` | 880025276 |
| `rtl_ex_natlaw68` | 880025091 |
| `rtl_ex_pardon95` | 880025177 |
| `rtl_ex_pcr21` | 880025245 |
| `rtl_ex_pnr05` | 880025187 |
| `rtl_ex_sfatul17` | 880025223 |
| `rtl_ex_sibiudiet63` | 880025084 |
| `rtl_ex_tisza10` | 880025197 |

No new row sets any existing flag (`rtl_<Y>_*`, `rtl_ch_*` of the old chains, `rtl_cq_*`, `rtl_ex_*`, `rtl_dec_*`). This rule keeps the decisions and consequences working exactly as now.

---

## 6. Conflicts, loops and pitfalls

### 6.1 Paying twice (decisions, consequences, existing events)

- Rows that touch a decision's ground: 880025074 (Iasi arts 1860) next to rtl_dec_universities (option B of yearly 1860): keep it, but do not give it the same research payout. 880025146 (1889 Land Act), 880025164, 880025218 next to rtl_dec_rural_law_1864 and rtl_dec_land_reform_1921: none of them may set rtl_1864_* or rtl_1921_* or pay a land reform. 880025149 (gold) and 880025261 (stabilisation) next to rtl_dec_adopt_leu and rtl_dec_national_bank: read their flags, do not add central_bank_established again. 880025207 and 880025175 next to rtl_dec_port_of_constanta / rtl_dec_cernavoda_bridge: flavour only. 880025050, 880025060 (schools 1851, 1855) next to rtl_dec_primary_schools_1864: must not change school reforms.
- 880025143 (1888 rising) against consequence 880023506 (needs rtl_1864_b, 1886-1888, "the unrest comes sooner"): in an rtl_1864_b game both can fire in 1888 and tell the same story. Either let 880025143 check rtl_cq_7_done and use a "the grievances explode" text with smaller effects, or shift 880023506's window to 1886-1887 (an edit to an existing event). Recommended: the first.
- 880025218 and consequence 880023511 (rtl_1907_b, early land reform 1909-1911): if 880023511 fired, the 1917 promise text should acknowledge the earlier programme.
- 880025113 (Rahova) is described as "a fourth step of the indep chain". Do not edit 880022402 to call it; attach it by `has_global_flag = rtl_ch_indep_done`, otherwise a missed call makes it unreachable.

### 6.2 Events that fire for a state that cannot exist (yet), or for the wrong tag

- GFM: every ROM-only new row must accept URP. The Cuza block (880025077-088), the independence block (880025108-123) and the Danube rows of 1881-1883 fall in the URP period. Without URP they never fire in GFM.
- HPM: union-process rows 880025064, 880025068, 880025069, 880025070 fire for ROM, which HPM has already formed in 1856. Their wording must fit.
- Rows tagged ROM whose content is pre-union or regional (880025079 Costangalia is ROM in the table but region Moldavia) are fine as ROM; class RM rows are tagged MOL/ROM or WAL/ROM so that they also reach the surviving principality.
- 880025102 (Ismail, 1872) needs Romanian southern Bessarabia; 880025205 needs Southern Dobruja; 880025235 needs a Pokuttya province. If the base map lacks these, the rows never fire and should be dropped.
- 880025088 and 880025108 assume Ottoman suzerainty: `is_vassal = yes`. 880025117, 880025182, 880025191 assume independence: `is_vassal = no`.

### 6.3 Mutually exclusive options and double effects

- 880025219 (1917 suffrage in Iasi) and 880025234 (1919 universal suffrage) and yearly 1923 (constitution): only one of them may change a voting reform. Recommended: none changes reforms (flavour only), or only 880025219, with 880025234 reading rtl_ww_reform_iasi and paying a reduced effect.
- 880025225 option B (accept autonomy) followed by 880025227 option B (centralise at once) is contradictory. 880025227 must read rtl_tr_autonomy and, in that case, offer "honour the autonomy" versus "revoke it" with matching penalties.
- 880025077 option B (keep regional councils) and 880025086 (Iasi separatists): if regional councils were kept, the separatist rising should be weaker (longer MTTH), not absent.
- 880025237 (1920 centralise) and 880025262 (1929 decentralise) are sequential, not exclusive; 880025262 must not refund what 880025237 took.
- 880025155 option B drops the oath in 1892; 880025181 (oath abolished 1904) must then not fire (**hard** gate on rtl_nx_155_a).

### 6.4 Existing events that ignore the game state (optional retrofits)

These are changes to shipped events. They are listed separately because they alter the released mod's behaviour; each is an open question (9.2).

| Id | Change | Why |
|---|---|---|
| R1 | 880020081 (yearly 1916) and 880022600 (ww1 chain step 1): add `war = yes` | a neutral Romania otherwise gets the 1916 war story and Turtucaia |
| R2 | 880020043 (yearly 1878): add `is_vassal = no` and the soft gate of 6.9 for 880025117 | vassal Romania otherwise gets the Berlin recognition story |
| R3 | 880020083 (yearly 1918), 880020084 (1919), 880020085 (1920): add `owns = P_CLUJ` or an alternative text event | the Great Union otherwise fires without the union |
| R4 | rtl_dec_land_reform_1921: lower cost, or AI factor up, if rtl_land_promise | lets the 1917 promise matter mechanically |
| R5 | extras 880024020-880024028 (ROM-only news): broaden to WAL/MOL/ROM | consistency with the new news rows in a never-united game |

### 6.5 Circular dependencies and races

- No new row reads a flag that a later row sets, with one deliberate exception: the soft gates in 6.9, where an existing yearly event waits for a new pre-step. Those must always include a fallback year (`OR = { has_global_flag = rtl_nx_117_done year = 1879 }`), never a pure flag, or the two can wait on each other forever (the yearly waits for the pre-step and the pre-step's own trigger contains `NOT rtl_1878_done`).
- Shared WAL/MOL rows with a global done flag are a race when both principalities exist. That is acceptable for news and P3 flavour. For the three mirror pairs (131, 143, 146) each principality gets its own event, so there is no race.
- Two rows must not both gate on each other's `_done` with `NOT` (A fires only if B has not, and B only if A has not). None of the proposed links do this; keep it that way when adding variants.

### 6.6 Overlap rows to merge rather than add

| Row | Recommendation |
|---|---|
| 880025025 Magazin Istoric | an option text inside yearly 1845, or drop |
| 880025032 Cismigiu Gardens | follow-up of yearly 1847 (rtl_1847_done) or drop |
| 880025035 Shots at Mihalt, 880025036 Lugoj assembly | fold into 880025034 (tr1848 step 2) |
| 880025076 February Patent | same patent as extra 880024017; drop or merge |
| 880025147 Creanga dies | second paragraph of yearly 1889 and of disunited 880021109 |
| 880025222 Teodoroiu falls | epilogue of 880025214 |
| 880025240 Banat divided | epilogue of 880025226 or drop (yearly 1920 covers Trianon) |
| 880025057 Russians withdraw | keep as a follow-up of yearly 1854 (rtl_1854_done), not a new crisis |
| 880025127 + 880025132 | one 2-step pair (1882 then 1884), 880025132 reading rtl_nx_127_done |

Merging into existing events means editing shipped localisation; the alternative "follow-up event" keeps the old files untouched.

### 6.7 Removing or stacking modifiers

- Only 880025131 proposes removing a modifier. Do not remove anything another event may have set (4.1). Rule: no new row uses `remove_country_modifier`.
- Re-adding a timed modifier that is already active (military_reform in 1912, 1913, 1914, 1916; economic_boom in many years) refreshes it rather than stacking, so new rows near those years gain nothing from it. Prefer one-off effects (treasury, research_points, prestige) in those years. This refresh behaviour should be confirmed in game.

### 6.8 News for the wrong country, and owner-side mirrors

- N rows fire only for WAL/MOL/ROM/URP and only while the region is foreign (3.E). A news row must never fire for the state that owns the region.
- Optional owner-side mirrors (the Hungarian or Austrian view of Blaj 1848, the Memorandum and so on) should be triggered by `owns = P_CLUJ` and `NOT = { primary_culture = romanian }`, not by AUS/HUN/KUK tags, which are unverified. They would be a separate file and a separate decision (9.8).
- Relations effects towards "Austria" must target the actual owner of the province, not a fixed tag; if a fixed tag is used it must be confirmed in both bases and guarded with `exists`.

### 6.9 Pre-steps of existing yearly events

Eight rows are marked PRE (880025017, 880025069, 880025083, 880025117, 880025127, 880025142, 880025145, 880025224). Yearly events fire on average four months into their year, so a same-year pre-step usually loses the race. Options:

1. Move the pre-step's window to the year before (880025069 in 1858, 880025083 in 1865, 880025142 in 1887, 880025145 in 1888) with `NOT rtl_<Y>_done`. Cleanest; recommended for these four.
2. Reframe as a follow-up that reads `rtl_<Y>_done` (880025017 "the Russian inquiry that led to the deposition", told after the event). Recommended for 880025017.
3. Soft-gate the existing yearly event: add `OR = { has_global_flag = rtl_nx_NNN_done year = Y+1 }` to its trigger (an edit to a shipped event). Recommended only for 880025117 (San Stefano before Berlin), where the order is the story.
4. 880025224 and 880025127 are chain or pair starts, not true pre-steps; no gate needed.

### 6.10 HPM and GFM mismatches, base files, unverified tags

- Tag lists: every ROM must be ROM/URP in GFM; every `NOT exists ROM` must also have `NOT exists URP` in GFM. Generate both versions from one source with the build script, as was done for the existing files.
- Localisation filename prefixes differ (000_ for HPM, 00000_ for GFM).
- New event modifiers would require overriding `common/event_modifiers.txt` in each base (a full-file override in Victoria 2), breaking the "no base file overridden" property and the compatibility with base updates. Avoid in phase 1-4.
- Foreign tags (AUS, HUN, KUK, RUS, SOV, TUR, BUL, SER, YUG, GRE, POL, CZH, FRA, ENG/UK, GER, ITA, USA) are unverified in both bases. Note that the rows write "UK"; in Victoria 2 the British tag is normally ENG.
- Province ids other than 674 are unverified and may differ between the bases.

### 6.11 Triggered-only events with no caller

- Only six new rows are triggered-only (880025034, 880025038, 880025043, 880025213, 880025214, 880025225). Each has exactly one caller, and the caller calls it from **both** options.
- If a chain start is gated on something that can fail (for example 880025212 needs a war with the owner of P_CLUJ), its steps are simply never called; that is correct. But never make a step depend on a state that can change during its delay (a step re-checking `war = yes` after 30 days could silently end the chain if peace came). Keep step triggers to tag + `rtl_ch_<c>_started` + opt-out, like the existing chains.
- The quality gate should list every `is_triggered_only` id and confirm at least one `country_event = { id = ... }` call to it.

### 6.12 Pile-ups and late firing

- See 2.7. Use three-year windows for new rows, two for news, one for war rows. Spread same-year P3 rows over 4-8 month MTTH.
- After the user's Keep/Change/Drop review, recount events per year against the cap of ten.

### 6.13 Low confidence and sensitive rows

- Low confidence: 880025010 (1839 conspiracy), 880025102 (1872 Ismail riots), 880025199 (1911 tramway affair). Verify or drop before coding.
- Dates to verify (Med): 880025078, 880025083, 880025090, 880025194, 880025206.
- Sensitive: 20 rows (class S). Phase 5 only, after the wording decision (9.5). Contested casualty figures must be given as ranges with both historiographies (880025039, 880025043, 880025086, 880025230, 880025236).

---

## 7. Dependency maps

Grey boxes are existing events, decisions or flags; white boxes are new rows; dashed boxes are optional glue events. Edge labels are the flags or conditions that link them. Soft links (text or effect variants only) are drawn with dotted arrows.

### 7.1 Principalities and 1848 (1836-1855)

```mermaid
flowchart LR
  classDef ex fill:#d9d9d9,stroke:#555
  E1840["880020005 yearly 1840 Filipescu"]:::ex
  E1843["880020008 yearly 1843"]:::ex
  E1848["880020013 yearly 1848"]:::ex
  C1848w["chain 1848w 880022000-003"]:::ex
  C1848m["chain 1848m 880022100-102"]:::ex
  E1849["880020014 yearly 1849"]:::ex
  E1853["880020018 yearly 1853"]:::ex
  EXD["880024001 extra Dacia Literara"]:::ex
  N002["880025002 Iasi conservatory"]
  N012["880025012 writers run theatre"]
  N003["880025003 scholars cross Carpathians"]
  N007["880025007 Gazeta de Transilvania"]
  N013["880025013 manifesto"]
  N019["880025019 trouble at Blaj"]
  N050["880025050 school inspector 1851"]
  N024["880025024 Paris students"]
  N037["880025037 Awaken Romanian"]
  N029["880025029 church Roma"]
  N030["880025030 corvee refused"]
  N049["880025049 tenants law"]
  N033["880025033 tr1848 s1 Blaj"]
  N034["880025034 tr1848 s2 Cluj diet"]
  N038["880025038 tr1848 s3 legions"]
  N043["880025043 tr1848 s4 Apuseni"]
  N044["880025044 Balcescu plan"]
  N045["880025045 Russian armies"]
  N054["880025054 / 056 Oltenita, Cetate"]
  E1840 -->|rtl_1840_done| N013
  E1843 -->|rtl_1843_done| N029
  N002 -.->|rtl_iasi_conservatory| N012
  EXD -.->|rtl_ex_dacia| N012
  N003 -.->|rtl_carpathian_links| N007
  N019 -.->|rtl_blaj_exiles| N050
  N024 -.->|rtl_paris_students| N037
  N024 -.->|rtl_paris_students| N044
  E1848 -->|rtl_1848_done| C1848w
  E1848 -->|rtl_1848_done| C1848m
  E1848 -->|rtl_1848_done| N033
  E1848 -->|rtl_1848_done| N037
  N030 -.->|rtl_nx_030_a or b| N049
  E1848 -->|rtl_1848_done| N049
  N033 -->|call +40d| N034
  N034 -->|call +120d| N038
  N038 -->|call +240d| N043
  N038 -.->|rtl_tr_legions| N045
  N044 -.->|rtl_balcescu_mediation| N045
  E1849 -->|rtl_1849_done| N045
  E1853 -->|rtl_1853_done| N054
```

### 7.2 Union, Cuza and independence (1856-1881)

```mermaid
flowchart LR
  classDef ex fill:#d9d9d9,stroke:#555
  E1856["880020021 yearly 1856"]:::ex
  E1857["880020022 yearly 1857"]:::ex
  E1859["880020024 yearly 1859"]:::ex
  E1861["880020026 yearly 1861"]:::ex
  E1866["880020031 yearly 1866"]:::ex
  E1877["880020042 yearly 1877"]:::ex
  CIND["chain indep 880022400-402"]:::ex
  E1878["880020043 yearly 1878 Berlin"]:::ex
  P674["owns 674 Dobruja"]:::ex
  N059["880025059 Steaua Dunarii"]
  N068["880025068 regencies"]
  N069["880025069 elections, window 1858"]
  N070["880025070 Focsani"]
  N077["880025077 one parliament"]
  N083["880025083 market riot, window 1865"]
  N086["880025086 Iasi separatists"]
  N113["880025113 Rahova"]
  N116["880025116 Smardan"]
  N117["880025117 San Stefano"]
  N118["880025118 into Dobruja"]
  N121["880025121 Dobruja law"]
  N205["880025205 Quadrilateral 1913"]
  N207["880025207 Tsar at Constanta 1914"]
  N191["880025191 Bosnian crisis 1908"]
  E1857 -->|rtl_1857_done| N068
  N059 -.->|rtl_un_unionist_press| N077
  N068 -.->|rtl_un_unionist_press| N077
  E1859 -->|rtl_1859_done| N070
  N069 -.->|before| E1859
  N070 -.->|rtl_un_focsani| N077
  E1861 -->|rtl_1861_done| N077
  N077 -.->|rtl_cen_1862 shorter MTTH| N086
  N083 -.->|before| E1866
  E1877 -->|rtl_1877_done| CIND
  CIND -->|rtl_ch_indep_done or war_with TUR| N113
  N116 -.->|rtl_nx_116_done| N117
  N113 -.->|rtl_nx_113_done| N117
  E1877 -->|rtl_1877_done, is_vassal = no| N117
  N117 -->|soft gate, fallback 1879| E1878
  E1878 -->|rtl_1878_done| N118
  P674 --> N118
  N118 -->|rtl_nx_118_done| N121
  N118 -.->|rtl_dob_*| N205
  N121 -.->|rtl_dob_*| N205
  N117 -.->|rtl_sanstefano_defiant| N207
  N117 -.->|rtl_sanstefano_yield| N191
  N191 -.->|rtl_dip_lean_russia| N207
```

### 7.3 Peasant question and land (1847-1932)

```mermaid
flowchart TD
  classDef ex fill:#d9d9d9,stroke:#555
  classDef gl fill:#ffffff,stroke:#555,stroke-dasharray: 5 5
  N030["880025030 corvee 1847"]
  E1848["880020013 yearly 1848"]:::ex
  N049["880025049 tenants 1851"]
  E1864["880020029 yearly 1864 / rtl_dec_rural_law_1864 / 880021058-059"]:::ex
  N120["880025120 young couples 1879"]
  CQ7["880023506 grievances 1886-88"]:::ex
  N143["880025143 1888 rising + WAL/MOL mirrors"]
  N146["880025146 Land Act 1889 + mirrors"]
  N160["880025160 loan bank 1894"]
  N164["880025164 no large lots 1896"]
  E1907["880020072 yearly 1907 + chain rev1907 + 880021144-145"]:::ex
  CQ12["880023511 early land reform"]:::ex
  N189["880025189 Iorga accused"]
  N218["880025218 King's promise 1917"]
  E1921["880020086 yearly 1921 / rtl_dec_land_reform_1921"]:::ex
  G1["880028001 promise remembered"]:::gl
  N268["880025268 farm relief 1932"]
  N030 -.->|rtl_nx_030_*| N049
  E1848 -->|rtl_1848_done| N049
  E1864 -->|rtl_1864_b| CQ7
  E1864 -.->|rtl_1864_b shorter MTTH| N143
  N120 -.->|rtl_pq_young_couples| N143
  CQ7 -.->|rtl_cq_7_done changes text| N143
  N143 -->|rtl_nx_143_done or 1890| N146
  N143 -.->|rtl_pq_land_promised / rtl_pq_1888_crushed| N146
  N146 -.->|rtl_pq_land_sold| N160
  N146 -->|rtl_pq_land_sold, hard| N164
  E1907 -->|rtl_1907_b| CQ12
  E1907 -->|rtl_1907_done| N189
  N146 -.->|rtl_pq_land_leased| N218
  N218 -.->|rtl_land_promise| E1921
  N218 -->|rtl_land_promise and NOT rtl_1921_a| G1
  N218 -.->|rtl_land_promise / _withheld| N268
  E1921 -.->|rtl_1921_a| N268
  N164 -.->|rtl_pq_small_lots| N268
```

### 7.4 Transylvania, 1850-1918 (condensed)

```mermaid
flowchart LR
  classDef ex fill:#d9d9d9,stroke:#555
  X63["880024018 Diet of Sibiu"]:::ex
  N084["880025084 Cluj diet 1865"]
  X68["880024020 Nationalities Law"]:::ex
  N091["880025091 Blaj Pronouncement"]
  N126["880025126 Memorial 1882"]
  N133["880025133 Tribuna"]
  N150["880025150 Tribuna on trial"]
  N152["880025152 students memorandum"]
  E1892["880020057 yearly 1892 Memorandum"]:::ex
  N154["880025154 Replica"]
  N156["880025156 Popovici sentenced"]
  E1894["880020059 yearly 1894 trial"]:::ex
  N159["880025159 party dissolved"]
  X95["880024023 pardon"]:::ex
  N177["880025177 Ratiu dies"]
  X05["880024024 PNR elections"]:::ex
  N187["880025187 deputies 1906"]
  X10["880024027 Tisza"]:::ex
  N197["880025197 hard election"]
  N224["880025224 u1918 s1 Vaida"]
  N225["880025225 u1918 s2 Arad"]
  E1918["880020083 yearly 1918"]:::ex
  N227["880025227 Directing Council"]
  N237["880025237 end of councils 1920"]
  N262["880025262 directorates 1929"]
  X63 -->|rtl_ex_sibiudiet63| N084
  X68 -->|rtl_ex_natlaw68| N091
  N133 -.->|rtl_tr_tribuna| N150
  N152 -.->|rtl_tr_students_backed| N154
  E1892 -->|rtl_1892_done| N154
  N154 -->|rtl_nx_154_done| N156
  E1894 -->|rtl_1894_done| N159
  X95 -->|rtl_ex_pardon95| N177
  X05 -->|rtl_ex_pnr05| N187
  X10 -->|rtl_ex_tisza10| N197
  N224 -->|call +20d| N225
  E1918 -->|rtl_1918_done and owns P_CLUJ| N227
  N225 -.->|rtl_tr_arad_firm / rtl_tr_autonomy| N227
  N227 -->|rtl_nx_227_done| N237
  N237 -.->|rtl_cen_1920| N262
  N227 -.->|rtl_tr_council| N262
```

All N rows in this diagram also carry the owner test `NOT = { owns = P_CLUJ }` (or the relevant province); the u1918 start needs the owner of P_CLUJ at war.

### 7.5 Economy, Danube, free ports and oil

```mermaid
flowchart LR
  classDef ex fill:#d9d9d9,stroke:#555
  N001["880025001 Braila free port"]
  N004["880025004 Galati free port"]
  N053["880025053 Sulina silting"]
  E1856["880020021 yearly 1856"]:::ex
  N062["880025062 Danube Commission"]
  N124["880025124 Danube question 1881"]
  N128["880025128 London conference 1883"]
  N131["880025131 free ports close + mirrors"]
  N138["880025138 customs war 1886"]
  N141["880025141 industry law 1887"]
  E1867["rtl_1867_a: yearly 1867 A or rtl_dec_adopt_leu"]:::ex
  N149["880025149 gold 1890"]
  N180["880025180 tariff 1904"]
  E1880["rtl_1880_a: yearly 1880 A or rtl_dec_national_bank"]:::ex
  N261["880025261 stabilisation 1929"]
  E1929["880020094 yearly 1929"]:::ex
  N266["880025266 Marmorosch Blank"]
  N267["880025267 sacrifice curves"]
  N067["880025067 oil 1857"]
  E1904["880020069 yearly 1904 oil"]:::ex
  N216["880025216 oil fields burn 1916"]
  N280["880025280 oil peak 1936"]
  N001 -.->|rtl_fp_braila| N062
  N004 -.->|rtl_fp_galati| N062
  N053 -.->|rtl_nx_053_a| N062
  E1856 -->|rtl_1856_done| N062
  N001 -->|rtl_fp_braila| N131
  N004 -->|rtl_fp_galati| N131
  N062 -.->|rtl_dq_commission_*| N124
  N124 -->|rtl_nx_124_done or 1884| N128
  N128 -.->|rtl_dq_london_refused| N131
  N128 -.->|rtl_dq_london_*| N138
  N124 -.->|rtl_dq_defiant / compromise| N138
  N138 -.->|rtl_eco_protection| N141
  N138 -.->|rtl_eco_protection| N180
  N141 -.->|rtl_eco_industry_law| N180
  E1867 -->|hard| N149
  N149 -.->|rtl_eco_gold| N261
  E1880 -.-> N261
  E1929 -->|rtl_1929_done| N266
  N261 -.->|rtl_eco_stab_loan| N266
  N141 -.->|rtl_eco_industry_law| N266
  N266 -.->|rtl_eco_bank_rescued| N267
  N067 -.->|rtl_oil_early| N216
  E1904 -.-> N216
  N216 -.->|rtl_oil_burned / captured| N280
```

### 7.6 First World War and 1918

```mermaid
flowchart TD
  classDef ex fill:#d9d9d9,stroke:#555
  classDef gl fill:#ffffff,stroke:#555,stroke-dasharray: 5 5
  S0{"war state in 1916-1918"}
  N207["880025207 Tsar at Constanta"]
  N209["880025209 unionist campaign"]
  N210["880025210 grain to Berlin"]
  E1916["880020081 yearly 1916"]:::ex
  CWW1["chain ww1 880022600-602"]:::ex
  N212["880025212 ww1b s1 Sibiu"]
  N213["880025213 ww1b s2 Flamanda"]
  N214["880025214 ww1b s3 Targu Jiu"]
  N215["880025215 battle for Bucharest"]
  N216["880025216 oil fields"]
  N218["880025218 King's promise"]
  N219["880025219 reform in Iasi"]
  N220["880025220 Rakovsky / 221 Darnita"]
  G2["880028002 Bucharest regained"]:::gl
  N223["880025223 into Bessarabia"]
  X17["880024028 Sfatul Tarii"]:::ex
  N234["880025234 universal suffrage 1919"]
  S0 -->|war = no| N209
  S0 -->|war = no| N210
  N207 -.->|rtl_dip_tsar_welcome| N209
  E1916 -->|rtl_1916_done| CWW1
  S0 -->|P_CLUJ owner war_with ROM| N212
  E1916 -->|rtl_1916_done| N212
  N209 -.->|rtl_ww_unionist_rallies| N212
  N212 -->|call +20d| N213
  N213 -->|call +30d| N214
  S0 -->|NOT controls P_BUCHAREST| N215
  N215 -->|rtl_ww_capital_lost| N216
  N210 -.->|rtl_ww_grain_to_berlin| N216
  N215 -.->|rtl_ww_capital_lost shorter MTTH| N218
  S0 -->|war = yes| N218
  N218 -->|rtl_nx_218_done| N219
  S0 -->|Russia not at war with ROM| N220
  N215 -->|rtl_ww_capital_lost + controls P_BUCHAREST| G2
  X17 -->|rtl_ex_sfatul17 + NOT owns P_CHISINAU| N223
  N219 -.->|rtl_ww_reform_iasi reduces| N234
  N218 -.->|rtl_land_promise| N234
```

### 7.7 Interwar: far right and Bessarabia/USSR

```mermaid
flowchart LR
  classDef ex fill:#d9d9d9,stroke:#555
  JQ["rtl_jq_restrictive (1866-1898 rows)"]
  N243["880025243 numerus clausus"]
  N246["880025246 LANC"]
  N247["880025247 Vacaresti"]
  N249["880025249 Iasi court shots"]
  FL["rtl_fr_lenient / rtl_fr_repressed"]
  N251["880025251 acquitted"]
  N256["880025256 Oradea"]
  X32["880024012 Legion in parliament"]:::ex
  E1933["880020098 yearly 1933 + 880023513/514"]:::ex
  N274["880025274 Duca trial"]
  N276["880025276 Stelescu"]
  N278["880025278 murder in hospital"]
  N279["880025279 to Spain"]
  E1935["880020100 yearly 1935"]:::ex
  N281["880025281 Targu Mures"]
  B223["880025223 into Bessarabia"]
  B238["880025238 Bessarabian treaty"]
  B248["880025248 Vienna conf 1924"]
  E1924["880020089 yearly 1924 Tatarbunary"]:::ex
  B260["880025260 Litvinov"]
  B272["880025272 Moscow 1934"]
  JQ -.-> N243
  N243 --> FL
  N246 --> FL
  N247 --> FL
  N249 --> FL
  N249 -->|rtl_nx_249_done| N251
  FL -.-> N251
  N256 --> FL
  X32 -->|rtl_ex_guard32| N276
  E1933 -->|rtl_1933_done| N274
  E1933 -->|rtl_1933_a| N276
  N276 -->|rtl_nx_276_done| N278
  FL -.->|AI weights| N279
  E1935 -->|rtl_1935_done| N281
  B223 -.->|rtl_bes_intervened| B238
  B238 --> B248
  B248 --> E1924
  B260 -.->|rtl_sov_protocol| B272
```

The Bessarabian rows after 1918 all need `owns = P_CHISINAU`; the far-right rows need only ROM (and P_ORADEA / P_CLUJ for 880025256 / 880025281).

---

## 8. Suggested build order and tests

Every phase ends with the vic2-mod-quality-gate validator on **both** packages (HPM and GFM), and with a recount of events per year (2.7).

### Phase 0: groundwork (no events)

- Open the two base mods and fill in the placeholders: province ids for P_BRAILA, P_GALATI, P_BUCHAREST, P_IASI, P_PLOIESTI, P_CLUJ, P_SIBIU, P_TIMISOARA, P_ORADEA, P_SIGHET, P_CERNAUTI, P_CHISINAU, P_ISMAIL, P_SILISTRA and Pokuttya; confirm 674; confirm the tags for Austria / Hungary / Austria-Hungary / Russia / USSR / Ottomans / Britain; check whether southern Bessarabia changes hands in 1856 and 1878; check the voting-reform names; list the event modifiers each base defines.
- Extend the existing build script so that one source produces both HPM and GFM files (URP added, loc prefix changed).
- Record the user's Keep/Change/Drop column and the answers to section 9; drop rows accordingly (keep the ids).
- Test: the quality gate on the unchanged packages still passes; no id collisions in 880025000-880028999.

### Phase 1: the P1 spine (31 rows) and their flags

Rows (all 31 P1 ids): 880025007, 020, 033, 038, 062, 067, 086, 117, 118, 128, 132, 138, 141, 143, 146, 171, 182, 216, 218, 219, 223, 224, 225, 226, 227, 234, 237, 238, 241, 261, 266.

Because 880025038 is step 3 of tr1848, build the whole chain tr1848 in this phase (adds 880025034 and 880025043). 880025224/225 already form the whole u1918 chain. Add the WAL/MOL mirrors of 880025143 and 880025146, the semantic flags these rows set (section 5.2), and the soft gate on yearly 1878 if question 9.2 allows it. The third mirror pair (880025131, free ports) waits for phase 4 with the rest of the free-port thread.

Tests:

- Console preview of each new id with `event <id> ROM` (and `event <id> WAL` / `MOL` for D rows and mirrors).
- Historical run (observer, AI Romania, 1836-1936, at least two seeds): every P1 row fires once; no row fires for a non-Romanian tag; flags appear in the save file (Victoria 2 saves are plain text: search for the `rtl_` flags in the global flags block).
- Never-unite run (HPM: a save where the Crimean-war union decision does not fire, for example by editing a 1855 save to remove its trigger condition or by tag-switching to Wallachia and refusing union; GFM: the same with URP): 880025143/146 mirrors fire for both WAL and MOL; no R row fires.
- GFM URP run: URP exists in the 1860s-1870s; check that 880025086, 880025117 and 880025128 fire for URP.

### Phase 2: news pack (all class N rows, 69)

Tests:

- Historical run: news arrives within two years of its date and only while the region is foreign.
- Early-conquest run: edit a save around 1880 so that ROM owns P_CLUJ and P_TIMISOARA; Transylvanian and Banat news must stop, u1918 must not start, 880025227 must fire after rtl_1918_done.
- Never-unite run: news reaches WAL or MOL.

### Phase 3: chain extensions and gated rows

tr1848 (880025033-034-038-043), ww1b (880025212-213-214), u1918 (880025224-225), 880025113, 880025116, 880025215, 880025220, 880025221, the independence and Dobruja rows, and the Bessarabia rows after 1918.

Tests:

- 1848 run (as WAL and as MOL): chain tr1848 runs to rtl_ch_tr1848_done; no more than ten events in 1848.
- No-independence run: keep Romania a vassal past 1880 (edit the save before the Russo-Turkish war, or play Romania and refuse war). Check that 880025117, 880025118 and 880025182 do not fire and that 880025088 does.
- Entente WW1 run (player Romania declares war on the owner of Transylvania in 1916): ww1b fires; occupy-Bucharest sub-run (let the enemy take the capital) fires 880025215, 880025216, 880025218 and later 880028002 if retaken.
- Neutral WW1 run (player Romania stays neutral to 1919): 880025209/210 fire; no ww1b, 880025215 or 880025218; yearly 1916 and the ww1 chain behave as decided in 9.2 (R1).
- Central Powers run (Romania at war with Russia): 880025220/221 must not fire.
- No Greater Romania run (1919-1936 without Transylvania or Bessarabia): only R rows fire; no row mentions provinces Romania does not hold.

### Phase 4: P2/P3 flavour

All remaining P, R, RM and D rows not yet built, the merges of 6.6, and the glue events if wanted.

Tests: per-year count in a historical run; spot-check pile-ups in 1916-1920 with three-year windows.

### Phase 5: sensitive rows (20)

Only after the decisions of 9.5. Tests: text review by the user before any build; historical run to check that the restrictive options are never the profitable ones.

### Phase 6: optional retrofits and owner-side mirrors

R1-R5 of 6.4 and the owner mirrors of 6.8, if approved. Tests: regression run of the whole existing mod (207 events) in a historical game, comparing the list of fired events before and after.

---

## 9. Open questions for the user

1. **Flavour-only policy.** The README promises that nothing changes tags, borders or wars. Several rows propose province modifiers, pop movement, units, manpower, capital loss, reforms and relations with foreign tags. Keep the policy (rewrite those effects as flavour) or relax it (which effects are allowed)?
2. **Edits to shipped events.** May the plan change existing events: retrofits R1-R5 (war and ownership gates on 1916, 1918-1920 and the ww1 chain, vassal gate on 1878, cheaper 1921 decision after the promise, broader tags on the old news extras) and the soft gate on yearly 1878?
3. **Two principalities, one event.** When WAL and MOL both exist, should shared rows fire once (for whichever is first, as now) or once for each? This plan proposes mirrors only for 880025131, 880025143 and 880025146.
4. **Never-united coverage.** After 1862 the existing mod fires only 42 disunited events. Should more new rows (beyond the 15 D and 12 RM rows) reach WAL/MOL?
5. **Sensitive rows.** Include all 20, some, or none? If included, keep option A historical with AI 75%, or use 50/50? Are you happy with the rule that restrictive options must never be mechanically better?
6. **Central Powers branch.** Should there be an alternative text pack for a Romania that fights Russia in 1916-1918, or is silence (no war rows) acceptable?
7. **Bessarabia in 1918.** 880025223 needs a proxy for "Russia in chaos" that can only be tested in each base. Which base behaviour should it follow, and should it be news-only?
8. **Owner-side mirrors.** Do you want events for the Austrian/Hungarian/Russian owner of Romanian-inhabited provinces, or should the mod stay Romania-only?
9. **The 1848 cap.** Agree to fold 880025035 and 880025036 into 880025034, move 880025039 to phase 5 and 880025040 to an 1849 window, to stay within ten events in 1848?
10. **Low-confidence rows.** Drop 880025010, 880025102 and 880025199 unless verified?
11. **Ids and flags.** Keep the proposed ids as final ids (gaps allowed), and the flag scheme `rtl_nx_NNN_done / _a / _b` plus the 73 semantic flags?
12. **Aviation and Coanda.** Should option A of yearly 1910 (Coanda) also start the Vlaicu thread?
13. **Glue events.** Build 880028001-003 or not?

---

## 10. Independent review: corrections that override earlier sections

A second, separate planning agent reviewed this plan against the shipped files and the 281 rows. It rebuilt the id order the same way build.py does: all 281 appendix rows match on id, year, title and priority, and about 150 ids quoted in the text and diagrams also check out. Where this section disagrees with an earlier section, **this section wins**. Fold these changes in before any coding starts.

### 10.1 Facts about the shipped mod

1. **Chain AI weights (1.1).** They are not only 60/40 or 55/45. Steps use weights from 35/65 to 65/35 (for example 880022401 and 880022601 at 65/35, 880022002 and 880022302 at 40/60, 880022402 at 35/65, 880022501 at 50/50). Yearly events and extras use 75/25.
2. **What fires after 1862 for WAL/MOL (1.2).** It is not only the 42 disunited events. Extras 880024018-019 and all 12 decisions also accept WAL/MOL/ROM (+URP in GFM). The decisions carry `ai_will_do factor = 1`, so the AI takes them too.
3. **The `_a` and `_b` flags of a year can both be set (1.4).** A decision is hidden only by its own option flag, not by `rtl_Y_done`. So yearly option B followed by the decision sets both `rtl_Y_b` and `rtl_Y_a`. This happens for 1860, 1863, 1864, 1867, 1880, 1895, 1896, 1897 and 1921. To mean "the reform was refused", test `rtl_Y_b AND NOT rtl_Y_a`. Decision windows run up to 14 years past the date, so `rtl_Y_a` can appear late (for example `rtl_1921_a` in 1934). Apply this to 880025143 and to glue event 880028001.
4. **GFM chains (1.5 point 3).** No shipped chain is at risk: every GFM chain step already accepts both ROM and URP. New chains must follow the same rule (see 10.3 item 9).
5. **Disunited events set `_alt` flags, never `_done`.** Disunited events set only `rtl_Y_alt`, `rtl_Y_alt_a` and `rtl_Y_alt_b`. After 1861 the yearly events and extras 880024020-028 are ROM only. So WAL/MOL rows whose hard gate is a post-1861 `rtl_Y_done`, or a ROM-only extra, can never fire if the principalities never unite:
   - Gated on a post-1861 `rtl_Y_done`: 880025114, 154, 156 (via 154), 159 and 266.
   - Gated on a ROM-only extra: 091, 177, 185, 187, 188 (via 185) and 197.
   - Mirrors 880026/027143 read `rtl_1864_b`, and 880026/027146 read `rtl_nx_143_done`.

   Fix: gate with `OR = { has_global_flag = rtl_Y_done has_global_flag = rtl_Y_alt }` where a disunited twin exists (1864, 1894, 1929); otherwise use a year fallback. Mirrors should read `rtl_1864_alt_b` and `rtl_nx_143_alt`. For the extra-gated news rows, use a year fallback, or make retrofit R5 a prerequisite.

### 10.2 Flags

6. **`rtl_tr_vaida_backed` is read before it is set.** 880025224 sets it in 1918, but 1917 row 880025221 reads it, which breaks rule 6.5. Remove 221 from its readers and change 221's gate to "bonus if `rtl_tr_legions`".
7. **Readers missing from 5.1 and 5.2.**
   - Add 880025086 as a reader of `rtl_cen_regional`.
   - Add 880028002 as a reader of `rtl_ww_capital_lost`.
   - For 880028003, choose one gate: use `rtl_ch_u1918_started`, not a mix of `rtl_ch_u1918_done` and NOT `rtl_nx_224_done`.
8. **Existing flags read, missing from 5.3.** Add:
   - `rtl_1842_done`, `rtl_1847_done` and `rtl_1878_done`
   - `rtl_1859_done`, `rtl_1866_done` and `rtl_1888_done` (the NOT tests of pre-steps 069, 083 and 142)
   - `rtl_1907_b`, `rtl_cq_12_done`, `rtl_1913_b` and `rtl_1910_a` (the last only if Q12 is yes)
   - `rtl_1864_alt_b`, `rtl_1894_alt` and `rtl_1929_alt`

### 10.3 Triggers, tags and paths

9. **880025224 and 880025225.** The chain start 224 accepts WAL/MOL/ROM, but its step 225 is ROM only, so a principality could start the chain and lose step 2. Make 224 ROM only (+URP in GFM).
10. **880025217.** Its gate needs war with ROM, so make it ROM only.
11. **880025230.** It is in class N but gated on owning or controlling P_CLUJ. Reclass it R+O+S, ROM only.
12. **880025207.** This is the neutral branch: add `war = no` and drop the W class.
13. **880025211.** "war = no or war = yes" is not a gate. Call it "no war condition (strike before entry)" and drop W.
14. **No foreign tags in triggers (rule 1.6).**
    - 880025113 should use `war = yes` AND (`rtl_ch_indep_started` OR `rtl_1877_done`), window 1877-1878.
    - 880025116 should use the same, OR `rtl_ch_indep_done`.
    - 880025171 may test `exists = BUL` only once phase 0 confirms the tag; otherwise drop the test.
15. **Province scopes that name ROM.** `P = { owner = { war_with = ROM } }` fails in GFM while the country is still URP. Prefer the tag-free country-scope form `war_countries = { owns = P_CLUJ }`, or list both tags, and check the syntax in phase 0. Define the placeholders `UNITED` and `AT_WAR_WITH_OWNER(P)` in 2.4, because the appendix uses them without a definition.
16. **"Russia allied" row in 3.F.** The current test also matches a Romania at war only with Bulgaria. Use instead: ROM is at war with the owner of P_CLUJ, AND the owner of P_CHISINAU is at war (`war = yes`) but not with ROM.
17. **880025117 (San Stefano).** In most bases the vassal tie ends at or after Berlin, so `is_vassal = no` would almost never be true in time, and 191 and 207 would never get their flags. Replace it with `rtl_ch_indep_started` OR (`war = yes` AND `rtl_1877_done`). Keep `is_vassal = no` for 182 and 191.
18. **880025118.** If retrofit R2 adds `is_vassal = no` to yearly 1878, a still-vassal Romania never sets `rtl_1878_done`. Gate 118 on `owns = 674` AND (`rtl_1878_done` OR `year = 1880`).
19. **880025234.** If retrofit R3 gates yearly 1918 on Transylvania, `rtl_1918_done` disappears in games without the union. Gate 234 on `year = 1919` only, and read `rtl_1918_done` only for the text.
20. **Far-right rows and the AI (3.G and 4.7): the earlier text is wrong.** In rows 243, 246, 247, 249, 256, 276, 278 and 281, option A is repression (Repress, Ban, Prosecute, Pursue, Punish, Support Stelescu, Crack down, Ban). At 75/25 the AI would mostly repress, which is not what happened: banning the LANC in 1923 or the Targu Mures congress in 1936 is not historical. Before coding, add a "historical option" column to the table and set `ai_chance` from it, not from the letter. Check 880025266 the same way: Marmorosch Blank was in fact allowed to fail, so B may be the historical choice.
21. **Windows of hard-gated children (2.5).** Several are shorter than the window of their parent and can expire first: 013 (1840-41), 033 (1848-49), 189 (1907-09), and 091, 185, 187 and 197 (same year as their extra). Rule: a hard-gated child's window ends no earlier than the parent's last year + 1. The tr1848 step 1 should run 1848-1852, like chain 1848w.
22. **880025143.** Do not skip it when `rtl_cq_7_done` has fired; that contradicts 3.D and 6.1. Instead, if `rtl_cq_7_done` is set, show a "grievances explode" text with smaller effects.
23. **Small consistency fixes.**
    - 880025128: the fallback year is 1884.
    - 880025120: the window is 1879-1881.
    - 880025260: "owns P_CHISINAU" is a gate, not a text variant.
    - Rows 066/067 belong to path B (fix 3.A).
    - 880025145 is not a pre-step (its date is 1888, the anchor is 1893): reclass it R and remove it from 6.9.

### 10.4 Yearly load and diagrams

24. **Counts per year (2.7) are too optimistic.** The WW1 chain normally reaches its last step in early 1918, so 1918 already sits at 10 before any 1917 overflow, and 1916 reaches 9-11. Fixes:
    - Fold 880025217 into 880025212 as an epilogue (or move it to 1917).
    - Fold 880025230 into 880025227.
    - Limit 880025229 to 1919 only.
    - 1848 goes back to 10 only if 880025039 waits for phase 5.
25. **Mermaid maps.**
    - 7.6: make `N215 -> N216` dotted, labelled "or NOT controls P_BUCHAREST", and add `S0 -->|war = no| N207`.
    - 7.7: delete the solid `B238 --> B248` and `B248 --> E1924` edges, or make them dotted "chronology". No flag backs them.
    - Label `N218 -.-> E1921` "(R4 only)" and `N117 --> E1878` "(R2 / 9.2 only)".
    - Leave 880025217 off 7.6 if it is merged.

### 10.5 Additions

- **Freeze the ids in the data first.** build.py numbers rows by position after a stable year sort. Changing a year or dropping a row during your Keep/Change/Drop review would renumber every later row and break every `rtl_nx_NNN` reference. Before applying the review, add a fixed id column to the source data and have build.py read it.
- **Localisation keys.** Follow the shipped pattern: `EVTNAME<id>`, `EVTDESC<id>`, `EVTOPTA<id>`, `EVTOPTB<id>`; mirrors and glue events (880026NNN, 880027NNN, 880028NNN) get their own keys. Files are `000_rtl_x_*.csv` (HPM) and `00000_rtl_x_*.csv` (GFM), Windows-1252 without BOM, in the same 14-column `;...;x` layout. Every event picture must exist in both bases.
- **Trigger order.** Put the tag test first (a cheap check for the hundreds of other countries), then `fire_only_once = yes`, the window, the done flag and the opt-out flag, as the shipped files do. Triggered-only steps keep `fire_only_once`, like the shipped chains.
- **Mirror flags.** Mirror pairs set `rtl_nx_NNN_alt`, `_alt_a` and `_alt_b` plus the same global meaning flags as the ROM version. A choice made by an AI Wallachia will therefore colour Moldavia's later text. This is accepted for simplicity.
- **Player versus AI, in more detail.**
  - The 12 decisions are open to the AI (with money guards), so in AI games `rtl_Y_a` often comes from a decision that shows no event text.
  - A human player sees option-B branches far more often than AI runs suggest, so every B-only flag needs a reader, or must be knowingly left unread.
  - When WAL and MOL both exist, an AI principality can take a shared row before a human one.
- **Early ownership marker.** 880028003 would also fire when the base mod hands Transylvania to Romania by peace treaty in 1918-1920, which is the historical case. Add a small one-option event that sets `rtl_tr_owned_early` when ROM owns P_CLUJ before 1918, and gate 880028003 on it. Give 880025227 a window of 1918-1923, because some bases transfer Transylvania only at the 1919-1920 peace.
- **Savegame compatibility.**
  - New events load into old saves, but rows whose window has passed never fire, and their hard-gated children stay silent. Recommend a new game in the README.
  - The retrofits R1-R5 change shipped triggers inside live saves; list them in CHANGED_FILES.md.
  - Never reuse or renumber a shipped id. Never delete a triggered-only id that an old save may still have queued; keep a stub event.
  - The multiplayer checksum changes.
- **Phase 0 additions.** Check in each base:
  - How Ottoman suzerainty is modelled (vassal, substate or none); rows 088, 108, 117, 182 and 191 depend on it.
  - When and how Transylvania, Bukovina and Bessarabia are transferred (event, peace deal or decision).
  - The syntax of `war_countries` and province-owner scopes.
  - Whether re-adding an active timed modifier refreshes it.
- **Testing additions.**
  - Feed the flag dictionary to the quality-gate validator as a list of setter and reader ids, so read-never-set and set-never-read flags are caught automatically.
  - Count events per year from the message log in an observer run; saves store flags but not dates.
  - Run a GFM game where URP never becomes ROM.
  - Run a game with Wallachia only (Moldavia annexed).
  - Console `event <id> ROM` ignores triggers, so it tests text and effects only. Test triggers by editing saves and with observer runs.

### 10.6 Build order changes (these replace section 8 where they differ)

1. **Phase 0:** freeze the ids. Answer questions 9.1 (flavour or real changes) and 9.2 (retrofits) here, not in phase 6, because the R2 soft gate is built in phase 1 and the WW1 tests in phase 3 depend on R1 and R3. Run the phase 0 checks above.
2. **Phase 1:** write the owner-test and war-test macros first, because P1 includes N and W rows (007, 033, 038, 216, 218, 223, 224, 226). Build the R2 soft gate together with 880025117, if approved.
3. **Phase 2 (news pack):** apply 10.1 item 5 (`_alt` and year fallbacks) and decide on R5 before building rows 091, 177, 185, 187, 188 and 197.
4. **Phase 3:** remove tr1848 (033, 034, 038, 043) and u1918 (224, 225) from the build list, because phase 1 already builds them; keep their tests here. Implement the approved R1 and R3 here.
5. **Phase 4:** apply the merges in 10.4 item 24 before recounting 1916-1918.
6. **Phase 5:** unchanged. **Phase 6:** keeps only R4, R5 (if not done in phase 2) and the mirrors for the province owners.

---

## 11. Decisions from Dan (4 Dec 2026) and the Great War design

This section records Dan's answers and overrides sections 1-10 where they differ.

### 11.1 Dan's answers

1. **Effects (Q 9.1): real effects are allowed.** Events may change reforms, units, manpower, modifiers, relations, cores and, where history calls for it, provinces. Guidance: prefer cores, CBs, modifiers and units over moving provinces directly, because the base mods already transfer land through wars, the Great War peace events and decisions (11.3). A direct province transfer should only come from an event that represents a treaty that actually happened, and only if the base mod has not already done it.
2. **Shipped events (Q 9.2): fix them where they do not make sense.** Retrofits R1-R3 are approved in principle (war gate on yearly 1916 and the ww1 chain, war and ownership gates on 1918-1920, independence or war gate on 1878). R4 and R5 only if they fix something that reads wrong in play. Every change goes in CHANGED_FILES.md.
3. **Sensitive rows (Q 9.5): include them.** "History happened even if it is unfortunate." Keep neutral, factual wording, use the "historical option" column from 10.3 item 20 for AI weights, and never make the restrictive option mechanically better than the alternative.
4. **Owner-side events (Q 9.8): yes.** Austria, Hungary or Austria-Hungary, Russia and the Ottomans get their own versions of the province events they owned (see 11.4).
5. **Events that never fire or fire off-date are acceptable.** Drop the year fallbacks proposed in 10.1 item 5, 10.3 items 17-19 and 10.4. A missing prerequisite simply means the event stays silent. Keep the gates that stop an event from contradicting the game state (for example, a battle event while at peace). Do not add fallbacks only to make an event fire.

### 11.2 How the Great War works today

**In the shipped Chronicle.** The yearly events 1914-1920 (880020079-085) and the ww1 chain (880022600-602) fire for ROM by date only. None of them checks war, alliances or ownership. Yearly 1919 ("Into Budapest") even adds 3 infamy whether or not Romania fought Hungary. This is what Dan approved fixing.

**In HPM 0.4.6 (checked in the HPM GitHub repository, HPM/events/GreatWar_Events.txt and HPM/decisions/Balkans.txt):**
- There is no Romania-specific Great War script. The war is the generic HPM system.
- Event 96000 "War is Upon Us" marks every country at war with a Great Power that is already in the Great War. It sets the country flag `in_great_war`, adds the `great_war` modifier, cuts war exhaustion and starts alliance-seeking.
- Events 96025/96030 "Enemy of my Enemy" invite outsiders to join a side. The AI is more likely to accept when an enemy of the inviter holds cores on its land. For Romania this means Transylvania pulls it toward whoever fights Austria or Hungary, and Bessarabia toward whoever fights Russia.
- Event 96001 makes the AI call its allies in.
- The dismantling events (96010, 96012, 96035) can release Romania from a beaten Great Power even though Romania is a cultural union (ROM is an explicit exception in the trigger).
- Greater Romania comes from decisions in Balkans.txt: `unite_moldavia_wallachia` (the 1859-style union, capital 664), `create_romania` (a Great Power creates Greater Romania), `unite_with_romania` (Romanian-culture states join ROM) and `abolish_wallachia_moldavia`. The Transylvania (SIE) core sits on province 795. None of these scripts transfers Transylvania, Bukovina or Bessarabia directly; Romania must win them by war, peace deal or the dismantling events.

**In GFM:** GFM is "HFM, further expanded" and is standalone. Its GitHub copy (chaotea/vic2-GFM) is not indexed for code search, so its Great War events, tags and flags could not be read. Phase 0 must open the GFM files and confirm whether it uses the same `in_great_war` flag. Until then, the GFM version should use plain `war = yes` and war-with-owner tests.

### 11.3 Proposed Great War design (HPM; GFM after phase 0 check)

**Shared gates:**
- `GW` = `has_country_flag = in_great_war` (HPM). GFM: `war = yes` until confirmed.
- `VS_TRANS` = Romania is at war with the owner of province 795 (Transylvania). Use the country-scope, tag-free form from 10.3 item 15.
- `VS_BESS` = Romania is at war with the owner of the Chisinau province.
- `CAPITAL_LOST` = `NOT = { controls = 664 }` while at war.

**Branches and which events belong to each:**

| Branch | Gate | Events |
|---|---|---|
| Neutral, 1914 until entry | `war = no`, year 1914-1916 | yearly 1914 and 1915 (fine as they are), 207 Tsar at Constanta, 209 unionist rallies, 210 grain to Berlin, 211 Galati strike |
| Entente-style: fighting the owner of Transylvania | `GW` and `VS_TRANS` | yearly 1916 after R1, chain ww1b (212 Sibiu, 213 Flamanda, 214 Targu Jiu), existing ww1 chain after R1 (Turtucaia, Typhus Winter, Treasure in Moscow) |
| Capital lost | `GW` and `CAPITAL_LOST` | 215 Bucharest falls, 216 oil fields burn (if Ploiesti is owned), 218 the King's promise of land and vote, 219 reforms in Iasi, existing yearly 1917 (Marasesti) after R1 |
| Russia beside Romania | `GW`, `VS_TRANS`, Russia at war but not with Romania | 220 Rakovsky freed, 221 Darnita volunteers |
| Central Powers side: fighting Russia | `GW` and `VS_BESS` | new alternative pack (open: see 11.5) |
| Defeat or separate peace | was `GW`, now `war = no` while the Great War goes on | existing yearly 1918 text on the May 1918 treaty becomes a branch |
| Victory | war ended and Romania owns province 795 | 224-225 chain u1918, 226 Directing Council, yearly 1918 Great Union after R3, then 1919-1920 rows |

**Retrofits Dan approved:**
- **R1:** yearly 1916 (880020081) and ww1 chain step 1 (880022600) get `war = yes` (HPM: `in_great_war`). Yearly 1917 (Marasesti) gets `war = yes`.
- **R3:** yearly 1918 (Great Union) needs ROM to own province 795, or the Bukovina or Bessarabia provinces. Yearly 1919 (Into Budapest, +3 infamy) needs Romania to have been at war with the owner of Budapest, otherwise it shows a "neighbours in turmoil" text without infamy. Yearly 1920 (Trianon and the League) needs 795 owned.
- **R2:** yearly 1878 (Congress of Berlin) needs `is_vassal = no` or the indep chain to have started.

**Owner-side mirrors (Dan's answer 4).** The province events of 11.4 get a copy for the owner (Austria, Hungary or Austria-Hungary for Transylvania, Banat and Bukovina; Russia for Bessarabia; the Ottomans for Dobruja before 1878). They fire for the owner of the province, and their options affect the owner's pops (consciousness, militancy) and relations with Romania. HPM tags seen in its decisions: AUS, KUK, HUN, RUS, TUR. In triggers, use province ownership (`owner = { ... }`) rather than a tag, so they work in both bases.

### 11.4 Events that get owner-side mirrors

Transylvania and Banat news rows from 1838 to 1918 (Blaj 1848, the Cluj Diet 1848, the 1865 Cluj Diet, the Blaj Pronouncement 1868, the 1879 school law, Tribuna 1884, the 1894 dissolution, the 1895 Nationalities Congress, the 1896 Millennium, the 1898 place-name law, Hajdudorog 1912, the internments of 1916, Vaida's declaration 1918); Bukovina rows (1848 petition, Putna 1871); Bessarabia rows (Kishinev 1903, Basarabia 1906-07, the zemstvo in 1909, the 1912 centenary). Exact ids to be listed in the build sheet after the ids are frozen (10.5).

### 11.5 Historical check of the 1916-1920 rows

Checked against "Romania during World War I" and the sources already cited in the table:
- Sibiu (from about 26 September 1916), Flamanda (crossing on 1 October, called off on 3 October), Argeș-Neajlov (1-3 December), the fall of Bucharest (6 December 1916), Marasti (24-30 July 1917), Marasesti (6 August - 3 September 1917), the Focsani armistice (9 December 1917), the Treaty of Bucharest (7 May 1918), re-entry (10 November 1918), Bukovina's vote (28 November 1918) and Alba Iulia (1 December 1918) all match the table.
- Correction: the war with Hungary is dated from 10 November 1918 in some accounts, but the fighting that took the army to Budapest was in 1919 (the city was entered in August 1919). The 1919 rows are right; the R3 test for yearly 1919 should check for a war with Hungary in 1919, not 1918.
- The King's promise at Racaciuni (5 April 1917, 23 March Old Style) comes from Hitchins and standard accounts. The page above does not give its date. Keep it as High but mark it "date from secondary literature".

### 11.6 Still open

- Q 9.3: **decided by Dan (4 Dec): shared rows fire once, for whichever principality qualifies first.**
- Q 9.6: an alternative text pack for a Romania that fights Russia in 1916-1918? Recommendation: yes, small (3 events: alliance with the Central Powers, march into Bessarabia, the peace), since Dan wants the game paths covered.
- Q 9.9: **decided by Dan (4 Dec): no merges in 1848.** It is a special year, so all 1848 rows stay separate and 1848 may go above the ten-event cap. This overrides the 1848 merges in section 9 Q9 and the cap notes in 2.7 and 10.4 for 1848 only. Spread their fire dates instead (staggered windows or MTTH) so they do not all pop at once.
- Q 9.10: drop the 3 low-confidence rows unless verified. Recommendation: verify them in phase 0 and drop any that fail.
- Q 9.11-9.13: ids and flags as proposed; Vlaicu thread independent of Coanda; build the glue events.

---

## Appendix A. All 281 rows: path, trigger class, gate and flags

Columns: Path (section 3: A principalities and 1848, B union, C independence, D kingdom era, E borderland news and 1918 union, F First World War, G interwar); Class (2.4); Tags to use (HPM; in GFM add URP wherever ROM appears, and `NOT exists URP` next to `NOT exists ROM`); Thread (section 4: FP free ports, DQ Danube, PQ peasant/land, JQ Jewish question, TR Transylvania, AV aviation, FR far right, OIL, BES Bessarabia/USSR, ARO Aromanians, BUK Bukovina, DOB Dobruja, ECO economy, CUL culture, DIS disasters, UNI union, CZ Cuza era, IND independence war, DIP diplomacy, LEFT left and labour, POL domestic politics, WW1, U18 1918 union); Gate (conditions beyond the standard tag, window, done flag and opt-out; "hard" links are those written as a plain flag requirement, "bonus", "text" and "variant" are soft); Semantic flags set (section 5.2). Every row also sets `rtl_nx_NNN_done` and `rtl_nx_NNN_a` or `_b`. Placeholders `P_...` are province ids to be looked up per base (phase 0).

Totals by path: A 34, B 22, C 8, D 77, E 68, E/F 8, F 16, G 48.

| ID | Year | Title | Prio | Path | Class | Tags to use (HPM; add URP in GFM) | Thread | Gate / prerequisite | Semantic flags set | Note |
|---|---|---|---|---|---|---|---|---|---|---|
| 880025001 | 1836 | Braila Becomes a Free Port | P2 | A | P | WAL/ROM | FP | - | A: rtl_fp_braila |  |
| 880025002 | 1836 | A Conservatory for Iasi | P2 | A | P | MOL/ROM | CUL | - | A: rtl_iasi_conservatory |  |
| 880025003 | 1836 | Scholars Cross the Carpathians | P3 | E | N | WAL/MOL/ROM | TR | NOT owns P_CLUJ | A: rtl_carpathian_links |  |
| 880025004 | 1837 | Galati, a Free Port | P2 | A | P | MOL/ROM | FP | - | A: rtl_fp_galati |  |
| 880025005 | 1837 | A Young Historian in Berlin | P2 | A | P | MOL/ROM | CUL | - | A or B: rtl_kogalniceanu (B sets it too, per row) |  |
| 880025006 | 1837 | The Fourth Nation | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025007 | 1838 | Gazeta de Transilvania | P1 | E | N | WAL/MOL/ROM | TR | NOT owns P_CLUJ; bonus if rtl_carpathian_links | - |  |
| 880025008 | 1838 | The Balta Liman Commercial Treaty | P3 | A | P | WAL/MOL/ROM | ECO | - | - |  |
| 880025009 | 1838 | Newcomers in the Moldavian Towns | P3 | A | P+S | MOL/ROM | JQ | - | - |  |
| 880025010 | 1839 | The Confederative Conspiracy | P3 | A | P | MOL/ROM | - | - | - | Low confidence: verify or drop |
| 880025011 | 1839 | The Tanzimat Edict | P3 | A | P | WAL/MOL/ROM | DIP | - | - |  |
| 880025012 | 1840 | Three Writers Run the Theatre | P3 | A | P | MOL/ROM | CUL | rtl_ex_dacia (extra 880024001) or rtl_iasi_conservatory | - |  |
| 880025013 | 1840 | A Manifesto from Transylvania | P3 | E | N | WAL/MOL/ROM | TR | rtl_1840_done (row says: only if 1840 Filipescu fired) | - |  |
| 880025014 | 1841 | The Language Bill in Cluj | P2 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025015 | 1841 | A School of Arts and Crafts | P3 | A | P | MOL/ROM | CUL | - | - |  |
| 880025016 | 1842 | 'The Romanians and Magyarism' | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025017 | 1842 | The Russian Inquiry | P3 | A | PRE+P | WAL/ROM | POL | - | - | pre-step of existing 1842 (880020007): reframe as follow-up needing rtl_1842_done, or soft-gate (section 6.9) |
| 880025018 | 1843 | A Lecture on National History | P2 | A | P | MOL/ROM | CUL | rtl_kogalniceanu (soft: bonus)  | - |  |
| 880025019 | 1843 | Trouble at Blaj | P3 | E | N | WAL/MOL/ROM | TR | NOT owns P_CLUJ | A: rtl_blaj_exiles |  |
| 880025020 | 1844 | The Trandafiloff Affair | P1 | A | P | WAL/ROM | POL | - | - |  |
| 880025021 | 1844 | Propasirea | P3 | A | P | MOL/ROM | CUL | rtl_kogalniceanu (soft) | - |  |
| 880025022 | 1844 | Hungarian Becomes the Official Language | P2 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025023 | 1845 | Eftimie Murgu Arrested | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025024 | 1845 | Romanian Students in Paris | P3 | A | P | WAL/MOL/ROM | CUL | - | A: rtl_paris_students |  |
| 880025025 | 1845 | Magazin Istoric pentru Dacia | P3 | A | M+P | WAL/ROM | CUL | - | - | merge as option B text of existing 1845 (880020010) |
| 880025026 | 1846 | A Loyal Assembly | P2 | A | P | WAL/ROM | POL | - | - |  |
| 880025027 | 1846 | The Merchants of Iasi Protest | P3 | A | P | MOL/ROM | POL | - | - |  |
| 880025028 | 1846 | Saguna Comes to Sibiu | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025029 | 1847 | Freedom for the Church's Roma | P2 | A | P | WAL/ROM | - | rtl_1843_done (state Roma freed first) | - |  |
| 880025030 | 1847 | Peasants Refuse the Corvee | P2 | A | P | WAL/MOL/ROM | PQ | - | - |  |
| 880025031 | 1847 | The Urbarium Law | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025032 | 1847 | Cismigiu Gardens | P3 | A | M+P | WAL/ROM | - | - | - | fold into existing 1847 Great Fire (880020012) or keep as P3 follow-up after rtl_1847_done |
| 880025033 | 1848 | The Field of Liberty at Blaj | P1 | E | N | WAL/MOL/ROM | TR | rtl_1848_done; NOT owns P_CLUJ | starts chain tr1848; A: rtl_tr_blaj1848 |  |
| 880025034 | 1848 | The Cluj Diet Votes Union | P2 | E | C+N | WAL/MOL/ROM | TR | - | - | TTO step 2 of new chain tr1848, called by 880025033 (+40 days) |
| 880025035 | 1848 | Shots at Mihalt | P3 | E | M+N | WAL/MOL/ROM | TR | - | - | fold into 880025034 text (1848 Transylvanian chain) |
| 880025036 | 1848 | The Lugoj Assembly | P3 | E | M+N | WAL/MOL/ROM | TR | - | - | fold into 880025034 text (Banat echo) |
| 880025037 | 1848 | 'Awaken, Romanian!' | P2 | A | P | WAL/ROM | CUL | rtl_1848_done; bonus if rtl_paris_students | - |  |
| 880025038 | 1848 | The Third Blaj Assembly and the Legions | P1 | E | C+N | WAL/MOL/ROM | TR | called by 880025034; AI A weight up if rtl_tr_blaj1848 | A: rtl_tr_legions | TTO step 3 of tr1848, called by 880025034 (+120 days) |
| 880025039 | 1848 | Villages Burn | P3 | E | N+S | WAL/MOL/ROM | TR | - | - |  |
| 880025040 | 1848 | Cholera Year | P3 | A | P | WAL/MOL/ROM | DIS | window 1848-1849 (move out of the 1848 pile-up) | - |  |
| 880025041 | 1848 | The Bukovina Petition | P3 | E | N | WAL/MOL/ROM | BUK | NOT owns P_CERNAUTI | - |  |
| 880025042 | 1849 | The March Constitution | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025043 | 1849 | The Fight for the Apuseni | P2 | E | C+N | WAL/MOL/ROM | TR | called by 880025038; bigger if rtl_tr_legions | - | TTO step 4 of tr1848, called by 880025038 (+240 days, 1849) |
| 880025044 | 1849 | Balcescu's Peace Plan | P2 | E | N | WAL/MOL/ROM | TR | NOT owns P_CLUJ; bonus if rtl_paris_students | A: rtl_balcescu_mediation |  |
| 880025045 | 1849 | Russian Armies Cross the Carpathians | P2 | E | N | WAL/MOL/ROM | TR | rtl_1849_done; alternative effects if rtl_balcescu_mediation or rtl_tr_legions | - |  |
| 880025046 | 1850 | The Gendarmerie | P2 | A | P | MOL/ROM | POL | - | - |  |
| 880025047 | 1850 | A Higher Tariff | P3 | A | P | WAL/ROM | ECO | - | - |  |
| 880025048 | 1850 | Counting the Nations | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025049 | 1851 | Peasants Become 'Tenants' | P2 | A | P | WAL/ROM | PQ | rtl_1848_done (Islaz promise context); text by rtl_nx_030_a/_b | - |  |
| 880025050 | 1851 | A Transylvanian Inspector of Schools | P3 | A | P | MOL/ROM | CUL | bonus if rtl_blaj_exiles | - |  |
| 880025051 | 1852 | The Emperor Tours Transylvania | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025052 | 1852 | A French Son-in-Law | P3 | A | P | MOL/ROM | DIP | - | - |  |
| 880025053 | 1852 | The Silting of Sulina | P3 | A | P | WAL/MOL/ROM | DQ | - | - |  |
| 880025054 | 1853 | Battle of Oltenita | P2 | A | P | WAL/ROM | - | rtl_1853_done | - |  |
| 880025055 | 1853 | A Metropolis at Blaj | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025056 | 1854 | Battle of Cetate | P3 | A | P | WAL/ROM | DIS | rtl_1853_done | - |  |
| 880025057 | 1854 | The Russians Withdraw | P3 | A | P | WAL/MOL/ROM | - | rtl_1854_done | - |  |
| 880025058 | 1854 | Settling the Serfs' Land | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025059 | 1855 | Steaua Dunarii | P2 | A | P | MOL/ROM | CUL,UNI | - | A: rtl_un_unionist_press |  |
| 880025060 | 1855 | A Normal School for Teachers | P3 | A | P | MOL/ROM | CUL | - | - |  |
| 880025061 | 1855 | The Concordat | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025062 | 1856 | The Danube Commission | P1 | B | P | WAL/MOL/ROM | FP,DQ | rtl_1856_done; bonus if rtl_fp_galati or rtl_fp_braila; text if rtl_nx_053_a | A: rtl_dq_commission_coop; B: rtl_dq_commission_defiant |  |
| 880025063 | 1856 | A Free Press and a Forgery | P2 | B | P | MOL/ROM | CUL,POL | - | - |  |
| 880025064 | 1856 | The Caimacams | P2 | B | P | WAL/MOL/ROM | UNI | rtl_1856_done | - |  |
| 880025065 | 1857 | Death of Grigore Ghica | P3 | B | P | MOL/ROM | UNI | - | - |  |
| 880025066 | 1857 | Kerosene Lamps in Bucharest | P2 | B | P | WAL/ROM | ECO | - | - |  |
| 880025067 | 1857 | The First Oil Statistics | P1 | B | P+O | WAL/ROM | OIL | owns P_PLOIESTI | A: rtl_oil_early |  |
| 880025068 | 1858 | Regencies of Three | P2 | B | P | WAL/MOL/ROM | UNI | rtl_1857_done | B: rtl_un_unionist_press |  |
| 880025069 | 1858 | Electing the Assemblies | P3 | B | PRE+P | WAL/MOL/ROM | UNI | - | - | pre-step of existing 1859 (880020024): window 1858 only, NOT rtl_1859_done |
| 880025070 | 1859 | The Central Commission at Focsani | P2 | B | P | WAL/MOL/ROM | UNI | rtl_1859_done | A: rtl_un_focsani |  |
| 880025071 | 1859 | The Camp at Floresti | P3 | B | P | WAL/MOL/ROM | UNI | rtl_1859_done | - |  |
| 880025072 | 1859 | Riot in Galati | P3 | B | P+S | MOL/ROM | - | - | - |  |
| 880025073 | 1860 | The October Diploma | P2 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025074 | 1860 | Arts and Music in Iasi | P3 | B | P | MOL/ROM | CUL | - | - |  |
| 880025075 | 1861 | The Sibiu Conference | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025076 | 1861 | The February Patent | P3 | E | M+N | WAL/MOL/ROM | TR | - | - | overlaps extra 880024017 (same patent); drop or merge |
| 880025077 | 1862 | One Parliament, One Government | P2 | B | R | ROM | UNI,CZ | UNITED; rtl_1861_done; easier if rtl_un_focsani; Moldavian unrest if NOT rtl_un_unionist_press | A: rtl_cen_1862; B: rtl_cen_regional |  |
| 880025078 | 1862 | Russian Arms for Serbia | P3 | B | R | ROM | DIP | - | - |  |
| 880025079 | 1863 | Skirmish at Costangalia | P2 | B | R | ROM | CZ | UNITED | - |  |
| 880025080 | 1863 | A Conservatory for Bucharest | P3 | B | R | ROM | CUL | - | - |  |
| 880025081 | 1864 | An Orthodox Metropolis at Sibiu | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025082 | 1864 | A Church Without Constantinople | P3 | B | R | ROM | CZ | UNITED; rtl_1863_done | A: rtl_church_autonomy |  |
| 880025083 | 1865 | Riot in the Bucharest Market | P2 | B | PRE+R | ROM | CZ | - | - | pre-step of existing 1866 (880020031): window 1865 only, NOT rtl_1866_done |
| 880025084 | 1865 | The Cluj Diet Undoes Sibiu | P2 | E | N | WAL/MOL/ROM | TR | rtl_ex_sibiudiet63 (extra 880024018); NOT owns P_CLUJ | - |  |
| 880025085 | 1865 | The Zappas Inheritance | P3 | B | R | ROM | CZ | - | - |  |
| 880025086 | 1866 | The Iasi Separatists | P1 | B | R | ROM | UNI,CZ | UNITED; window 1866 only; MTTH shorter if rtl_cen_1862 | - |  |
| 880025087 | 1866 | The Synagogue Riot | P2 | B | R+S | ROM | JQ | UNITED | A: rtl_jq_order; B: rtl_jq_restrictive |  |
| 880025088 | 1866 | Investiture in Constantinople | P2 | B | R | ROM | CZ | UNITED; is_vassal = yes | - |  |
| 880025089 | 1867 | Convorbiri Literare | P2 | D | RM | MOL/ROM | CUL | - | - |  |
| 880025090 | 1867 | Expulsions from the Countryside | P3 | D | R+S | ROM | JQ | UNITED | A: rtl_jq_restrictive; B: rtl_jq_order |  |
| 880025091 | 1868 | The Blaj Pronouncement | P2 | E | N | WAL/MOL/ROM | TR | rtl_ex_natlaw68 (extra 880024020); NOT owns P_CLUJ | - |  |
| 880025092 | 1868 | Another Vrancea Quake | P3 | D | D | WAL/MOL/ROM | DIS | - | - | broadened tags WAL/MOL/ROM |
| 880025093 | 1868 | Bulgarian Bands Cross the Danube | P3 | D | R | ROM | DIP | - | - |  |
| 880025094 | 1868 | The Army Law | P2 | D | R | ROM | - | UNITED | - |  |
| 880025095 | 1869 | The Prince Marries | P3 | D | R | ROM | CUL | - | - |  |
| 880025096 | 1869 | Activists in the Banat | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025097 | 1870 | A War Divides Opinion | P3 | D | R | ROM | DIP | - | - |  |
| 880025098 | 1870 | An American Consul | P3 | D | R | ROM | DIP | - | - |  |
| 880025099 | 1871 | The Putna Festival | P2 | E | N | WAL/MOL/ROM | BUK | NOT owns P_CERNAUTI | - |  |
| 880025100 | 1871 | Horse Trams in Bucharest | P3 | D | RM | WAL/ROM | ECO | - | - |  |
| 880025101 | 1872 | A Hungarian University in Cluj | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025102 | 1872 | Riots in Ismail and Cahul | P3 | D | R+O+S | ROM | JQ,BES | owns P_ISMAIL (southern Bessarabia, Romanian 1856-1878) | A: rtl_jq_order | Low confidence: verify or drop |
| 880025103 | 1872 | The Law on Bishops | P3 | D | R | ROM | POL | UNITED; bonus if rtl_church_autonomy | - |  |
| 880025104 | 1873 | Death of Saguna | P3 | E | N | WAL/MOL/ROM | TR | NOT owns P_SIBIU | - |  |
| 880025105 | 1873 | The Vienna Crash | P3 | D | D | WAL/MOL/ROM | ECO | - | - | broadened tags WAL/MOL/ROM |
| 880025106 | 1874 | The Sanitary Law | P2 | D | R | ROM | POL | - | - |  |
| 880025107 | 1874 | A Narrower Franchise | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025108 | 1875 | Revolt in Herzegovina | P2 | C | R | ROM | IND | UNITED; is_vassal = yes | - |  |
| 880025109 | 1875 | Jews Moved from the Villages | P3 | D | R+S | ROM | JQ | UNITED | A: rtl_jq_restrictive |  |
| 880025110 | 1876 | The First Yiddish Theatre | P3 | D | RM | MOL/ROM | JQ,CUL | - | - |  |
| 880025111 | 1876 | The End of Saxon Autonomy | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025112 | 1876 | Botev's Steamer | P3 | C | R | ROM | IND | UNITED | - |  |
| 880025113 | 1877 | The Capture of Rahova | P2 | C | R+W | ROM | IND | war_with = TUR or rtl_ch_indep_done; window 1877-1878 | - |  |
| 880025114 | 1877 | Help from Across the Mountains | P3 | E | N | WAL/MOL/ROM | TR | rtl_1877_done; NOT owns P_CLUJ | - |  |
| 880025115 | 1877 | Davila's Ambulances | P3 | C | R+W | ROM | IND | rtl_1877_done; war = yes | - |  |
| 880025116 | 1878 | Smardan | P2 | C | R+W | ROM | IND | war_with = TUR; window 1877-1878 | - |  |
| 880025117 | 1878 | San Stefano and the Russian Threat | P1 | C | PRE+R | ROM | IND | rtl_1877_done; is_vassal = no; window 1878; more prestige if rtl_nx_113_done or rtl_nx_116_done | A: rtl_sanstefano_defiant; B: rtl_sanstefano_yield | pre-step of existing 1878 Berlin (880020043): soft-gate 1878 yearly on it (fallback 1879) |
| 880025118 | 1878 | Into Dobruja | P1 | C | R+O | ROM | DOB | owns = 674; rtl_1878_done | A: rtl_dob_gentle; B: rtl_dob_colonists |  |
| 880025119 | 1879 | Hungarian in Every School | P2 | E | N | WAL/MOL/ROM | TR | NOT owns P_CLUJ | - |  |
| 880025120 | 1879 | Land for Young Couples | P2 | D | D | WAL/MOL/ROM | PQ | UNITED or D-tags; window 1879-1880 | A: rtl_pq_young_couples | broadened tags WAL/MOL/ROM |
| 880025121 | 1880 | The Dobruja Law | P2 | C | R+O | ROM | DOB | owns = 674; rtl_nx_118_done | A: rtl_dob_special_regime; B: rtl_dob_full_rights |  |
| 880025122 | 1880 | A German Paper for Bucharest | P3 | D | R | ROM | CUL | - | - |  |
| 880025123 | 1881 | The Aliens Law | P3 | D | R+S | ROM | JQ | UNITED; rtl_1879_done | A: rtl_jq_restrictive |  |
| 880025124 | 1881 | The Danube Question | P2 | D | R | ROM | DQ | -; bonus/penalty from rtl_dq_commission_coop / rtl_dq_commission_defiant | A: rtl_dq_defiant; B: rtl_dq_compromise |  |
| 880025125 | 1881 | A Composer Is Born | P3 | D | RM | MOL/ROM | CUL | - | - |  |
| 880025126 | 1882 | The Memorial of 1882 | P3 | E | N | WAL/MOL/ROM | TR | NOT owns P_CLUJ | - |  |
| 880025127 | 1882 | Revising the Constitution | P3 | D | PRE+R | ROM | POL | UNITED | - | first step of 1882-84 revision pair; 880025132 reads it |
| 880025128 | 1883 | The London Danube Conference | P1 | D | R | ROM | DQ | rtl_nx_124_done (or year 1883 fallback); text by rtl_dq_defiant / rtl_dq_compromise | A: rtl_dq_london_refused; B: rtl_dq_london_accepted |  |
| 880025129 | 1883 | Stephen the Great in Iasi | P2 | D | RM | MOL/ROM | - | - | - |  |
| 880025130 | 1883 | Peles Castle | P3 | D | RM | WAL/ROM | CUL | - | - |  |
| 880025131 | 1883 | The Free Ports Close | P3 | D | D | WAL/MOL/ROM (mirrors) | FP | rtl_fp_braila OR rtl_fp_galati; per-port owner check; extra money if rtl_dq_london_refused | - | mirror pair: WAL closes Braila, MOL closes Galati |
| 880025132 | 1884 | The 1884 Revision | P1 | D | R | ROM | POL | rtl_nx_127_done or year 1884 | - |  |
| 880025133 | 1884 | Tribuna in Sibiu | P2 | E | N | WAL/MOL/ROM | TR | NOT owns P_SIBIU | A: rtl_tr_tribuna |  |
| 880025134 | 1884 | Electric Lights in Timisoara | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025135 | 1885 | C.A. Rosetti Dies | P3 | D | R | ROM | CUL | - | - |  |
| 880025136 | 1885 | EMKE | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025137 | 1885 | The Serbo-Bulgarian War | P3 | D | R | ROM | DIP | UNITED | - |  |
| 880025138 | 1886 | The Customs War | P1 | D | D | WAL/MOL/ROM | ECO | -; worse if rtl_dq_london_refused or rtl_dq_defiant; milder if rtl_dq_compromise or rtl_dq_london_accepted | A: rtl_eco_protection | broadened tags WAL/MOL/ROM |
| 880025139 | 1886 | Peace Signed in Bucharest | P3 | D | R | ROM | DIP | rtl_nx_137_done | - |  |
| 880025140 | 1886 | The Forests Act | P3 | D | R | ROM | ECO | - | - |  |
| 880025141 | 1887 | Encouraging National Industry | P1 | D | D | WAL/MOL/ROM | ECO | -; cheaper if rtl_eco_protection | A: rtl_eco_industry_law | broadened tags WAL/MOL/ROM |
| 880025142 | 1887 | The United Opposition | P3 | D | PRE+R | ROM | POL | - | - | pre-step of existing 1888 (880020053): window 1887 only |
| 880025143 | 1888 | The 1888 Peasant Rising | P1 | D | D | WAL/MOL/ROM (mirrors) | PQ | -; text if rtl_pq_young_couples; MTTH shorter if rtl_1864_b or NOT rtl_pq_young_couples; skip if rtl_cq_7_done fired in 1888 (see 6.1) | A: rtl_pq_1888_crushed; B: rtl_pq_land_promised | mirror pair WAL/MOL (revolt was in Ilfov/Wallachia and Moldavia) |
| 880025144 | 1888 | Babes and the Parasite | P3 | D | RM | WAL/ROM | CUL | - | - |  |
| 880025145 | 1888 | Socialists in Parliament | P3 | D | PRE+R | ROM | LEFT | UNITED | A: rtl_left_tolerated | pre-step of existing 1893 socialist party |
| 880025146 | 1889 | The Land Act of 1889 | P1 | D | D | WAL/MOL/ROM (mirrors) | PQ | rtl_nx_143_done (or year 1890 fallback); cheaper if rtl_pq_land_promised; harsher text if rtl_pq_1888_crushed | A: rtl_pq_land_sold; B: rtl_pq_land_leased | mirror pair WAL/MOL |
| 880025147 | 1889 | Ion Creanga Dies | P3 | D | M+R | ROM | CUL | - | - | merge with existing 1889 Eminescu (880020054 / MOL 880021109) as a second paragraph |
| 880025148 | 1889 | An Heir for the Throne | P2 | D | R | ROM | POL | UNITED | - |  |
| 880025149 | 1890 | Going on Gold | P3 | D | D | WAL/MOL/ROM | ECO | rtl_1867_a (yearly A or decision rtl_dec_adopt_leu) | A: rtl_eco_gold | broadened tags WAL/MOL/ROM |
| 880025150 | 1890 | Tribuna on Trial | P3 | E | N | WAL/MOL/ROM | TR | rtl_tr_tribuna (soft); NOT owns P_SIBIU | - |  |
| 880025151 | 1891 | Kogalniceanu Dies | P3 | D | R | ROM | CUL | -; text varies with rtl_kogalniceanu | - |  |
| 880025152 | 1891 | The Students' Memorandum | P2 | D | R | ROM | TR | UNITED | A: rtl_tr_students_backed |  |
| 880025153 | 1891 | The Military Service Law | P3 | D | R | ROM | - | - | - |  |
| 880025154 | 1892 | The 'Replica' | P2 | E | N | WAL/MOL/ROM | TR | rtl_1892_done; NOT owns P_CLUJ; AI A up if rtl_tr_students_backed | A: rtl_tr_popovici_sheltered |  |
| 880025155 | 1892 | The American Note on the Oath | P3 | D | R+S | ROM | JQ | UNITED; rtl_1879_done | A: rtl_jq_restrictive; B: rtl_jq_order |  |
| 880025156 | 1893 | Popovici Sentenced | P3 | E | N | WAL/MOL/ROM | TR | rtl_nx_154_done; text if rtl_tr_popovici_sheltered | - |  |
| 880025157 | 1893 | A Law on Schools | P3 | D | R+S | ROM | JQ | UNITED | A: rtl_jq_restrictive |  |
| 880025158 | 1894 | The 1894 Earthquake | P2 | D | RM | MOL/ROM | DIS | - | - |  |
| 880025159 | 1894 | The National Party Dissolved | P2 | E | N | WAL/MOL/ROM | TR | rtl_1894_done; NOT owns P_CLUJ | - |  |
| 880025160 | 1894 | The Agricultural Loan Bank | P3 | D | R | ROM | PQ,ECO | -; bonus if rtl_pq_land_sold | - |  |
| 880025161 | 1895 | The Congress of Nationalities | P2 | E | N | WAL/MOL/ROM | TR | NOT owns P_CLUJ | - |  |
| 880025162 | 1895 | Sturdza's Iasi Speech | P3 | D | R | ROM | - | - | - |  |
| 880025163 | 1896 | The Millennium | P2 | E | N | WAL/MOL/ROM | TR | NOT owns P_CLUJ | - |  |
| 880025164 | 1896 | No More Large Lots | P3 | D | R | ROM | PQ | rtl_nx_146_done; only if rtl_pq_land_sold (else nothing to stop) | A: rtl_pq_small_lots |  |
| 880025165 | 1897 | Racovita on the Belgica | P3 | D | RM | WAL/MOL/ROM | CUL | - | - |  |
| 880025166 | 1897 | The Drapelists | P3 | D | R | ROM | POL | - | - |  |
| 880025167 | 1898 | Hungarian Place Names | P3 | E | N | WAL/MOL/ROM | TR | NOT owns P_CLUJ | - |  |
| 880025168 | 1898 | Closing the Lycees | P3 | D | R+S | ROM | JQ | UNITED | A: rtl_jq_restrictive |  |
| 880025169 | 1899 | The 'Generous Ones' | P2 | D | R | ROM | LEFT | -; bonus if rtl_left_tolerated | - |  |
| 880025170 | 1899 | The Walkers | P2 | D | R+S | ROM | JQ | UNITED; rtl_1899_done | - |  |
| 880025171 | 1900 | Murder of a Professor | P1 | D | R | ROM | DIP | UNITED; exists = BUL (verify) | - |  |
| 880025172 | 1900 | Romania in Paris | P3 | D | R | ROM | CUL | - | - |  |
| 880025173 | 1900 | Carp's Austerity | P2 | D | R | ROM | ECO | rtl_1899_done | - |  |
| 880025174 | 1901 | Samanatorul | P3 | D | RM | WAL/MOL/ROM | CUL | - | - |  |
| 880025175 | 1901 | The Black Sea Wave | P3 | D | R+O | ROM | DOB,DIS | owns = 674 | - |  |
| 880025176 | 1902 | Luceafarul | P3 | E | N | WAL/MOL/ROM | TR | - | - |  |
| 880025177 | 1902 | Death of Ion Ratiu | P3 | E | N | WAL/MOL/ROM | TR | rtl_ex_pardon95 (extra 880024023) | - |  |
| 880025178 | 1903 | The Kishinev Pogrom | P2 | E | N+S | WAL/MOL/ROM | JQ,BES | NOT owns P_CHISINAU | A: rtl_bes_refugees |  |
| 880025179 | 1903 | Iorga Takes the Pen | P3 | D | RM | WAL/MOL/ROM | CUL | - | - |  |
| 880025180 | 1904 | The 1904 Tariff | P2 | D | D | WAL/MOL/ROM | ECO | -; stronger if rtl_eco_protection or rtl_eco_industry_law | - | broadened tags WAL/MOL/ROM |
| 880025181 | 1904 | The Oath Abolished | P3 | D | R+S | ROM | JQ | rtl_nx_155_a (oath kept) AND rtl_1902_done; text by rtl_jq_restrictive / rtl_jq_order | - |  |
| 880025182 | 1905 | The Aromanian Millet | P1 | D | R | ROM | ARO | UNITED; is_vassal = no | A: rtl_arom_defended; B: rtl_arom_appeased |  |
| 880025183 | 1905 | Debt Conversion | P3 | D | R | ROM | ECO | - | - |  |
| 880025184 | 1906 | Greater Austria | P2 | E | N | WAL/MOL/ROM | TR | NOT owns P_CLUJ | - |  |
| 880025185 | 1906 | 'Basarabia' | P2 | E | N | WAL/MOL/ROM | BES | NOT owns P_CHISINAU; rtl_ex_bessmove05 | A: rtl_bes_press_help |  |
| 880025186 | 1906 | Riot at the National Theatre | P2 | D | R | ROM | CUL | - | - |  |
| 880025187 | 1906 | Romanian Deputies in Budapest | P3 | E | N | WAL/MOL/ROM | TR | rtl_ex_pnr05 (extra 880024024) | - |  |
| 880025188 | 1907 | 'Basarabia' Closed | P3 | E | N | WAL/MOL/ROM | BES | rtl_nx_185_done; NOT owns P_CHISINAU; stronger protest if rtl_bes_press_help | - |  |
| 880025189 | 1907 | Iorga Accused | P3 | D | R | ROM | - | rtl_1907_done | - |  |
| 880025190 | 1907 | Brancusi's 'Kiss' | P3 | D | RM | WAL/MOL/ROM | CUL | - | - |  |
| 880025191 | 1908 | The Bosnian Crisis | P3 | D | R | ROM | DIP | UNITED; is_vassal = no; AI leans B if rtl_sanstefano_yield | B: rtl_dip_lean_russia |  |
| 880025192 | 1908 | The Belvedere Circle | P3 | D | R | ROM | DIP | - | - |  |
| 880025193 | 1909 | The Orleanu Law | P2 | D | D | WAL/MOL/ROM | LEFT | - | - | broadened tags WAL/MOL/ROM |
| 880025194 | 1909 | Shots at Bratianu | P2 | D | R | ROM | LEFT | rtl_nx_193_done | - |  |
| 880025195 | 1909 | The Zemstvo and Romanian Schools | P3 | E | N | WAL/MOL/ROM | BES | NOT owns P_CHISINAU | - |  |
| 880025196 | 1910 | Vlaicu Takes Off | P2 | D | R | ROM | AV | - | A: rtl_aviation |  |
| 880025197 | 1910 | A Hard Election | P3 | E | N | WAL/MOL/ROM | TR | rtl_ex_tisza10 | - |  |
| 880025198 | 1911 | ASTRA's Jubilee at Blaj | P2 | E | N | WAL/MOL/ROM | TR | NOT owns P_CLUJ | - |  |
| 880025199 | 1911 | The Tramway Affair | P3 | D | R | ROM | ECO | - | - | Low confidence: verify or drop |
| 880025200 | 1912 | The Hajdudorog Diocese | P2 | E | N | WAL/MOL/ROM | TR | NOT owns P_ORADEA (diocese area) | - |  |
| 880025201 | 1912 | Vlaicu at Aspern | P3 | D | R | ROM | AV | rtl_aviation | - |  |
| 880025202 | 1912 | A Century of Russian Rule | P3 | E | N | WAL/MOL/ROM | BES | NOT owns P_CHISINAU | - |  |
| 880025203 | 1913 | Vlaicu Dies | P3 | D | R | ROM | AV | rtl_aviation | - |  |
| 880025204 | 1913 | Schools for the Aromanians | P3 | D | R | ROM | ARO | rtl_1913_done; rtl_nx_182_done; option A stronger if rtl_arom_defended, AI B if rtl_arom_appeased | - |  |
| 880025205 | 1913 | Settling the Quadrilateral | P2 | D | R+O | ROM | DOB | owns P_SILISTRA; rtl_1913_done; variant by rtl_dob_colonists / rtl_dob_gentle / rtl_dob_full_rights / rtl_dob_special_regime | - |  |
| 880025206 | 1914 | The Debrecen Bomb | P3 | E | N | WAL/MOL/ROM | TR | NOT owns P_CLUJ | - |  |
| 880025207 | 1914 | The Tsar at Constanta | P2 | F | R+W+O | ROM | DOB,DIP | owns = 674; warmer if rtl_dip_lean_russia, cooler if rtl_sanstefano_defiant | A: rtl_dip_tsar_welcome |  |
| 880025208 | 1914 | Russians in Cernauti | P3 | E | N+W | WAL/MOL/ROM | BUK | NOT owns P_CERNAUTI; P_CERNAUTI owner at war | - |  |
| 880025209 | 1915 | The Unionist Campaign | P2 | F | R+W | ROM | WW1 | war = no; NOT owns P_CLUJ; stronger if rtl_dip_tsar_welcome | A: rtl_ww_unionist_rallies |  |
| 880025210 | 1915 | Selling Grain to Berlin | P2 | F | R+W | ROM | ECO,WW1 | war = no | A: rtl_ww_grain_to_berlin |  |
| 880025211 | 1916 | Shots in Galati | P3 | F | R+W | ROM | LEFT,WW1 | war = no or war = yes (1916 Galati strike was pre-entry: war = no) | - |  |
| 880025212 | 1916 | Battle of Sibiu | P2 | F | R+W | ROM | WW1 | AT_WAR_WITH_OWNER(P_CLUJ); rtl_1916_done; morale bonus if rtl_ww_unionist_rallies | starts chain ww1b |  |
| 880025213 | 1916 | The Flamanda Manoeuvre | P2 | F | C+R | ROM | WW1 | called by 880025212 | - | TTO step 2 of new chain ww1b, called by 880025212 (+20 days) |
| 880025214 | 1916 | Targu Jiu and Ecaterina Teodoroiu | P2 | F | C+R | ROM | WW1 | called by 880025213 | - | TTO step 3 of ww1b, called by 880025213 (+30 days) |
| 880025215 | 1916 | The Battle for Bucharest | P2 | F | R+W | ROM | WW1 | war = yes; NOT controls P_BUCHAREST | rtl_ww_capital_lost |  |
| 880025216 | 1916 | The Oil Fields Burn | P1 | F | R+W+O | ROM | OIL,WW1 | war = yes; owns P_PLOIESTI; enemy near (NOT controls P_BUCHAREST or rtl_ww_capital_lost); UK pressure stronger if rtl_ww_grain_to_berlin; text if rtl_oil_early | A: rtl_oil_burned; B: rtl_oil_captured |  |
| 880025217 | 1916 | Interned in Hungary | P3 | E | N+W | WAL/MOL/ROM | TR,WW1 | war = yes; AT_WAR_WITH_OWNER(P_CLUJ) | - |  |
| 880025218 | 1917 | The King's Promise to the Soldiers | P1 | F | R+W | ROM | PQ,WW1 | war = yes; rtl_1916_done (best with rtl_ww_capital_lost); stronger if rtl_pq_land_leased | A: rtl_land_promise; B: rtl_land_promise_withheld |  |
| 880025219 | 1917 | Reform in Iasi | P1 | F | R+W | ROM | WW1 | war = yes; rtl_nx_218_done | A: rtl_ww_reform_iasi |  |
| 880025220 | 1917 | Rakovsky Freed | P2 | F | R+W | ROM | LEFT,WW1 | war = yes; P_CHISINAU owner NOT war_with ROM (Russia allied) | - |  |
| 880025221 | 1917 | Volunteers from Darnita | P2 | F | R+W | ROM | WW1 | war = yes; P_CHISINAU owner NOT war_with ROM; bonus if rtl_tr_legions or rtl_tr_vaida_backed (Transylvanian volunteers tradition) | - |  |
| 880025222 | 1917 | Teodoroiu Falls | P3 | F | M+R | ROM | WW1 | - | - | fold into 880025214 (same person) as an epilogue line |
| 880025223 | 1918 | Into Bessarabia | P1 | E/F | R+W | ROM | BES,U18 | NOT owns P_CHISINAU; rtl_ex_sfatul17; P_CHISINAU owner NOT war_with ROM OR war_exhaustion high (verify) | A: rtl_bes_intervened |  |
| 880025224 | 1918 | Vaida-Voevod's Declaration | P1 | E/F | PRE+N+W | WAL/MOL/ROM | TR,U18 | NOT owns P_CLUJ; P_CLUJ owner at war (any) | starts chain u1918; A: rtl_tr_vaida_backed | start of the 1918 union chain (u1918) |
| 880025225 | 1918 | Talks at Arad | P1 | E/F | C+R | ROM | TR,U18 | called by 880025224; option A cheaper if rtl_tr_vaida_backed | A: rtl_tr_arad_firm; B: rtl_tr_autonomy | TTO step 2 of new chain u1918, called by 880025224 (+20 days) |
| 880025226 | 1918 | The Banat Is Contested | P1 | E/F | R+W+O | ROM | TR,U18 | owns P_TIMISOARA OR controls P_TIMISOARA; window 1918-1919 | A: rtl_banat_whole; B: rtl_banat_partition |  |
| 880025227 | 1918 | The Directing Council | P1 | E/F | R+O | ROM | TR,U18 | owns P_CLUJ; rtl_1918_done; variant by rtl_tr_arad_firm / rtl_tr_autonomy | A: rtl_tr_council; B: rtl_tr_centralised |  |
| 880025228 | 1918 | The Typographers' Strike | P2 | F | R | ROM | LEFT,WW1 | - | - |  |
| 880025229 | 1918 | The Spanish Flu | P3 | F | D | WAL/MOL/ROM | DIS,WW1 | rtl_ch_ww1_done or year 1918 | - | broadened tags WAL/MOL/ROM |
| 880025230 | 1918 | Bloodshed in the Villages | P3 | E | N+W+O+S | WAL/MOL/ROM | TR | owns or controls P_CLUJ | - |  |
| 880025231 | 1919 | The Khotyn Uprising | P2 | G | R+O | ROM | BES | owns P_CHISINAU; harder if NOT rtl_bes_intervened | - |  |
| 880025232 | 1919 | The Bender Uprising | P2 | G | R+O | ROM | BES | owns P_CHISINAU | - |  |
| 880025233 | 1919 | Romanian Troops in Timisoara | P2 | E/F | R+W+O | ROM | U18 | owns or controls P_TIMISOARA; text by rtl_banat_whole / rtl_banat_partition | - |  |
| 880025234 | 1919 | Universal Suffrage | P1 | G | R | ROM | POL | rtl_1918_done; reduced if rtl_ww_reform_iasi; bonus if rtl_land_promise | - |  |
| 880025235 | 1919 | Pokuttya | P3 | E/F | R+W | ROM | U18 | controls Pokuttya province (verify id) | - |  |
| 880025236 | 1919 | Tarcaia and Gradinari | P3 | G | R+O+S | ROM | TR | owns P_ORADEA | - |  |
| 880025237 | 1920 | Averescu and the End of Regional Councils | P1 | G | R+O | ROM | TR,POL | owns P_CLUJ; rtl_nx_227_done; harsher if rtl_tr_council, milder if rtl_tr_centralised | A: rtl_cen_1920 |  |
| 880025238 | 1920 | The Bessarabian Treaty | P1 | E/F | R+O | ROM | BES,U18 | owns P_CHISINAU; prestige bonus if rtl_bes_intervened | - |  |
| 880025239 | 1920 | Bomb in the Senate | P2 | G | R | ROM | LEFT | - | A: rtl_left_crackdown |  |
| 880025240 | 1920 | The Banat Divided | P3 | G | M+R+O | ROM | TR | owns P_TIMISOARA; text by rtl_banat_whole / rtl_banat_partition | - | make it the epilogue of 880025226 or drop (existing 1920 covers Trianon) |
| 880025241 | 1921 | Alliance with Poland | P1 | G | R | ROM | DIP | UNITED | - |  |
| 880025242 | 1921 | One Currency | P2 | G | R+O | ROM | ECO | owns P_CLUJ or P_CHISINAU or P_CERNAUTI (new provinces) | - |  |
| 880025243 | 1922 | Numerus Clausus | P2 | G | R+S | ROM | JQ,FR | UNITED; harsher if rtl_jq_restrictive | A: rtl_fr_repressed; B: rtl_fr_lenient |  |
| 880025244 | 1922 | The Liberals Return | P3 | G | R | ROM | POL | - | - |  |
| 880025245 | 1922 | The Dealul Spirii Trial | P3 | G | R | ROM | LEFT | rtl_ex_pcr21; bonus if rtl_left_crackdown | - |  |
| 880025246 | 1923 | The League of National Christian Defence | P2 | G | R | ROM | FR | - | A: rtl_fr_repressed; B: rtl_fr_lenient |  |
| 880025247 | 1923 | The Vacaresti Plot | P2 | G | R+S | ROM | JQ,FR | - | A: rtl_fr_repressed; B: rtl_fr_lenient |  |
| 880025248 | 1924 | The Vienna Conference | P2 | G | R+O | ROM | BES | owns P_CHISINAU | - |  |
| 880025249 | 1924 | Shots in the Iasi Court | P2 | G | R | ROM | FR | - | A: rtl_fr_repressed; B: rtl_fr_lenient |  |
| 880025250 | 1924 | A Moldavian Republic Across the Dniester | P2 | G | R+O | ROM | BES | owns P_CHISINAU; text if rtl_bes_refugees (old Kishinev ties) | - |  |
| 880025251 | 1925 | Acquitted at Turnu Severin | P2 | G | R | ROM | FR | rtl_nx_249_done; stronger if rtl_fr_lenient, weaker if rtl_fr_repressed | - |  |
| 880025252 | 1925 | The Private Education Law | P3 | G | R | ROM | - | - | - |  |
| 880025253 | 1926 | Treaty with France | P2 | G | R | ROM | DIP | - | - |  |
| 880025254 | 1926 | Treaty with Italy | P3 | G | R | ROM | DIP | - | - |  |
| 880025255 | 1926 | Averescu Again | P3 | G | R | ROM | POL | - | - |  |
| 880025256 | 1927 | The Oradea Congress | P2 | G | R+O+S | ROM | JQ,FR | owns P_ORADEA | A: rtl_fr_repressed |  |
| 880025257 | 1927 | The Union Monument | P3 | G | R | ROM | CUL | - | - |  |
| 880025258 | 1928 | Radio Bucharest | P3 | G | R | ROM | CUL | - | - |  |
| 880025259 | 1928 | Lifting the State of Siege | P3 | G | R | ROM | POL | - | - |  |
| 880025260 | 1929 | The Litvinov Protocol | P3 | G | R+O | ROM | BES,DIP | owns P_CHISINAU (else text: no border dispute) | A: rtl_sov_protocol |  |
| 880025261 | 1929 | Stabilising the Leu | P1 | G | D | WAL/MOL/ROM | ECO | -; bonus if rtl_1880_a (National Bank) and rtl_eco_gold | A: rtl_eco_stab_loan | broadened tags WAL/MOL/ROM |
| 880025262 | 1929 | Regional Directorates | P3 | G | R+O | ROM | TR,POL | owns P_CLUJ; reads rtl_cen_1920 / rtl_tr_council; recalls rtl_cen_regional | - |  |
| 880025263 | 1930 | The 1930 Census | P3 | G | R | ROM | CUL | - | - |  |
| 880025264 | 1930 | The Lupescu Affair | P2 | G | R | ROM | POL | - | - |  |
| 880025265 | 1930 | The Borsa Pogrom | P3 | G | R+O+S | ROM | JQ,FR | owns P_SIGHET | - |  |
| 880025266 | 1931 | Marmorosch Blank Collapses | P1 | G | D | WAL/MOL/ROM | ECO | rtl_1929_done; worse if rtl_eco_stab_loan; bonus if rtl_eco_industry_law | A: rtl_eco_bank_rescued | broadened tags WAL/MOL/ROM (Bucharest bank: WAL/ROM) |
| 880025267 | 1931 | The Sacrifice Curves | P2 | G | R | ROM | ECO | rtl_1929_done; deeper cuts if rtl_eco_bank_rescued or rtl_eco_stab_loan | - |  |
| 880025268 | 1932 | Relief for Indebted Farmers | P2 | G | R | ROM | PQ,ECO | rtl_1929_done; bonus if rtl_land_promise and rtl_1921_a; worse if rtl_land_promise_withheld; cheaper if rtl_pq_small_lots | - |  |
| 880025269 | 1932 | Talks at Riga | P3 | G | R+O | ROM | BES,DIP | owns P_CHISINAU | - |  |
| 880025270 | 1933 | The Skoda Affair | P2 | G | R | ROM | POL | - | - |  |
| 880025271 | 1933 | The Ploughmen's Front | P3 | G | R+O | ROM | TR,LEFT | owns P_CLUJ | - |  |
| 880025272 | 1934 | Relations with Moscow | P2 | G | R+O | ROM | BES,DIP | owns P_CHISINAU; text varies with rtl_sov_protocol | - |  |
| 880025273 | 1934 | Romanian Staff First | P3 | G | R | ROM | POL | - | - |  |
| 880025274 | 1934 | The Duca Trial | P2 | G | R | ROM | FR | rtl_1933_done | - |  |
| 880025275 | 1934 | The 1934 Earthquake | P3 | G | D | WAL/MOL/ROM | DIS | - | - | broadened tags WAL/MOL/ROM |
| 880025276 | 1935 | Stelescu Breaks with the Legion | P3 | G | R | ROM | FR | rtl_1933_a or rtl_ex_guard32 | A: rtl_fr_repressed |  |
| 880025277 | 1935 | Rearmament | P3 | G | R | ROM | - | - | - |  |
| 880025278 | 1936 | Murder in the Hospital | P2 | G | R | ROM | FR | rtl_nx_276_done | A: rtl_fr_repressed |  |
| 880025279 | 1936 | Legionaries to Spain | P3 | G | R | ROM | FR | -; AI weight up if rtl_fr_lenient, down if rtl_fr_repressed | - |  |
| 880025280 | 1936 | An Oil Peak | P3 | G | R+O | ROM | OIL,ECO | owns P_PLOIESTI; text by rtl_oil_burned / rtl_oil_captured | - |  |
| 880025281 | 1936 | The Targu Mures Congress | P3 | G | R+O | ROM | TR,FR | owns P_CLUJ; rtl_1935_done | A: rtl_fr_repressed |  |
