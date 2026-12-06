"""Write briefs for the six remaining plates; they share one room, palette and key."""
import json

def S(id, plane, box, tone, **kw):
    d = {"id": id, "plane": plane, "box": box, "tone": tone, "role": kw.pop("role", "mass")}
    d.update(kw)
    return d

def O(id, plane, outline, tone, **kw):
    d = {"id": id, "plane": plane, "outline": outline, "tone": tone, "role": kw.pop("role", "mass")}
    d.update(kw)
    return d

def room(wall="#2b3047", floor="#3b4054"):
    return [
        S("wall", "far", [0, 0, 1, 0.74], wall, form="flat", pattern={"kind": "panels", "cell": 0.16}),
        S("floor", "play", [0, 0.72, 1, 0.28], floor, form={"kind": "plane", "pitch": 62, "horizon": 0.55},
          pattern={"kind": "tiles", "cell": 0.1}),
    ]

def desk(x=0.5, w=0.46, tone="#6e5c49"):
    return [
        S("desk", "play", [x, 0.58, w, 0.06], tone, form="flat", pattern={"kind": "boards", "cell": 0.04}),
        S("desk-leg-l", "play", [x + 0.02, 0.64, 0.035, 0.13], "#4f4236", form="flat"),
        S("desk-leg-r", "play", [x + w - 0.055, 0.64, 0.035, 0.13], "#4f4236", form="flat"),
    ]

def brief(shapes, lamps, regions, key=None):
    return {
        "size": [160, 110], "scene": [1, 1], "planes": ["mid", "far"], "backdrop": False,
        "shapes": shapes,
        "light": {
            "key": key or {"azimuth": 140, "elevation": 40, "behind": False, "color": "#a9bce6", "intensity": 0.95},
            "fill": {"near": 0.3, "far": 0.38},
            "haze": {"color": "#22273a", "from": 0.2, "to": 0.5},
            "lamps": lamps, "mirrors": [],
        },
        "motion": [], "regions": regions,
    }

B = {}

# Tiny Splatoon: a paint arena at dusk, two team colours on the floor.
B["tiny-splatoon"] = {
    **brief(
        [
            S("sky", "sky", [0, 0, 1, 0.6], "#3d4a78", form="flat"),
            O("city", "far", [[0, 0.62], [0, 0.36], [0.12, 0.36], [0.12, 0.26], [0.22, 0.26], [0.22, 0.4], [0.36, 0.4],
                              [0.36, 0.22], [0.46, 0.22], [0.46, 0.34], [0.62, 0.34], [0.62, 0.28], [0.76, 0.28],
                              [0.76, 0.38], [0.9, 0.38], [0.9, 0.3], [1, 0.3], [1, 0.62]], "#2a3152", form="flat",
              pattern={"kind": "panels", "cell": 0.06}),
            S("arena", "play", [0, 0.6, 1, 0.4], "#4a5066", form={"kind": "plane", "pitch": 65, "horizon": 0.5},
              pattern={"kind": "tiles", "cell": 0.12}),
            S("splat-pink", "play", [0.06, 0.7, 0.36, 0.16], "#e0607e", kind="ellipse", form="flat",
              edge={"kind": "scallop", "amp": 0.03, "cell": 0.05}, gloss=0.4),
            S("splat-teal", "play", [0.56, 0.76, 0.4, 0.18], "#43c2ae", kind="ellipse", form="flat",
              edge={"kind": "scallop", "amp": 0.03, "cell": 0.05}, gloss=0.4),
            S("tower", "play", [0.42, 0.3, 0.16, 0.42], "#6a7088", form="flat", pattern={"kind": "panels", "cell": 0.05}),
            S("tower-pink", "play", [0.42, 0.3, 0.08, 0.1], "#e0607e", form="flat"),
            S("tower-teal", "play", [0.5, 0.5, 0.08, 0.12], "#43c2ae", form="flat"),
            S("flag", "play", [0.49, 0.18, 0.08, 0.06], "#f3d36b", role="accent", form="flat"),
            S("pole", "play", [0.48, 0.18, 0.012, 0.13], "#d9dce6", form="flat"),
        ],
        [{"x": 0.5, "y": 0.2, "radius": 0.25, "color": "#f3d36b", "plane": "play"}],
        [{"name": "arena", "box": [0, 0.6, 1, 0.4], "shape": "arena"},
         {"name": "tower", "box": [0.42, 0.3, 0.16, 0.42], "shape": "tower"}],
        key={"azimuth": 30, "elevation": 35, "behind": False, "color": "#ffd8b0", "intensity": 1.1},
    ),
    "planes": ["far"], "backdrop": True,
}

# IDS Web3: an endpoint feeding a chain of ledger blocks on a shelf.
B["ids-web3"] = brief(
    room() + desk(0.04, 0.44) + [
        S("monitor", "play", [0.08, 0.34, 0.24, 0.22], "#262c40", form="flat"),
        S("screen", "play", [0.1, 0.37, 0.2, 0.16], "#7fa3e4", role="light", emis=80),
        S("shelf", "mid", [0.5, 0.44, 0.46, 0.04], "#5d4f42", form="flat", pattern={"kind": "boards", "cell": 0.04}),
        S("block-1", "mid", [0.52, 0.3, 0.1, 0.14], "#6d7fae", form="relief", group="block", gloss=0.3),
        S("block-2", "mid", [0.67, 0.3, 0.1, 0.14], "#7487b6", form="relief", group="block", gloss=0.3),
        S("block-3", "mid", [0.82, 0.3, 0.1, 0.14], "#6a7caa", form="relief", group="block", gloss=0.3),
        S("link-1", "mid", [0.62, 0.36, 0.05, 0.02], "#c8d2ec", form="flat", group="link"),
        S("link-2", "mid", [0.77, 0.36, 0.05, 0.02], "#c8d2ec", form="flat", group="link"),
        S("hash-1", "mid", [0.555, 0.34, 0.035, 0.025], "#8be08f", role="light", emis=100, group="hash"),
        S("hash-2", "mid", [0.705, 0.34, 0.035, 0.025], "#8be08f", role="light", emis=100, group="hash"),
        S("hash-3", "mid", [0.855, 0.34, 0.035, 0.025], "#8be08f", role="light", emis=100, group="hash"),
        S("cable", "play", [0.3, 0.52, 0.22, 0.015], "#3c4258", form="flat"),
    ],
    [{"x": 0.2, "y": 0.45, "radius": 0.4, "color": "#91b2f0", "plane": "play"},
     {"x": 0.72, "y": 0.34, "radius": 0.3, "color": "#8be08f", "plane": "mid"}],
    [{"name": "blocks", "box": [0.52, 0.3, 0.4, 0.14], "shape": "block-2"},
     {"name": "desk", "box": [0.04, 0.58, 0.44, 0.06], "shape": "desk"}],
)

# Malware Detector: a lens held over a terminal that shows one red finding.
B["malware-detector"] = brief(
    room() + desk(0.1, 0.8) + [
        S("monitor", "play", [0.2, 0.22, 0.46, 0.34], "#262c40", form="flat"),
        S("screen", "play", [0.23, 0.26, 0.4, 0.26], "#1e3a34", role="light", emis=60),
        S("line-1", "play", [0.26, 0.3, 0.22, 0.02], "#8be08f", role="light", emis=95, group="line"),
        S("line-2", "play", [0.26, 0.35, 0.3, 0.02], "#8be08f", role="light", emis=95, group="line"),
        S("finding", "play", [0.26, 0.4, 0.16, 0.025], "#ef6b6b", role="light", emis=110),
        S("line-3", "play", [0.26, 0.45, 0.26, 0.02], "#8be08f", role="light", emis=95, group="line"),
        S("lens-rim", "play", [0.5, 0.26, 0.3, 0.42], "#b9a37a", kind="ellipse", form={"kind": "round", "of": "sphere"}, gloss=0.6),
        S("lens", "play", [0.53, 0.3, 0.24, 0.34], "#a9c6e8", kind="ellipse", form={"kind": "round", "of": "dome"},
          transl=0.6, gloss=0.8, reflect=0.3),
        O("handle", "play", [[0.75, 0.33], [0.78, 0.36], [0.93, 0.16], [0.9, 0.13]], "#5a4636", form="relief"),
    ],
    [{"x": 0.43, "y": 0.39, "radius": 0.45, "color": "#8be08f", "plane": "play"},
     {"x": 0.34, "y": 0.41, "radius": 0.18, "color": "#ef6b6b", "plane": "play"}],
    [{"name": "lens", "box": [0.5, 0.26, 0.3, 0.42], "shape": "lens-rim"},
     {"name": "monitor", "box": [0.2, 0.22, 0.46, 0.34], "shape": "monitor"}],
)

# LLM languages: speech bubbles in several scripts float over a chat screen.
B["llm-languages"] = brief(
    room() + desk(0.06, 0.5) + [
        S("monitor", "play", [0.1, 0.3, 0.3, 0.26], "#262c40", form="flat"),
        S("screen", "play", [0.12, 0.33, 0.26, 0.2], "#7fa3e4", role="light", emis=75),
        S("bubble-a", "mid", [0.5, 0.12, 0.26, 0.16], "#d8d2c2", kind="ellipse", form={"kind": "round", "of": "dome"}),
        S("bubble-b", "mid", [0.66, 0.34, 0.28, 0.16], "#c9b4d8", kind="ellipse", form={"kind": "round", "of": "dome"}),
        S("bubble-c", "mid", [0.46, 0.52, 0.22, 0.14], "#b7d3c6", kind="ellipse", form={"kind": "round", "of": "dome"}),
        O("tail-a", "mid", [[0.54, 0.26], [0.5, 0.33], [0.6, 0.27]], "#d8d2c2", form="flat"),
        O("tail-b", "mid", [[0.72, 0.48], [0.66, 0.55], [0.78, 0.49]], "#c9b4d8", form="flat"),
        S("glyph-a", "mid", [0.56, 0.18, 0.12, 0.03], "#3b4054", form="flat", unlit=True, group="glyph"),
        S("glyph-b", "mid", [0.72, 0.4, 0.15, 0.03], "#3b4054", form="flat", unlit=True, group="glyph"),
        S("glyph-c", "mid", [0.51, 0.57, 0.12, 0.03], "#3b4054", form="flat", unlit=True, group="glyph"),
        S("warn", "mid", [0.88, 0.14, 0.05, 0.07], "#ef6b6b", role="light", emis=105),
    ],
    [{"x": 0.25, "y": 0.43, "radius": 0.4, "color": "#91b2f0", "plane": "play"},
     {"x": 0.9, "y": 0.18, "radius": 0.2, "color": "#ef6b6b", "plane": "mid"}],
    [{"name": "bubbles", "box": [0.46, 0.12, 0.48, 0.54], "shape": "bubble-b"},
     {"name": "monitor", "box": [0.1, 0.3, 0.3, 0.26], "shape": "monitor"}],
)

# APT41: an evidence board, pinned notes joined by red string, under a desk lamp.
B["apt41"] = brief(
    room() + desk(0.52, 0.44) + [
        S("board", "mid", [0.08, 0.1, 0.56, 0.48], "#9a7a55", form="flat", pattern={"kind": "clumps", "cell": 0.03}),
        S("frame", "mid", [0.06, 0.08, 0.6, 0.02], "#5a4636", form="flat"),
        S("note-1", "mid", [0.12, 0.16, 0.12, 0.12], "#e8e0cc", form="flat", group="note"),
        S("note-2", "mid", [0.32, 0.14, 0.12, 0.14], "#e3dac4", form="flat", group="note"),
        S("note-3", "mid", [0.48, 0.3, 0.12, 0.12], "#e8e0cc", form="flat", group="note"),
        S("note-4", "mid", [0.16, 0.38, 0.14, 0.12], "#ddd3bc", form="flat", group="note"),
        S("photo", "mid", [0.34, 0.36, 0.1, 0.14], "#4b5470", form="flat"),
        O("string-1", "mid", [[0.18, 0.18], [0.38, 0.16], [0.38, 0.175], [0.18, 0.195]], "#d8403f", form="flat", unlit=True),
        O("string-2", "mid", [[0.38, 0.16], [0.54, 0.32], [0.53, 0.33], [0.37, 0.175]], "#d8403f", form="flat", unlit=True),
        O("string-3", "mid", [[0.54, 0.32], [0.23, 0.4], [0.23, 0.415], [0.54, 0.335]], "#d8403f", form="flat", unlit=True),
        S("lamp-arm", "play", [0.86, 0.34, 0.02, 0.24], "#3c4258", form="flat"),
        O("lamp-head", "play", [[0.76, 0.3], [0.9, 0.3], [0.86, 0.38], [0.8, 0.38]], "#3c4258", form="relief"),
        S("bulb", "play", [0.8, 0.37, 0.06, 0.025], "#ffd9a0", role="light", emis=110),
    ],
    [{"x": 0.83, "y": 0.42, "radius": 0.55, "color": "#ffcf8a", "plane": "play"}],
    [{"name": "board", "box": [0.08, 0.1, 0.56, 0.48], "shape": "board"},
     {"name": "desk", "box": [0.52, 0.58, 0.44, 0.06], "shape": "desk"}],
)

# CVE report: an open laptop beside a stack of report pages under a warm lamp.
B["cve-report"] = brief(
    room() + desk(0.04, 0.92) + [
        S("laptop-lid", "play", [0.14, 0.3, 0.32, 0.24], "#3a4058", form="flat"),
        S("laptop-screen", "play", [0.16, 0.33, 0.28, 0.18], "#7fa3e4", role="light", emis=75),
        O("laptop-base", "play", [[0.1, 0.58], [0.5, 0.58], [0.46, 0.54], [0.14, 0.54]], "#4a5068", form="flat"),
        S("page-1", "play", [0.56, 0.5, 0.24, 0.025], "#e8e0cc", form="flat", group="page"),
        S("page-2", "play", [0.55, 0.475, 0.25, 0.025], "#ddd3bc", form="flat", group="page"),
        S("page-3", "play", [0.57, 0.45, 0.23, 0.025], "#e8e0cc", form="flat", group="page"),
        S("page-4", "play", [0.56, 0.425, 0.24, 0.025], "#e3dac4", form="flat", group="page"),
        S("cover", "play", [0.56, 0.4, 0.24, 0.025], "#c9605a", form="flat"),
        S("stamp", "play", [0.62, 0.52, 0.08, 0.04], "#c9605a", form="flat", unlit=True),
        S("lamp-arm", "play", [0.88, 0.3, 0.02, 0.28], "#3c4258", form="flat"),
        O("lamp-head", "play", [[0.78, 0.26], [0.92, 0.26], [0.88, 0.34], [0.82, 0.34]], "#3c4258", form="relief"),
        S("bulb", "play", [0.82, 0.33, 0.06, 0.025], "#ffd9a0", role="light", emis=110),
        S("mug", "play", [0.06, 0.5, 0.05, 0.08], "#c8d2ec", form={"kind": "round", "of": "cylinder"}),
    ],
    [{"x": 0.85, "y": 0.38, "radius": 0.5, "color": "#ffcf8a", "plane": "play"},
     {"x": 0.3, "y": 0.42, "radius": 0.3, "color": "#91b2f0", "plane": "play"}],
    [{"name": "laptop", "box": [0.14, 0.3, 0.32, 0.24], "shape": "laptop-lid"},
     {"name": "pages", "box": [0.55, 0.4, 0.25, 0.125], "shape": "page-2"}],
)

for name, b in B.items():
    with open(f"briefs/{name}.json", "w", encoding="utf-8") as f:
        json.dump(b, f, indent=2)
print("wrote", ", ".join(B))
