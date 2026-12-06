"""Subpage rooms: one 320x96 interior per page, each with the exit door at the left (x 14-32).

Writes briefs/<id>.json; run refkit plan on each into src/game/rooms/<id>.plan.json (see make_plans.sh).
EXIT_X in src/game/room.js must match the door centre (23).
"""
import json
import os

WW, WH = 320, 96
FLOOR = 85


def box(x, y, w, h):
    return [round(x / WW, 5), round(y / WH, 5), round(w / WW, 5), round(h / WH, 5)]


def S(id, plane, b, tone, **kw):
    return {"id": id, "plane": plane, "box": box(*b), "tone": tone, "role": kw.pop("role", "mass"), **kw}


def O(id, plane, pts, tone, **kw):
    return {"id": id, "plane": plane, "outline": [[round(x / WW, 5), round(y / WH, 5)] for x, y in pts], "tone": tone,
            "role": kw.pop("role", "mass"), **kw}


def lamp(x, y, color, radius=0.5):
    return {"x": round(x / WW, 5), "y": round(y / WH, 5), "radius": radius, "color": color, "plane": "play"}


def shell(wall, wall_pat, floor, floor_pat="boards"):
    """wall, floor (collision), skirting and the exit door with its frame"""
    return [
        S("wall", "far", (0, 0, WW, FLOOR + 2), wall, form="flat", pattern={"kind": wall_pat, "cell": 0.12}),
        S("skirting", "mid", (0, FLOOR - 4, WW, 4), "#1c1820", form="flat"),
        S("floor", "play", (0, FLOOR, WW, WH - FLOOR), floor, form="flat", pattern={"kind": floor_pat, "cell": 0.08}, cast="slab"),
        S("door-frame", "mid", (12, FLOOR - 33, 22, 33), "#2a2230", form="flat"),
        S("door", "play", (14, FLOOR - 30, 18, 30), "#4a3428", form="flat", pattern={"kind": "boards", "cell": 0.05}, cast="none"),
        S("door-knob", "play", (28, FLOOR - 16, 2, 2), "#c8a060", role="accent", cast="none"),
    ]


def about():
    sh = shell("#3e3448", "panels", "#6a5040")
    sh += [
        S("window", "far", (132, 14, 44, 34), "#18203a", role="opening", form="flat"),
        S("moon", "far", (160, 20, 6, 6), "#efe6c6", kind="ellipse", role="light", emis=100),
        S("win-bar-v", "mid", (153, 14, 2, 34), "#5a4a5e", form="flat"),
        S("win-bar-h", "mid", (132, 30, 44, 2), "#5a4a5e", form="flat"),
        S("sill", "mid", (128, 48, 52, 3), "#5a4a5e", form="flat"),
        S("shelf", "play", (70, 30, 34, FLOOR - 30), "#5a3e2e", form="flat", pattern={"kind": "boards", "cell": 0.06}, cast="none"),
        S("books-1", "play", (73, 34, 28, 10), "#7a4a5a", form="flat", pattern={"kind": "boards", "cell": 0.02}, cast="none", group="books"),
        S("books-2", "play", (73, 50, 28, 10), "#4a6a7a", form="flat", pattern={"kind": "boards", "cell": 0.02}, cast="none", group="books"),
        S("books-3", "play", (73, 66, 28, 10), "#7a6a3a", form="flat", pattern={"kind": "boards", "cell": 0.02}, cast="none", group="books"),
        S("photo", "far", (44, 24, 14, 16), "#c8b490", role="accent", form="flat"),
        S("desk", "play", (206, 60, 66, 4), "#6a5040", form="flat", cast="none"),
        S("desk-leg-l", "play", (208, 64, 3, FLOOR - 64), "#5a3e2e", form="flat", cast="none", group="leg"),
        S("desk-leg-r", "play", (267, 64, 3, FLOOR - 64), "#5a3e2e", form="flat", cast="none", group="leg"),
        S("monitor", "play", (222, 42, 24, 16), "#2a2a30", form="flat", cast="none"),
        S("screen", "play", (224, 44, 20, 12), "#91b2f0", role="light", emis=90),
        S("lamp-arm", "play", (258, 46, 2, 14), "#2a2a30", form="flat", cast="none"),
        S("lamp-head", "play", (254, 42, 8, 4), "#ffe0a0", role="light", emis=110),
        O("plant", "play", [(284, 72), (281, 60), (286, 52), (290, 60), (295, 50), (298, 62), (294, 72)], "#3b8270",
          form="relief", edge={"kind": "scallop", "amp": 0.02, "cell": 0.04}, cast="none"),
        S("pot", "play", (284, 72, 11, 13), "#9a6a4a", form="flat", cast="none"),
    ]
    return sh, [lamp(258, 46, "#ffd08a"), lamp(234, 50, "#91b2f0", 0.3)]


def portfolio():
    sh = shell("#5c5868", "panels", "#8a6a4a")
    art = [("#4f7fd9", "#2a3f70"), ("#d98a4f", "#6a3a20"), ("#4fd99a", "#20603f"), ("#b07fd9", "#4a2f6a")]
    lamps = []
    for i, (hi, lo) in enumerate(art):
        x = 58 + i * 64
        sh += [
            S(f"frame-{i}", "mid", (x, 20, 36, 28), "#c8a860", form="flat", group="frame"),
            S(f"canvas-{i}", "mid", (x + 3, 23, 30, 22), lo, form="flat", group="canvas"),
            O(f"paint-{i}", "mid", [(x + 3, 45), (x + 12, 30 + 3 * i), (x + 20, 38), (x + 33, 26 + 2 * i), (x + 33, 45)], hi, form="flat", group="paint"),
            S(f"spot-{i}", "mid", (x + 16, 8, 4, 3), "#fff0c8", role="light", emis=105, group="spot"),
        ]
        lamps.append(lamp(x + 18, 11, "#fff0c8", 0.32))
    sh += [
        S("bench", "play", (140, 68, 60, 5), "#5a4030", form="flat", cast="none"),
        S("bench-leg-l", "play", (144, 73, 3, FLOOR - 73), "#3a2a20", form="flat", cast="none", group="leg"),
        S("bench-leg-r", "play", (193, 73, 3, FLOOR - 73), "#3a2a20", form="flat", cast="none", group="leg"),
    ]
    return sh, lamps


def blog():
    sh = shell("#2f4a46", "courses", "#5a4232")
    books = ["#7a4a5a", "#4a6a7a", "#7a6a3a", "#5a7a4a", "#6a4a7a"]
    for i, x in enumerate([58, 150, 242]):
        sh.append(S(f"case-{i}", "play", (x, 12, 50, FLOOR - 12), "#4a3426", form="flat", cast="none", group="case"))
        for r in range(5):
            sh.append(S(f"row-{i}-{r}", "play", (x + 3, 16 + r * 14, 44, 11), books[(i + r) % 5], form="flat",
                        pattern={"kind": "boards", "cell": 0.02}, cast="none", group="row"))
    sh += [
        S("chair", "play", (116, 64, 26, 21), "#6a3a3a", form="flat", cast="none"),
        S("chair-back", "play", (116, 52, 8, 14), "#6a3a3a", form="flat", cast="none"),
        S("floor-lamp", "play", (134, 30, 2, FLOOR - 30), "#22262f", form="flat", cast="none"),
        S("floor-lamp-head", "play", (128, 26, 14, 6), "#ffe0a0", role="light", emis=108),
    ]
    return sh, [lamp(135, 30, "#ffd08a", 0.55)]


def archive():
    sh = shell("#4a4f5c", "panels", "#4a4a52", "tiles")
    for i in range(6):
        x = 52 + i * 40
        sh.append(S(f"cabinet-{i}", "play", (x, 44, 36, FLOOR - 44), "#6a7080", form="flat",
                    pattern={"kind": "panels", "cell": 0.1}, cast="none", group="cabinet"))
        for d in range(3):
            sh.append(S(f"handle-{i}-{d}", "play", (x + 15, 50 + d * 13, 6, 2), "#c8ccd6", role="accent", cast="none", group="handle"))
    for i, (x, w, h) in enumerate([(56, 22, 10), (98, 28, 12), (180, 20, 9), (222, 26, 11), (266, 22, 10)]):
        sh.append(S(f"box-{i}", "play", (x, 44 - h, w, h), "#9a8058", form="flat", cast="none", group="box"))
    lamps = []
    for i, x in enumerate([120, 232]):
        sh += [
            S(f"cord-{i}", "mid", (x, 0, 1, 12), "#1c1c22", form="flat", group="cord"),
            S(f"bulb-{i}", "mid", (x - 2, 12, 5, 5), "#fff0c8", kind="ellipse", role="light", emis=110, group="bulb"),
        ]
        lamps.append(lamp(x, 15, "#fff0c8", 0.5))
    return sh, lamps


def search():
    sh = shell("#1f2640", "courses", "#3a3a4a", "tiles")
    sh += [
        S("dome-slit", "far", (140, 0, 80, 52), "#0c1224", role="opening", form="flat"),
    ]
    for i, (x, y) in enumerate([(150, 8), (172, 22), (196, 6), (208, 30), (160, 40), (186, 44), (214, 16)]):
        sh.append(S(f"star-{i}", "far", (x, y, 1, 1), "#dfe6ff", role="light", emis=95, group="star"))
    sh += [
        S("chart", "far", (52, 20, 40, 28), "#2a3a66", form="flat"),
        S("chart-star-1", "far", (60, 28, 2, 2), "#9fc2f6", role="light", emis=90, group="chart-star"),
        S("chart-star-2", "far", (74, 34, 2, 2), "#9fc2f6", role="light", emis=90, group="chart-star"),
        S("chart-star-3", "far", (84, 24, 2, 2), "#9fc2f6", role="light", emis=90, group="chart-star"),
        O("tube", "play", [(168, 62), (206, 30), (212, 36), (174, 68)], "#8a90a8", form="flat", cast="none"),
        S("mount", "play", (170, 62, 10, 6), "#4a5068", form="flat", cast="none"),
        O("tripod", "play", [(175, 68), (162, FLOOR), (166, FLOOR), (175, 72), (184, FLOOR), (188, FLOOR)], "#3a4058", form="flat", cast="none"),
        S("desk", "play", (244, 62, 50, 4), "#4a4058", form="flat", cast="none"),
        S("desk-leg", "play", (246, 66, 3, FLOOR - 66), "#2a2838", form="flat", cast="none"),
        S("desk-leg-2", "play", (289, 66, 3, FLOOR - 66), "#2a2838", form="flat", cast="none"),
        S("desk-lamp", "play", (282, 54, 8, 4), "#9fc2f6", role="light", emis=100),
    ]
    return sh, [lamp(286, 58, "#9fc2f6", 0.45), lamp(180, 30, "#5a6a9a", 0.4)]


ROOMS = {"about": about, "portfolio": portfolio, "blog": blog, "archive": archive, "search": search}
os.makedirs("briefs", exist_ok=True)
for rid, fn in ROOMS.items():
    shapes, lamps = fn()
    brief = {
        "size": [WW, WH], "scene": [1, 1], "start": [round(60 / WW, 4), 1],
        "planes": ["mid", "far"], "backdrop": False, "shapes": shapes,
        "light": {
            "key": {"azimuth": 100, "elevation": 50, "behind": False, "color": "#8fa4d8", "intensity": 0.6},
            "fill": {"near": 0.55, "far": 0.55},
            "haze": {"color": "#2a3050", "from": 0.2, "to": 0.35},
            "lamps": lamps, "mirrors": [],
        },
        "motion": [],
        "regions": [],
    }
    with open(f"briefs/{rid}.json", "w", encoding="utf-8") as f:
        json.dump(brief, f, indent=1)
    print(rid, len(shapes), "shapes")
