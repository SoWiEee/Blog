"""Home page street: a night street of five shopfronts (About, Portfolio, Blog, Archive, Search) and a notice board.

World 720x180 px (scene 2.25 frames of 320x180). Boxes are written in world px and divided here.
Door centres must match DOORS in src/game/street.js.
"""
import json

WW, WH = 720, 180
GROUND = 160  # top of the sidewalk


def box(x, y, w, h):
    return [round(x / WW, 5), round(y / WH, 5), round(w / WW, 5), round(h / WH, 5)]


def S(id, plane, b, tone, **kw):
    return {"id": id, "plane": plane, "box": box(*b), "tone": tone, "role": kw.pop("role", "mass"), **kw}


def O(id, plane, pts, tone, **kw):
    return {"id": id, "plane": plane, "outline": [[round(x / WW, 5), round(y / WH, 5)] for x, y in pts], "tone": tone,
            "role": kw.pop("role", "mass"), **kw}


shapes = [
    S("sky", "sky", (0, 0, WW, GROUND + 4), "#151b30", form="flat"),
    S("moon", "sky", (52, 18, 28, 12), "#efe6c6", kind="ellipse", role="light", emis=100),
]
# stars
for i, (x, y) in enumerate([(120, 14), (200, 30), (282, 10), (360, 24), (450, 12), (540, 34), (612, 16), (690, 28), (24, 40)]):
    shapes.append(S(f"star-{i}", "sky", (x, y, 1, 1), "#dfe6ff", role="light", emis=90, group="star"))

# far skyline: one silhouette with a few lit windows
sky_pts = [(0, GROUND), (0, 96), (40, 96), (40, 78), (76, 78), (76, 104), (118, 104), (118, 70), (150, 70), (150, 92),
           (210, 92), (210, 62), (236, 62), (236, 88), (300, 88), (300, 74), (348, 74), (348, 100), (402, 100),
           (402, 66), (430, 66), (430, 90), (490, 90), (490, 76), (540, 76), (540, 98), (590, 98), (590, 64),
           (622, 64), (622, 86), (680, 86), (680, 72), (720, 72), (720, GROUND)]
shapes.append(O("skyline", "far", sky_pts, "#2e3858", form="flat", pattern={"kind": "panels", "cell": 0.08}))
for i, (x, y) in enumerate([(124, 80), (138, 92), (216, 70), (222, 80), (310, 82), (408, 74), (416, 84), (498, 84), (596, 72), (606, 80), (690, 80)]):
    shapes.append(S(f"win-far-{i}", "far", (x, y, 3, 3), "#9a8458", role="light", emis=90, group="far-window"))

# mid: a row of roofs behind the shops, darker than the shops
shapes.append(S("backrow", "mid", (0, 92, WW, GROUND - 92), "#252c44", form="flat", pattern={"kind": "courses", "cell": 0.05}))

# the sidewalk (collision) and the kerb
shapes.append(S("ground", "play", (0, GROUND, WW, WH - GROUND), "#4a4f5e", form="flat", pattern={"kind": "tiles", "cell": 0.09}, cast="slab"))

# notice board near the start
shapes += [
    S("board-leg-l", "play", (40, 128, 3, 32), "#4a3a2c", form="flat", group="board-leg"),
    S("board-leg-r", "play", (77, 128, 3, 32), "#4a3a2c", form="flat", group="board-leg"),
    S("board", "play", (36, 108, 48, 30), "#8a6442", form="flat", pattern={"kind": "grain", "cell": 0.03}),
    S("note-1", "play", (40, 112, 10, 12), "#e6dcc4", form="flat", group="note"),
    S("note-2", "play", (53, 114, 12, 9), "#d8e2ee", form="flat", group="note"),
    S("note-3", "play", (68, 111, 11, 13), "#e6dcc4", form="flat", group="note"),
    S("note-4", "play", (46, 126, 14, 9), "#e9d8a8", form="flat", group="note"),
]

# five shops: (id, door centre x, height, wall tone, pattern, window tone, accent)
SHOPS = [
    ("about", 150, 84, "#6b4a3e", "courses", "#f2c27a"),
    ("portfolio", 270, 92, "#77705f", "panels", "#a9c4f0"),
    ("blog", 390, 100, "#355a55", "boards", "#f0c886"),
    ("archive", 510, 78, "#565c6a", "panels", "#d6dbe6"),
    ("search", 630, 74, "#2f3752", "courses", "#9fc2f6"),
]
regions = []
for sid, cx, h, wall, pat, win in SHOPS:
    x0, top = cx - 48, GROUND - h
    shapes += [
        S(f"{sid}-wall", "play", (x0, top, 96, h), wall, form="flat", pattern={"kind": pat, "cell": 0.05}, group="shop", cast="none"),
        S(f"{sid}-roof", "play", (x0 - 3, top - 4, 102, 5), "#2a2f3e", form="flat", group="roof", cast="none"),
        S(f"{sid}-door", "play", (cx - 9, GROUND - 30, 18, 30), "#2a2230", form="flat", pattern={"kind": "boards", "cell": 0.03}, group="door", cast="none"),
        S(f"{sid}-sign", "play", (cx - 29, GROUND - 42, 58, 10), "#d8e4ff", role="light", emis=95, group="sign"),
        S(f"{sid}-win-l", "play", (x0 + 8, GROUND - 46, 22, 26), win, role="light", emis=92, group="window"),
        S(f"{sid}-win-r", "play", (x0 + 66, GROUND - 46, 22, 26), win, role="light", emis=92, group="window"),
    ]
    if h >= 84:
        shapes.append(S(f"{sid}-win-up", "play", (cx - 10, top + 12, 20, 16), win, role="light", emis=90, group="window"))
    regions.append({"name": sid, "box": box(x0, top, 96, h), "shape": f"{sid}-wall"})
# the observatory dome on the search shop
shapes.append(S("search-dome", "play", (606, GROUND - 74 - 22, 48, 26), "#3c4566", kind="ellipse", form={"kind": "round", "of": "dome"}, cast="none"))
shapes.append(S("search-slit", "play", (628, GROUND - 74 - 20, 4, 14), "#9fc2f6", role="light", emis=95))

# street lamps between the shops
LAMPS = [96, 330, 570]
lamps = []
for i, x in enumerate(LAMPS):
    shapes.append(S(f"lamp-post-{i}", "play", (x - 1, 108, 2, 52), "#22262f", form="flat", group="lamp-post", cast="none"))
    shapes.append(S(f"lamp-head-{i}", "play", (x - 3, 104, 6, 5), "#ffe0a0", role="light", emis=110, group="lamp-head"))
    lamps.append({"x": round(x / WW, 5), "y": round(107 / WH, 5), "radius": 0.24, "color": "#ffd08a", "plane": "play"})

regions.append({"name": "board", "box": box(36, 108, 48, 30), "shape": "board"})

brief = {
    "size": [320, 180], "scene": [WW / 320, 1], "start": [round(64 / WW, 4), 1],
    "planes": ["mid", "far"], "backdrop": True,
    "shapes": shapes,
    "light": {
        "key": {"azimuth": 120, "elevation": 45, "behind": False, "color": "#8fa4d8", "intensity": 0.55},
        "fill": {"near": 0.34, "far": 0.4},
        "haze": {"color": "#1c2238", "from": 0.2, "to": 0.6},
        "lamps": lamps, "mirrors": [],
    },
    "motion": [],
    "regions": regions,
}

with open("brief.json", "w", encoding="utf-8") as f:
    json.dump(brief, f, indent=1)
print(len(shapes), "shapes")
