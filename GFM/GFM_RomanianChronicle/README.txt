

=== EVENT EXPANSION (built up to phase 6 of 6) ===
- Phase 1: P1 spine (31 rows), chains tr1848 and u1918, WAL/MOL mirrors of the 1888 rising and 1889 land act, R2 gate on 1878.
- Phase 2: news pack (Transylvania, Banat, Bukovina, Bessarabia news rows).
- Phase 3: war and gated rows, chain ww1b, Great War retrofits R1 and R3, the Central Powers pack and branch/glue events.
- Phase 4: remaining P2/P3 flavour rows and the merges.
- Phase 5: the 20 sensitive rows (neutral wording, historical option drives AI weights).
- Phase 6: owner-side events for Austria/Hungary/Russia/the Ottomans, retrofits R4 and R5.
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
GFM: every ROM trigger also accepts URP. GFM's own Romania content (FlavourMod_Romania: the 1848 revolution,
Balta Liman, the Great Fire, Cuza's reforms decision, Become Romania) is left untouched; the expansion adds no
event about the same moment, and its effects do not repeat those of GFM's decisions.
