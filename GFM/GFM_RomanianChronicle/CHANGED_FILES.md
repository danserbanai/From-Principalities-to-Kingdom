# Overridden GFM files

None. This submod only adds new files:
- events/rtl_Chronicle.txt
- events/rtl_Disunited.txt
- events/rtl_Chains.txt
- events/rtl_Consequences.txt
- events/rtl_Extra.txt
- decisions/rtl_Options.txt
- decisions/rtl_Decisions.txt
- localisation/00000_rtl.csv
- localisation/00000_rtl_chains.csv
- localisation/00000_rtl_consequences.csv
- localisation/00000_rtl_decisions.csv
- localisation/00000_rtl_extra.csv

Counts: 207 events (rtl_Chronicle.txt 101, rtl_Disunited.txt 42, rtl_Chains.txt 21, rtl_Consequences.txt 15, rtl_Extra.txt 28), 12 decisions in rtl_Decisions.txt, 1 option decision in rtl_Options.txt.

## Event expansion: changed files of this submod (no base-mod file is overridden)
- events/rtl_Chronicle.txt: 880020043 (1878 Congress of Berlin) - R2: needs is_vassal = no or the indep chain started; waits for 880025117 San Stefano until 1879.
- events/rtl_Chronicle.txt: 880020081 (1916 war for Transylvania) - R1: needs war = yes and the Great War (in_great_war on us or an enemy).
- events/rtl_Chronicle.txt: 880020082 (1917 Marasesti) - R1: needs war = yes.
- events/rtl_Chains.txt: 880022600 (ww1 chain step 1, Turtucaia) - R1: needs war = yes and the Great War.
- events/rtl_Chronicle.txt: 880020083 (1918 Great Union) - R3: needs Romania to own Cluj (654), Cernauti (662) or Chisinau (676).
- events/rtl_Chronicle.txt: 880020084 (1919 Into Budapest, +3 infamy) - R3: needs war with the owner of Budapest (641); otherwise the new 880028004 "Neighbours in Turmoil" fires instead, without infamy.
- events/rtl_Chronicle.txt: 880020085 (1920 Trianon) - R3: needs Romania to own Cluj (654).
- decisions/rtl_Decisions.txt: rtl_dec_land_reform_1921 - R4: costs 12000 instead of 20000 if the King promised land (rtl_land_promise, row 880025218).
- events/rtl_Extra.txt: 880024020-880024028 (borderland news extras) - R5: tags broadened from ROM to WAL/MOL/ROM.
- events/rtl_LoadCheck.txt and localisation/0000000_rtl_loadcheck.csv: new load-check notice (880028099)
- v1.1.0 divergence: 298 date-only events now gated on the game (milestones 12, context 152, flavour 134); context and flavour windows cut to 3 years, milestones move with the game (Y-10 for union, independence and kingdom, up to Y+10) and lose the year in their titles
- GFM: URP tests removed from 15 files (current GFM has no URP tag; the union goes straight to ROM)
- GFM: events/rtl_Chronicle.txt: yearly 1848, 1849, 1858, 1859, 1864, 1866 fire only if GFM's own story has not (and from the following year); new events/rtl_GFM_Compat.txt (880028113, 114, 123, 124, 129, 131) are short chronicle notes with the same options and flags for when it has
- GFM: events/rtl_Chains.txt: the 1848 chains (880022000, 880022100) do not start when GFM's own revolution has fired for that principality; the last step of the Cuza chain (880022302) is skipped once GFM has toppled Cuza (carol_i)
- New files: events/rtl_X_*.txt and localisation/*rtl_x_*.csv.
- v1.1.1 ownership guard: every effect on a fixed province (any_pop, add_province_modifier) in events/rtl_X_Glue.txt, rtl_X_Interwar.txt, rtl_X_Kingdom.txt, rtl_X_Principalities.txt and rtl_X_War.txt is wrapped in random_owned = { limit = { province_id = N } ... }, so it applies only to a province the country owns (67 effects in 28 events)
