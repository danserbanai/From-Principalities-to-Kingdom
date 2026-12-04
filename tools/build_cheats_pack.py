"""Generate the From Principalities to Kingdom Research & Population add-on for HPM and GFM."""
import os, shutil, sys

BASES = {
    "HPM": dict(src="/tmp/bases/Historical-Project-Mod/HPM", folder="RomanianChronicle_RP_HPM",
                tags=["WAL", "MOL", "ROM"], loc="000_rtl_ck.csv", basename="Historical Project Mod 0.4.6",
                label="HPM", ver="HPM 0.4.6", user_dir="HPM", commit="09afcba, latest master", repo="https://github.com/arkhometha/Historical-Project-Mod"),
    # Current GFM is Historical-Expansion-Mod/Greater-Flavor-Mod (checked at 9a35e18, 3 Dec 2026).
    # It has no URP tag (Wallachia + Moldavia become ROM directly), and its lowest loc
    # files are 000000_*, so this pack's loc file needs seven leading zeros to load first.
    "GFM": dict(src="/tmp/bases2/hgfm/GFM", folder="RomanianChronicle_RP_GFM",
                tags=["WAL", "MOL", "ROM"], loc="0000000_rtl_ck.csv", basename="Greater Flavor Mod",
                label="GFM", ver="GFM", commit="9a35e18, 3 Dec 2026", user_dir="GFM",
                repo="https://github.com/Historical-Expansion-Mod/Greater-Flavor-Mod"),
}

# research_points calibrated on Dan's 1836 test (Wallachia, old Strong = +1.5/day
# gave 3.83/day in total). Daily RP = (1 + research %) x flat points + pop research,
# so in 1836 Wallachia lands near 1.2 / 1.9 / 6.8 points a day (Dan: Strong = original +1.5 plus 2).
TARGET = {1: "1.2", 2: "1.9", 3: "6.8"}
EVENT_BASE = 880030000  # 880030001-880030003: confirmation popups (880029NNN is the Chronicle's)

TIERS = {  # tier: (name, research_points, research_pct, edu, growth, immigration, assimilation)
    1: ("Light", 0, 0.10, 0.10, 0.001, 0.25, 0.25),
    2: ("Medium", 0.5, 0.25, 0.25, 0.002, 0.50, 0.50),
    3: ("Strong", 3.5, 0.50, 0.50, 0.004, 1.00, 1.00),
}

SCOPE = """        OR = {
            AND = {
                NOT = { has_global_flag = rtl_ck_human_only }
                NOT = { has_global_flag = rtl_ck_ai_only }
            }
            AND = { has_global_flag = rtl_ck_human_only ai = no }
            AND = { has_global_flag = rtl_ck_ai_only ai = yes }
        }"""


def num(v):
    s = ("%.3f" % v).rstrip("0").rstrip(".")
    return s


def modifiers(tags):
    tagline = "        OR = { " + " ".join("tag = %s" % t for t in tags) + " }"
    out = ["", "", "# ---------------------------------------------------------------",
           "# From Principalities to Kingdom - Research & Population (rtl_ck_)",
           "# Appended to the base file unchanged above. Off unless a human",
           "# player enables a tier with the rtl_ck_ decisions before 1837.",
           "# ---------------------------------------------------------------", ""]
    for t, (name, rp, rpm, edu, gr, imm, asm) in TIERS.items():
        body = []
        if rp:
            body.append("    research_points = %s" % num(rp))
        body += ["    research_points_modifier = %s" % num(rpm),
                 "    education_efficiency_modifier = %s" % num(edu)]
        blocks = [("rtl_ck_research_t%d" % t, [], body, 10),
                  ("rtl_ck_population_t%d" % t, [],
                   ["    global_population_growth = %s" % num(gr),
                    "    global_immigrant_attract = %s" % num(imm)], 19),
                  ("rtl_ck_assim_t%d" % t, ["        has_global_flag = rtl_ck_assim"],
                   ["    global_assimilation_rate = %s" % num(asm)], 19)]
        for key, extra, lines, icon in blocks:
            out += ["%s = {" % key, "    trigger = {",
                    "        has_global_flag = rtl_ck_t%d" % t] + extra + [tagline, SCOPE, "    }"] \
                + lines + ["    icon = %d" % icon, "}", ""]
    return "\n".join(out)


def decision(name, potential, effect, extra_alert="no"):
    return """    %s = {
        picture = starting_options
        alert = %s
        potential = {
%s
        }
        allow = {
        }
        effect = {
%s
        }
        ai_will_do = { factor = 0 }
    }
""" % (name, extra_alert, "\n".join("            " + p for p in potential),
       "\n".join("            " + e for e in effect))


NO_TIER = ["NOT = { has_global_flag = rtl_ck_t1 }", "NOT = { has_global_flag = rtl_ck_t2 }",
           "NOT = { has_global_flag = rtl_ck_t3 }"]
ANY_TIER = ["OR = {", "    has_global_flag = rtl_ck_t1", "    has_global_flag = rtl_ck_t2",
            "    has_global_flag = rtl_ck_t3", "}"]
EARLY = ["ai = no", "NOT = { year = 1837 }"]
NO_SCOPE = ["NOT = { has_global_flag = rtl_ck_human_only }", "NOT = { has_global_flag = rtl_ck_ai_only }"]


def decisions():
    d = ["# From Principalities to Kingdom - Research & Population: opt-in decisions.",
         "# Human players only, before 1837. All flags are global, so any human",
         "# player (whatever tag) can switch the pack on for Romania.",
         "political_decisions = {", ""]
    for t in TIERS:
        d.append(decision("rtl_ck_enable_t%d" % t, EARLY + NO_TIER,
                          ["set_global_flag = rtl_ck_t%d" % t, "country_event = %d" % (EVENT_BASE + t)]))
    d.append(decision("rtl_ck_scope_human", EARLY + ANY_TIER + NO_SCOPE, ["set_global_flag = rtl_ck_human_only"]))
    d.append(decision("rtl_ck_scope_ai", EARLY + ANY_TIER + NO_SCOPE, ["set_global_flag = rtl_ck_ai_only"]))
    d.append(decision("rtl_ck_enable_assimilation",
                      EARLY + ANY_TIER + ["NOT = { has_global_flag = rtl_ck_assim }"],
                      ["set_global_flag = rtl_ck_assim"]))
    d.append(decision("rtl_ck_disable", ["ai = no"] + ANY_TIER,
                      ["clr_global_flag = rtl_ck_t1", "clr_global_flag = rtl_ck_t2",
                       "clr_global_flag = rtl_ck_t3", "clr_global_flag = rtl_ck_human_only",
                       "clr_global_flag = rtl_ck_ai_only", "clr_global_flag = rtl_ck_assim"]))
    d.append("}")
    return "\n".join(d) + "\n"


def events():
    out = ["# Research & Population add-on: confirmation popups, fired by the tier decisions.",
           "# Shown only to the player who took the decision. No effects.", ""]
    for t in TIERS:
        i = EVENT_BASE + t
        out += ["country_event = {", "    id = %d" % i, '    title = "EVTNAME%d"' % i,
                '    desc = "EVTDESC%d"' % i, '    picture = "deliberation"', "",
                "    is_triggered_only = yes", "",
                "    option = {", '        name = "EVTOPTA%d"' % i, "        ai_chance = { factor = 1 }",
                "    }", "}", ""]
    return "\n".join(out)


def loc(tags):
    who = "Wallachia, Moldavia and Romania" + (" (and the United Principalities)" if "URP" in tags else "")
    rows = []
    for t, (name, rp, rpm, edu, gr, imm, asm) in TIERS.items():
        rp_txt = ("+%s research points per day, " % num(rp)) if rp else ""
        cheat = " Strong makes for a much easier game." if t == 3 else ""
        i = EVENT_BASE + t
        rows += [
            ("EVTNAME%d" % i, "Romania Boost: %s is on" % name),
            ("EVTDESC%d" % i,
             "The Romania Boost (%s) is now switched on for %s. From Romania's next monthly check, "
             "expect about %s research points a day in 1836 (%s+%d%% research speed), +%d%% education efficiency, "
             "+%s population growth and +%d%% immigrant attraction.\\n\\n"
             "The bonus does not show as an icon. To see it, compare the daily research points in the Technology screen "
             "now and after the first of next month. Use the decisions to limit it to a human or AI Romania, "
             "to add faster assimilation, or to turn it off."
             % (name, who, TARGET[t], rp_txt, rpm * 100, edu * 100, num(gr), imm * 100)),
            ("EVTOPTA%d" % i, "Good."),
            ("rtl_ck_enable_t%d_title" % t, "Romania Boost: %s" % name),
            ("rtl_ck_enable_t%d_desc" % t,
             "An optional boost for role players who want an easier run with %s, from the Research & Population add-on of From Principalities to Kingdom. "
             "Gives %s+%d%% research speed, +%d%% education efficiency, +%s population growth and +%d%% immigrant attraction. For Wallachia in 1836 that is about %s research points a day in total.%s "
             "By default it applies whoever plays Romania, and you can narrow that next. Only one tier can be active.\\n\\n"
             "The bonus is a monthly triggered modifier: it switches on at Romania's next monthly check (up to one month), "
             "and the game does not show it as an icon in the Politics screen. To confirm it, compare Romania's daily research points "
             "in the Technology screen before and after the next month starts."
             % (who, rp_txt, rpm * 100, edu * 100, num(gr), imm * 100, TARGET[t], cheat)),
            ("rtl_ck_research_t%d" % t, "Romania Boost: Research (%s)" % name),
            ("rtl_ck_research_t%d_desc" % t, "Optional Research & Population Pack bonus to research and education."),
            ("rtl_ck_population_t%d" % t, "Romania Boost: Population (%s)" % name),
            ("rtl_ck_population_t%d_desc" % t, "Optional Research & Population Pack bonus to population growth and immigration."),
            ("rtl_ck_assim_t%d" % t, "Romania Boost: Assimilation (%s)" % name),
            ("rtl_ck_assim_t%d_desc" % t, "Optional Research & Population Pack bonus: faster assimilation of minorities."),
        ]
    rows += [
        ("rtl_ck_scope_human_title", "Romania Boost: Human Romania Only"),
        ("rtl_ck_scope_human_desc", "The Romania Boost applies only while a human plays Wallachia, Moldavia or Romania. If the AI holds the tag, it gets nothing."),
        ("rtl_ck_scope_ai_title", "Romania Boost: AI Romania Only"),
        ("rtl_ck_scope_ai_desc", "The Romania Boost applies only while the AI plays Wallachia, Moldavia or Romania. Use this to make AI Romania stronger while you play another country."),
        ("rtl_ck_enable_assimilation_title", "Romania Boost: Add Faster Assimilation"),
        ("rtl_ck_enable_assimilation_desc", "Optional extra, off by default. Minorities in Romanian provinces assimilate into the Romanian culture faster, at the strength of the chosen tier."),
        ("rtl_ck_disable_title", "Romania Boost: Turn Off"),
        ("rtl_ck_disable_desc", "Removes every Romania Boost bonus within a month. It can only be switched back on before 1837."),
    ]
    out = []
    for k, v in rows:
        assert ";" not in v
        out.append("%s;%s;;;;;;;;;;;;;" % (k, v))
    return "\n".join(out) + "\n"


def readme(b):
    tags = ", ".join(b["tags"])
    return f"""From Principalities to Kingdom - Research & Population ({b['label']} build)
=====================================================================

An optional boost for role players who want an easier, story-driven run as
Romania. It is not a cheat pack: it gives Romania ({tags}) moderate research
and population bonuses, in three tiers you choose, with nothing military. It does nothing until a human
player opts in, and it works with or without From Principalities to Kingdom itself.

Target base: {b['basename']} ({b['repo']}, commit {b['commit']}).
Use the other build for the other base. The two builds are NOT interchangeable.

INSTALL (step by step, with a load check: see INSTALL.txt)
1. Extract {b['folder']}/ and {b['folder']}.mod into "Victoria 2/mod/".
2. Launch {b['basename']} alone once (builds caches), then relaunch with both
   {b['basename']} and "From Principalities to Kingdom - Research & Population ({b['label']})" ticked.
3. Saves are shared with the base (no own user_dir: Documents/Paradox Interactive/Victoria II/{b['user_dir']}).

HOW TO USE (before 1 Jan 1837, human players only)
- Decisions "Romania Boost: Light / Medium / Strong" pick one tier.
- Then optionally: "Human Romania Only" or "AI Romania Only".
  Neither = Romania whoever plays it. Any human (any country) sees these, so
  playing Austria you can still buff AI Romania.
- Optional, off by default: "Add Faster Assimilation".
- "Turn Off" is available at any time; re-enabling is only possible before 1837.
- Bonuses appear (or drop) within a month, and follow the tag through
  unification (WAL+MOL -> ROM{', URP -> ROM' if 'URP' in b['tags'] else ''}).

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
  {b['label']}'s file with rtl_ck_ blocks appended at the end). Any other mod that
  overrides the same file conflicts; whichever loads last wins.
- Multiplayer: the checksum changes, so every player must load the pack.
  Flags are global, so any human can switch it on.
- Event ids 880030001-880030003 (confirmation popups). Ids 880029NNN belong to
  From Principalities to Kingdom (owner-side events).

Credits: arkhometha and the HPM team; HFM/GFM teams (Historical-Expansion-Mod/Greater-Flavor-Mod).
"""


def install(b):
    base_folder = b["user_dir"]
    zipname = b["folder"] + ".zip"
    return f"""Installing the Research & Population Pack ({b.get('ver', b['label'])} build), step by step
=========================================================================

1. FIND THE RIGHT MOD FOLDER
Victoria 2 reads mods from the GAME INSTALL folder, not from Documents.
- Steam: right-click Victoria 2 > Manage > Browse local files, e.g.
  C:\\Program Files (x86)\\Steam\\steamapps\\common\\Victoria 2\\  -> its mod\\ folder.
- GOG / other: the folder that holds v2game.exe, then mod\\.
- Documents\\Paradox Interactive\\Victoria II\\ is only for saves, logs and caches.
  Mods placed there are ignored.
You are in the right place if mod\\ already holds {base_folder}.mod and the {base_folder} folder.

2. PUT THE FILES THERE
{zipname} (or the repo folder addons/research-population-pack/{b['user_dir']}/) holds two items:
- {b['folder']}.mod
- the folder {b['folder']}
Drag BOTH items straight into mod\\. Afterwards mod\\ must contain:
  mod\\{base_folder}.mod
  mod\\{base_folder}\\...
  mod\\{b['folder']}.mod
  mod\\{b['folder']}\\common\\triggered_modifiers.txt   (and decisions\\, localisation\\)
Common mistakes:
- Windows "Extract All" creates mod\\{b['folder']}\\{b['folder']}\\..., one level too deep.
- Copying the files into the base mod's own mod\\{base_folder}\\ folder.
- A .mod file saved as {b['folder']}.mod.txt (turn on "File name extensions" in
  Explorer to see it).

3. CHECK THE BASE MOD'S NAME
Open mod\\{base_folder}.mod in Notepad. The first line must read
  name = "{b['basename']}"
If it says anything else, open mod\\{b['folder']}.mod and change the text inside
dependencies = {{ "..." }} to exactly the same name.

4. LAUNCH
Tick "{b['basename']}" and "From Principalities to Kingdom - Research & Population ({b['label']})"
in the launcher (plus From Principalities to Kingdom if you use it). If a tick doesn't stay,
click it again (known launcher quirk). Start a NEW game (1 January 1836).

5. LOAD CHECK (takes ten seconds)
Open the Politics screen > Decisions, before 1 January 1837, as a human player.
- Loaded: you see "Romania Boost: Light", "Romania Boost: Medium" and
  "Romania Boost: Strong", in English.
- Raw names such as rtl_ck_enable_t1_title: the decisions loaded but the
  localisation did not; check that localisation\\ was copied too.
- Nothing at all: the pack is not loaded. Recheck steps 1 to 4.
Taking a tier shows a popup "Romania Boost: <tier> is on". From the console,
"event 880030003" shows the Strong popup (text only, it switches nothing on).
To check that the bonuses themselves apply, see "HOW TO CONFIRM IT WORKS" in README.txt
(they show up at the next monthly check, not as an icon).
If it still fails, send Documents\\Paradox Interactive\\Victoria II\\logs\\error.log and a
screenshot of your mod\\ folder.
"""


def changed(b):
    return f"""# Changed base files

| File | Copied from | Change |
|---|---|---|
| common/triggered_modifiers.txt | {b.get('ver', b['label'])}, {b['repo']} at {b['commit']} | 9 `rtl_ck_*` blocks appended after the unchanged base content |

New files: decisions/rtl_Cheats.txt, events/rtl_ck_Boost.txt, localisation/{b['loc']}, README.txt, INSTALL.txt, CHANGED_FILES.md.

To rebase onto a newer {b.get('ver', b['label'])}: copy the new base file and re-append everything from the
`# From Principalities to Kingdom - Research & Population` comment block down.
"""


def build(key, outroot):
    b = BASES[key]
    root = os.path.join(outroot, b["folder"])
    shutil.rmtree(root, ignore_errors=True)
    for sub in ("common", "decisions", "events", "localisation"):
        os.makedirs(os.path.join(root, sub))
    base_tm = open(os.path.join(b["src"], "common/triggered_modifiers.txt"), "rb").read().decode("cp1252")
    if not base_tm.endswith("\n"):
        base_tm += "\n"
    files = {
        "common/triggered_modifiers.txt": base_tm + modifiers(b["tags"]),
        "decisions/rtl_Cheats.txt": decisions(),
        "events/rtl_ck_Boost.txt": events(),
        "localisation/" + b["loc"]: loc(b["tags"]),
        "README.txt": readme(b),
        "INSTALL.txt": install(b),
        "CHANGED_FILES.md": changed(b),
    }
    for rel, txt in files.items():
        with open(os.path.join(root, rel), "wb") as f:
            f.write(txt.encode("cp1252"))
    mod = ('name = "From Principalities to Kingdom - Research & Population (%s)"\n'
           'path = "mod/%s"\n'
           'dependencies = { "%s" }\n') % (b["label"], b["folder"], b["basename"])
    with open(os.path.join(outroot, b["folder"] + ".mod"), "wb") as f:
        f.write(mod.encode("cp1252"))


if __name__ == "__main__":
    out = sys.argv[1]
    for k in BASES:
        build(k, os.path.join(out, k))
