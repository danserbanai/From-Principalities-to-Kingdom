From Principalities to Kingdom - a Romanian Victoria 2 flavour mod (GFM build, overlay submod)
Launcher name: "From Principalities to Kingdom (GFM)" (formerly "GFM - Romanian Chronicle 1836-1936")
========================================================================
Target: Greater Flavor Mod (Historical-Expansion-Mod/Greater-Flavor-Mod, December 2026), Victoria 2: Heart of Darkness 3.04.

What it adds (527 events in all, of which 207 in the original release and the rest in the expansion below; 12 decisions + 1 option decision; no base file is overridden)
1. Yearly chronicle - events/rtl_Chronicle.txt, 101 events, ids 880020001-880020101
   (id = 880020000 + year - 1835). One event per year 1836-1936 for Wallachia (WAL), Moldavia (MOL) or
   Romania (ROM or URP). Each fires once, within five years of its date, for whichever Romanian state exists.
   Option A is the historical choice (AI 75%), option B an alternative.
2. Disunited events - events/rtl_Disunited.txt, 42 events, ids 880021056-880021189.
   Wallachia/Moldavia versions of a year's event that fire only while no union (ROM or URP) exists.
3. Event chains - events/rtl_Chains.txt, 21 events in 7 chains, ids 880022000-880022602.
   Step 1 of a chain fires (mean time 3 months) only after the yearly event of its anchor year has fired
   (global flag rtl_<year>_done) and within five years of it; every later step is is_triggered_only and is
   fired from the options of the step before, after a delay in days.
  - 1848w: 4 steps, ids 880022000-880022003, tags WAL/ROM/URP, starts after the yearly 1848 event (The Proclamation of Islaz; The Provisional Government; Ottoman and Russian Troops Enter Bucharest; The Exiles of 1848)
  - 1848m: 3 steps, ids 880022100-880022102, tags MOL, starts after the yearly 1848 event (The Petition of Iasi; Sturdza Strikes First; Moldavian Exiles in the West)
  - union: 2 steps, ids 880022200-880022201, tags WAL/MOL/ROM/URP, starts after the yearly 1857 event (The Osborne Bargain; The Four Points)
  - cuza: 3 steps, ids 880022300-880022302, tags ROM/URP, starts after the yearly 1863 event (Deadlock with the Assembly; The Plebiscite; The Monstrous Coalition)
  - indep: 3 steps, ids 880022400-880022402, tags ROM/URP, starts after the yearly 1877 event (Guns on the Danube; Crossing the Danube; Plevna and Grivita)
  - rev1907: 3 steps, ids 880022500-880022502, tags ROM/URP, starts after the yearly 1907 event (The Revolt Spreads; The Army Is Called Out; Agrarian Laws)
  - ww1: 3 steps, ids 880022600-880022602, tags ROM/URP, starts after the yearly 1916 event (Disaster at Turtucaia; The Typhus Winter; The Treasure in Moscow)
4. Decisions - decisions/rtl_Decisions.txt, 12 once-per-game reforms and projects for WAL/MOL/ROM or URP,
   each with a year window. Ten of them are the playable form of a yearly event's option: they disappear once
   that option was chosen, and taking one first marks the yearly event as done (so the same bonus is never
   paid twice and the same news is never told twice). The Constanta decisions need province 674 (Dobruja),
   which both bases hand to Romania at the Congress of Berlin. Haret's school reform needs a school system
   (school_reforms above no_schools), e.g. from the 1864 primary-schooling decision.
  - rtl_dec_secularise_monasteries (1863-1874, cost 0); stands in for option A of the 1863 yearly event: Secularise the Dedicated Monasteries
  - rtl_dec_rural_law_1864 (1864-1879, cost 10000); stands in for option A of the 1864 yearly event: The Rural Law of 1864
  - rtl_dec_primary_schools_1864 (1864-1899, cost 8000): Free Compulsory Primary Schooling
  - rtl_dec_universities (1860-1879, cost 6000); stands in for option B of the 1860 yearly event: Found the Universities of Iasi and Bucharest
  - rtl_dec_romanian_academy (1866-1889, cost 3000): Found the Romanian Academy
  - rtl_dec_adopt_leu (1867-1889, cost 4000); stands in for option A of the 1867 yearly event: Adopt the Leu
  - rtl_dec_national_bank (1880-1899, cost 10000); stands in for option A of the 1880 yearly event: Found the National Bank
  - rtl_dec_state_railways (1880-1899, cost 15000); stands in for option B of the 1880 yearly event: Create the State Railways (CFR)
  - rtl_dec_cernavoda_bridge (1890-1904, cost 15000); stands in for option A of the 1895 yearly event: The King Carol I Bridge at Cernavoda
  - rtl_dec_port_of_constanta (1896-1911, cost 20000); stands in for option A of the 1896 yearly event: Modernise the Port of Constanta
  - rtl_dec_haret_school_reform (1897-1911, cost 12000); stands in for option A of the 1897 yearly event: Spiru Haret's School Reform
  - rtl_dec_land_reform_1921 (1921-1934, cost 20000); stands in for option A of the 1921 yearly event: The Land Reform of 1921
5. Consequence events - events/rtl_Consequences.txt, 15 events, ids 880023500-880023514.
   Each needs the flag of an earlier yearly choice (rtl_<year>_a / rtl_<year>_b) and fires once in a short
   window. Texts say "Historical consequence" or "Alternate history".
6. Extra and borderlands events - events/rtl_Extra.txt, 28 events, ids 880024001-880024028.
   Second events in busy years, and news of the Romanians of Transylvania, Bukovina and Bessarabia
   (flavour effects only, no territory).

Flags (all global, prefix rtl_)
- rtl_<year>_done, rtl_<year>_a / rtl_<year>_b: yearly event answered (and with which option).
- rtl_<year>_alt, rtl_<year>_alt_a / _alt_b: disunited event answered.
- rtl_ch_<chain>_started, rtl_ch_<chain>_s<step><A|B|C>, rtl_ch_<chain>_done: chain progress and choices.
- rtl_dec_<name>: decision taken. rtl_cq_<n>_done: consequence fired. rtl_ex_<slug>: extra event fired.
- rtl_chronicle_disabled: the opt-out (below). Every event trigger and decision potential checks it.

Opt-out
- Decision 'Disable the Romanian Chronicle' (rtl_disable_chronicle; players only, WAL/MOL/ROM or URP, before 1837)
  sets rtl_chronicle_disabled and switches off every event and decision of this submod.

Effects are flavour-scale: prestige, treasury, research points, plurality, Romanian pop consciousness/militancy,
infamy, and timed modifiers that already exist in the base (customs_union, begin_revolution, military_reform,
educational_reform, central_bank_established, economic_boom, drive_to_reunify, war_propaganda,
national_instability, national_confusion, great_depression, reading). Nothing changes tags, borders or wars;
union, independence and borders stay under the base mod's own decisions and events.

GFM note: GFM turns Wallachia and Moldavia into the United Principalities (URP) at the Treaty of Paris, and URP
becomes ROM only with its 'Become Romania' decision (~1866-1878). Everything that accepts ROM also accepts URP.

Install
1. Extract GFM_RomanianChronicle/ and GFM_RomanianChronicle.mod into Victoria 2/mod/.
2. Launch GFM alone once, then tick both GFM and this submod in the launcher.
3. Preview from the console: event <id> ROM (yearly ids 880020001-880020101; id = 880020000 + year - 1835).

Multiplayer: every player needs the identical files (the checksum changes).

Quality gate exceptions
- OPT-NONE (MINOR): no base game-option flag is referenced. The chronicle is straight history with no joke,
  fantasy, bankruptcy or workplace content, so none of the base options apply; it has its own opt-out decision.
Not verifiable here: in-game behaviour (event timing, AI choices, rendering of text) was not tested in the game.
Sources: see TIMELINE.md (reference works and per-item sources).
Credits: the GFM team (chaotea), HFM and HPM contributors.

=== EVENT EXPANSION (built up to phase 6 of 6) ===
- Phase 1: P1 spine (31 rows), chains tr1848 and u1918, WAL/MOL mirrors of the 1888 rising and 1889 land act, R2 gate on 1878.
- Phase 2: news pack (Transylvania, Banat, Bukovina, Bessarabia news rows).
- Phase 3: war and gated rows, chain ww1b, Great War retrofits R1 and R3, the Central Powers pack and branch/glue events.
- Phase 4: remaining P2/P3 flavour rows and the merges.
- Phase 5: the 20 sensitive rows (neutral wording, historical option drives AI weights).
- Phase 6: owner-side events for the foreign owners of Romanian-inhabited lands, retrofits R4 and R5.
New event files (313 events in total):
  events/rtl_X_Glue.txt: 9 events
  events/rtl_X_Interwar.txt: 51 events
  events/rtl_X_Kingdom.txt: 95 events
  events/rtl_X_Mirrors.txt: 6 events
  events/rtl_X_News.txt: 66 events
  events/rtl_X_Owners.txt: 19 events
  events/rtl_X_Principalities.txt: 46 events
  events/rtl_X_War.txt: 21 events
Ids: 880025001-880025281 are the rows of the expansion table (gaps are rows merged into another event);
880026NNN / 880027NNN are the Wallachia / Moldavia versions of row NNN for a game where the principalities never unite;
880028NNN are branch and glue events; 880029NNN are the versions of row NNN for the foreign owner of the province.
Flags (global): rtl_nx_NNN_done/_a/_b per row, rtl_nx_NNN_alt* for the WAL/MOL versions, rtl_nx_NNN_own* for owner
versions, plus semantic flags (rtl_tr_*, rtl_pq_*, rtl_dq_*, rtl_eco_*, rtl_fr_*, rtl_jq_*, rtl_bes_*, rtl_ww_* ...).
Real effects are now used where history calls for them: reforms (suffrage 1917/1919), cores (Transylvania after Arad,
Bessarabia, the Banat claim), casus belli, alliances (Poland 1921) and, in one case, a province transfer (Bessarabia 1918,
only on the Sfatul Tarii request, while Russia is exhausted and not at war with Romania).
Events check the real game state (war, ownership, vassal status, Great War flag in_great_war); an event whose
prerequisite never happens in your game stays silent, and some events can fire a little earlier or later than in history.
Changed shipped events (retrofits approved by the author) are listed in CHANGED_FILES.md.
Savegames: start a new game. Old saves load, but rows whose date has passed will not fire.
Not tested in game: event timing, AI choices and on-screen text were checked only by static validation (QUALITY_GATE.txt).

=== IF NO EVENT APPEARS ===
1. Folder layout: Victoria 2/mod/ must hold GFM_RomanianChronicle.mod and the folder GFM_RomanianChronicle/ side by side,
   with events/ directly inside that folder. Windows "Extract All" adds an extra folder named after the zip; move the
   two items up out of it.
2. In the launcher tick both the base mod and this submod. Start a NEW game.
3. In the first days of 1836 a notice "From Principalities to Kingdom is loaded" appears for the human player, whatever the tag.
   No notice means the submod is not loaded (see 1 and 2).
4. The yearly events fire for Wallachia, Moldavia or Romania only. Do not take the decision "Disable From
   Principalities to Kingdom" (available before 1837).
5. Console test: press ~ and type  event 880020001 WAL  (or  event 880025002 MOL ). If nothing shows, the files are
   not loaded; if raw keys like EVTNAME880020001 show, the localisation folder is missing.
6. Logs: Documents/Paradox Interactive/Victoria II/logs/error.log (and the same under the base mod's user folder).

=== v1.1.1: EFFECTS STAY ON ROMANIAN LAND ===
- Province effects (war damage, rebuilding, immigration, pop militancy) on Bucharest, Iasi, Galati, Cluj, Sibiu,
  Chisinau, Balti, Cernauti and other cities now apply only while Romania owns that province. Before, they hit
  the province whoever owned it. Relations with the owner of Budapest or Cluj, cores and casus belli are unchanged.
- Safe to update a running v1.1.0 campaign: no event ids, flags or localisation changed.

=== v1.1.0: HISTORY CAN DIVERGE ===
- 298 events used to test only the country and the year. Each now also tests the game itself:
  milestones (union, independence, the kingdom, the Balkan and Great War outcomes, Greater Romania) fire when your
  game reaches them, up to 10 years early for union, independence and the kingdom and up to 10 years late, and
  their titles no longer carry a year; context events need the world they describe (Ottoman suzerainty, a
  parliament, a monarch, the foreign countries involved) within 3 years of their date; flavour events need the
  place or technology they mention, also within 3 years.
- An event whose prerequisite never happens stays silent, and so do the events that follow from it.

=== GFM COMPATIBILITY (current GFM: Historical-Expansion-Mod/Greater-Flavor-Mod, December 2026) ===
- Current GFM has no URP tag: the union goes straight to ROM (GFM event 97513). All URP tests were removed;
  where this README says "ROM or URP", read ROM.
- GFM tells several Romanian stories itself (events and decisions FlavourMod_Romania). So that they do not show
  twice, the yearly events for 1848, 1849, 1858, 1859, 1864 and 1866 check GFM's flags (wallachian_revolution,
  moldavia_revolution, convention_of_balta_liman, pressuring_ottomans/unionist_momentum, cuza_romania,
  ioan_cuzas_reforms, carol_i). If GFM's story has happened, a short chronicle note (events/rtl_GFM_Compat.txt,
  880028113-880028131) fires instead, with the same options and flags; otherwise the original event fires from the
  following year. The 1848 chains do not start after GFM's own revolution, and the last step of the Cuza chain
  is skipped once GFM has toppled Cuza.
- Localisation files are named 0000000_* so they load before GFM's lowest file (000000_*).
