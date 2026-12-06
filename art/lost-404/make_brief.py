"""404: a small robot stares at a TV that lost its signal; a floor fan turns and the plant beside it sways."""
import json

def S(id, plane, box, tone, **kw):
    return {"id": id, "plane": plane, "box": box, "tone": tone, "role": kw.pop("role", "mass"), **kw}

def O(id, plane, outline, tone, **kw):
    return {"id": id, "plane": plane, "outline": outline, "tone": tone, "role": kw.pop("role", "mass"), **kw}

GLYPHS = {"4": ["1.1", "1.1", "111", "..1", "..1"], "0": ["111", "1.1", "1.1", "1.1", "111"]}
def digits(text, x0, y0, px=2, W=160, H=110):
    boxes = []
    for k, ch in enumerate(text):
        for r, row in enumerate(GLYPHS[ch]):
            c = 0
            while c < 3:
                if row[c] == "1":
                    e = c
                    while e < 3 and row[e] == "1":
                        e += 1
                    x = x0 + (k * 4 + c) * px
                    boxes.append([x / W, (y0 + r * px) / H, (e - c) * px / W, px / H])
                    c = e
                else:
                    c += 1
    return boxes
DIGITS = digits("404", 34, 51)

brief = {
    "size": [160, 110], "scene": [1, 1], "planes": ["mid", "far"], "backdrop": False,
    "shapes": [
        S("wall", "far", [0, 0, 1, 0.74], "#2b3047", form="flat", pattern={"kind": "panels", "cell": 0.16}),
        S("floor", "play", [0, 0.72, 1, 0.28], "#3b4054", form={"kind": "plane", "pitch": 62, "horizon": 0.55},
          pattern={"kind": "tiles", "cell": 0.1}),
        # The TV, its screen of static (the flickering light of the frame).
        S("tv", "play", [0.12, 0.38, 0.34, 0.36], "#4a4058", form="flat", pattern={"kind": "panels", "cell": 0.08}),
        S("tv-screen", "play", [0.15, 0.42, 0.24, 0.26], "#7f93bd", role="light", emis=70,
          pattern={"kind": "marks", "cell": 0.02}),
        *[S(f"digit-{i}", "play", box, "#1d2233", form="flat", unlit=True, group="digit") for i, box in enumerate(DIGITS)],
        S("tv-knob", "play", [0.41, 0.46, 0.03, 0.04], "#c8b27a", form="flat"),
        S("tv-leg", "play", [0.16, 0.74, 0.03, 0.05], "#2c2836", form="flat"),
        S("tv-leg-2", "play", [0.39, 0.74, 0.03, 0.05], "#2c2836", form="flat"),
        # The robot, a little left of centre-right, facing the TV.
        S("robot-body", "play", [0.57, 0.52, 0.08, 0.2], "#7c86a2", form={"kind": "round", "of": "cylinder"}, gloss=0.4),
        S("robot-head", "play", [0.53, 0.37, 0.16, 0.14], "#b4bcd2", form={"kind": "round", "of": "sphere"}, gloss=0.5),
        S("robot-eye", "play", [0.55, 0.42, 0.03, 0.035], "#91b2f0", role="light", emis=110),
        S("robot-eye-2", "play", [0.6, 0.42, 0.03, 0.035], "#91b2f0", role="light", emis=110),
        S("robot-arm", "play", [0.48, 0.56, 0.09, 0.025], "#7c86a2", form="flat"),
        S("antenna", "play", [0.605, 0.3, 0.012, 0.08], "#6b7290", form="flat"),
        S("antenna-bulb", "play", [0.595, 0.27, 0.032, 0.035], "#ef6b6b", role="light", emis=105),
        S("robot-foot-l", "play", [0.555, 0.72, 0.04, 0.03], "#5c637c", form="flat"),
        S("robot-foot-r", "play", [0.625, 0.72, 0.04, 0.03], "#5c637c", form="flat"),
        # The fan: a stand and a blade that turns.
        S("fan-pole", "play", [0.84, 0.4, 0.018, 0.34], "#4c536c", form="flat"),
        S("fan-base", "play", [0.8, 0.72, 0.1, 0.03], "#4c536c", form="flat"),
        S("fan-cage", "play", [0.76, 0.24, 0.18, 0.24], "#5d6680", kind="ellipse", form={"kind": "round", "of": "sphere"}),
        S("fan-blade", "play", [0.78, 0.335, 0.14, 0.05], "#c8d2ec", form="flat", moves="turn"),
        # A plant in the fan's air.
        O("plant", "mid", [[0.94, 0.74], [0.9, 0.5], [0.93, 0.38], [0.97, 0.46], [1, 0.36], [1, 0.74]], "#2f6a5a",
          form="relief", edge={"kind": "scallop", "amp": 0.02, "cell": 0.05}, moves="warp"),
    ],
    "light": {
        "key": {"azimuth": 140, "elevation": 40, "behind": False, "color": "#a9bce6", "intensity": 0.8},
        "fill": {"near": 0.3, "far": 0.38},
        "haze": {"color": "#22273a", "from": 0.2, "to": 0.5},
        "lamps": [
            {"x": 0.27, "y": 0.55, "radius": 0.6, "color": "#9fb3d9", "plane": "play"},
            {"x": 0.61, "y": 0.29, "radius": 0.18, "color": "#ef6b6b", "plane": "play"},
        ],
        "mirrors": [],
    },
    "motion": [{"shape": "fan-blade", "op": "turn", "period": 1}],
    "regions": [
        {"name": "tv", "box": [0.12, 0.38, 0.34, 0.36], "shape": "tv"},
        {"name": "robot", "box": [0.54, 0.38, 0.14, 0.34], "shape": "robot-body"},
    ],
}
with open("brief.json", "w", encoding="utf-8") as f:
    json.dump(brief, f, indent=2)
