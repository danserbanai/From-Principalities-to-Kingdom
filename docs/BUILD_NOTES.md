# Romanian Chronicle event expansion: build notes (4 Dec 2026)

Final packages: `phase6/RomanianChronicle_HPM_phase6.zip` and `phase6/RomanianChronicle_GFM_phase6.zip` (each phase folder holds the cumulative build up to that phase). Quality gate: PASS on both bases at every phase (0 blocker, 0 major, 0 minor); extra checks (pictures, modifiers, reforms, CB types, tags, ideologies and issues, flag setters/readers, callers of triggered-only events) PASS.

## What is in the final build
- 313 new events: 279 table rows (281 minus the 2 rows folded into other events: 217, 222), 6 WAL/MOL mirrors (rows 131, 143, 146), 9 branch/glue events (880028001-006, 010-012), 19 owner-side events (880029NNN).
- Retrofits of shipped events R1-R5 (listed in each package's CHANGED_FILES.md).
- 75 semantic flags, every one set and read; no flag is read without a setter.

## Deviations from the plan, and why
- Province 795 in section 11 is Bor (Serbia) in both bases. Transylvania tests use Cluj (654). Other ids, identical in HPM and GFM: Bucharest 664, Iasi 670, Braila 668, Galati 673, Prahova/Ploiesti = Tirgoviste 667, Sibiu 657, Timisoara 652, Oradea 647, Maramures/Sighet = Szatmar 651, Cernauti 662, Chisinau 676, Balti 677, Izmail 678, Silistra 818, Pokuttya = Stanislavov 953, Budapest 641, Constanta 674.
- Both bases use the `in_great_war` country flag; the Great War gate is the same in HPM and GFM. The tag-free test `war_countries = { owns = P }` is used for "at war with the owner of P".
- Rows 124 and 127 were built in phase 1 and row 120 in phase 3, because rows 128, 132 and 143 need them.
- 1848 (Dan, 4 Dec): no merges. 035 Mihalt and 036 Lugoj are separate news events and 040 Cholera Year fires from 1848 (window 1848-1850). 1848 has 9 new events plus the shipped ones and may exceed ten.
- Folded rows: 217 into 212 (plus an owner-side 880029217), 222 into 214. Rows 025, 032, 076, 147 and 240 stay separate follow-up events, so no shipped localisation was edited.
- Year fallbacks were dropped (Dan's answer 5), except the 1879 fallback on the R2 gate of yearly 1878, which prevents a deadlock with 880025117.
- Real effects: suffrage reform (219, or 234 if 219 did not), cores (Transylvania after Arad, Bessarabia, the Banat claim), casus belli (Bulgaria 1900, the owner of Transylvania after Arad, the owner of Bessarabia in the Central Powers branch), alliance with Poland (241), population resettlement modifiers (Dobruja, Silistra), and one province transfer: 880025223 hands provinces 676-678 to Romania only after the Sfatul Tarii news (rtl_ex_sfatul17), while Romania does not own Chisinau, and while the Russian owner is not at war with Romania and is exhausted (war exhaustion 40+, a recent lost war, or 5% revolt).
- Far-right and sensitive rows use the historical option for AI weights (for example LANC tolerated, Targu Mures congress allowed, Stelescu's killers punished). Restrictive options only cost relations and prestige.
- Low-confidence rows checked and kept, with corrected text: 010 (Leonte Radu's 1839 plot for a Moldavia-Wallachia-Serbia confederation; it 'came to nothing'; e-istorica.ro), 102 (Ismail, Vilkovo and Cahul, Jan-Feb 1872; US consul Peixotto, FRUS 1872 doc 473), 199 (Carp's 1911 annulment of the Bucharest tramway company, opposition walkout, Carp resigns April 1912; adevarul.ro). New options for 199: push the annulment through / back down.
- No owner-side event exists for the Ottomans: no table row is set in Dobruja before 1878.
- Soviet relations use RUS in HPM (no Soviet tag) and RUS + SOV in GFM.
- GFM: its own Romania content (FlavourMod_Romania events 97530-97538, decisions proclamation_of_islaz, ioan_cuzas_reforms, become_romania, abolish_slavery_romania) is untouched. No new row repeats those moments or their reform effects. GFM has no `cuza_romania` or `carol_i` flag; the guards that matter are `wallachian_revolution` and `ioan_cuzas_reforms`, and nothing new overlaps them.

## Load per year
New events per year stay at 7 or fewer except 1918 (11 written, but several exclude each other: 880028003 vs the u1918 chain, 880028005 vs 227/230). With shipped events the realistic 1918 maximum is about 10.

## Not tested in game
Event timing, AI choices, on-screen text, the Bessarabia transfer and the Great War branches were checked only statically. Suggested tests are in section 8 and 10.5 of the logic plan; console `event <id> ROM` tests text and effects only.
