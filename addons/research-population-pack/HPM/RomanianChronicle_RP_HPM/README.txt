From Principalities to Kingdom - Research & Population (HPM build)
=====================================================================

An optional boost for role players who want an easier, story-driven run as
Romania. It is not a cheat pack: it gives Romania (WAL, MOL, ROM) moderate research
and population bonuses, in three tiers you choose, with nothing military. It does nothing until a human
player opts in, and it works with or without From Principalities to Kingdom itself.

Target base: Historical Project Mod 0.4.6 (https://github.com/arkhometha/Historical-Project-Mod, commit 09afcba, latest master).
Use the other build for the other base. The two builds are NOT interchangeable.

INSTALL (step by step, with a load check: see INSTALL.txt)
1. Extract RomanianChronicle_RP_HPM/ and RomanianChronicle_RP_HPM.mod into "Victoria 2/mod/".
2. Launch Historical Project Mod 0.4.6 alone once (builds caches), then relaunch with both
   Historical Project Mod 0.4.6 and "From Principalities to Kingdom - Research & Population (HPM)" ticked.
3. Saves are shared with the base (no own user_dir: Documents/Paradox Interactive/Victoria II/HPM).

HOW TO USE (before 1 Jan 1837, human players only)
- Decisions "Romania Boost: Light / Medium / Strong" pick one tier.
- Then optionally: "Human Romania Only" or "AI Romania Only".
  Neither = Romania whoever plays it. Any human (any country) sees these, so
  playing Austria you can still buff AI Romania.
- Optional, off by default: "Add Faster Assimilation".
- "Turn Off" is available at any time; re-enabling is only possible before 1837.
- Bonuses appear (or drop) within a month, and follow the tag through
  unification (WAL+MOL -> ROM).

TIER VALUES
                         Light    Medium   Strong
research points/day      0        +0.5     +3.5
  (1836 Wallachia total   ~1.2     ~1.9     ~6.8 per day; it grows later as
   literacy and your research % from techs rise)
research speed           +10%     +25%     +50%
education efficiency     +10%     +25%     +50%
population growth        +0.001   +0.002   +0.004
immigrant attraction     +25%     +50%     +100%
assimilation (opt-in)    +25%     +50%     +100%
For scale: fully funded good health care is +0.004 growth; the Very Easy
difficulty already gives the player +50% research and stacks with this pack.

HOW TO CONFIRM IT WORKS
The bonuses are "triggered modifiers" (common/triggered_modifiers.txt). The
game re-checks them once a month and, unlike event modifiers, does NOT show
them as icons in the Politics screen. Nothing on screen changes the moment you
click the decision. To check:
1. New game (1 Jan 1836), play as Wallachia or Moldavia.
2. Technology screen: note the research points per day (hover it for the
   breakdown).
3. Take "Romania Boost: Strong". A popup "Romania Boost: Strong is on" confirms
   the choice.
4. Unpause until the 2nd or 3rd of February 1836, then look again. The daily
   research points should be about 6.8 (Medium about 1.9, Light about 1.2).
5. Playing another country? Use the console: "tag WAL", check, "tag" back.
If nothing changes after a full month, check that this pack is ticked in the
launcher and that the decision text appeared in English (raw keys like
rtl_ck_enable_t3_title mean the pack's files did not load).

COMPATIBILITY
- Overrides one base file: common/triggered_modifiers.txt (full copy of
  HPM's file with rtl_ck_ blocks appended at the end). Any other mod that
  overrides the same file conflicts; whichever loads last wins.
- Multiplayer: the checksum changes, so every player must load the pack.
  Flags are global, so any human can switch it on.
- Event ids 880030001-880030003 (confirmation popups). Ids 880029NNN belong to
  From Principalities to Kingdom (owner-side events).

Credits: arkhometha and the HPM team; HFM/GFM teams (Historical-Expansion-Mod/Greater-Flavor-Mod).
