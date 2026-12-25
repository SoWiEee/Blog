# Portfolio pictures, one set: matte paper-and-clay models under one soft light, on a transparent ground.
# blender -b -P scripts/portfolio-scenes.py -- <work id> <absolute out.png> [samples] [width]   (96 1280 for the site)
# Then drop alpha under 14 (the ground's faint veil), fade its outer 5.5% so no shadow ends on the frame, and save as src/assets/portfolio/<work id>.webp.
# The glyphs come from Windows fonts.
import bpy, bmesh, sys, math, random
import numpy as np
from mathutils import Vector, Matrix, Euler
name, out, *rest = sys.argv[sys.argv.index("--") + 1:]
samples = int(rest[0]) if rest else 160
width = int(rest[1]) if len(rest) > 1 else 1280
bpy.ops.wm.read_factory_settings(use_empty=True)
S = bpy.context.scene
FONTS = "C:/Windows/Fonts/"

def lin(h):
    c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return [x / 12.92 if x <= .04045 else ((x + .055) / 1.055) ** 2.4 for x in c] + [1]
PAPER, BLUE, SKY, ORANGE, SLATE, GOLD, SAND = "f1ede3", "2f6fb8", "a9c8ea", "ee7a3a", "56657c", "d9b25f", "d8d2c4"
_m = {}
def mat(h, rough=.55, metal=0, glass=False):
    k = (h, rough, metal, glass)
    if k in _m: return _m[k]
    m = bpy.data.materials.new(str(k)); m.use_nodes = True
    b = next(n for n in m.node_tree.nodes if n.type == "BSDF_PRINCIPLED")
    b.inputs["Base Color"].default_value = lin(h); b.inputs["Roughness"].default_value = rough; b.inputs["Metallic"].default_value = metal
    if glass: b.inputs["Transmission Weight"].default_value = 1; b.inputs["IOR"].default_value = 1.12
    _m[k] = m; return m
def add(o, m=None, bevel=0, seg=4):
    S.collection.objects.link(o)
    if m: o.data.materials.append(m)
    if bevel:
        b = o.modifiers.new("b", "BEVEL"); b.width = bevel; b.segments = seg; b.limit_method = "ANGLE"; b.harden_normals = True
        for p in o.data.polygons: p.use_smooth = True
    return o
def meshobj(bm):
    me = bpy.data.meshes.new("m"); bm.to_mesh(me); bm.free(); return bpy.data.objects.new("o", me)
def box(x, y, z, sx, sy, sz, c, bevel=.06, rot=None, **k):
    """Box standing on z, centred on x,y."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts)
    o = add(meshobj(bm), mat(c, **k), min(bevel, .45 * min(sx, sy, sz)))
    o.location = (x, y, z + sz / 2)
    if rot: o.rotation_euler = rot
    return o
def cyl(x, y, z, r, h, c, bevel=.03, r2=None, rot=None, n=72, **k):
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=n, radius1=r, radius2=r if r2 is None else r2, depth=h)
    o = add(meshobj(bm), mat(c, **k), bevel, 3); o.location = (x, y, z + h / 2)
    if rot: o.rotation_euler = rot
    return o
def ring(loc, R, r, c, rot=(0, 0, 0), sx=1, **k):
    bm = bmesh.new(); N, M = 72, 20
    vs = [[bm.verts.new(((R + r * math.cos(b)) * math.cos(a) + (sx - 1) * R * (1 if math.cos(a) > 0 else -1), (R + r * math.cos(b)) * math.sin(a), r * math.sin(b))) for b in (2 * math.pi * j / M for j in range(M))] for a in (2 * math.pi * (i + .5) / N for i in range(N))]
    for i in range(N):
        for j in range(M): bm.faces.new((vs[i][j], vs[(i + 1) % N][j], vs[(i + 1) % N][(j + 1) % M], vs[i][(j + 1) % M])).smooth = True
    o = add(meshobj(bm), mat(c, **k)); o.location = loc; o.rotation_euler = rot; return o
def text(s, loc, size, c, font="arialbd.ttf", rot=(0, 0, 0), depth=.03, **k):
    d = bpy.data.curves.new("t", "FONT"); d.body = s; d.size = size; d.font = bpy.data.fonts.load(FONTS + font, check_existing=True)
    d.align_x = "CENTER"; d.align_y = "CENTER"; d.extrude = depth; d.bevel_depth = .006
    o = add(bpy.data.objects.new("t", d), mat(c, **k)); o.location = loc; o.rotation_euler = rot
    # centre on the ink of the glyph, not its line box
    bpy.context.view_layer.update(); bb = [Vector(v) for v in o.bound_box]
    mid = sum(bb, Vector()) / 8; o.location = Vector(loc) - Euler(rot).to_matrix() @ Vector((mid.x, mid.y, 0)); return o
FRONT = (math.pi / 2, 0, 0)
view = Vector((.95, -1.35, 1.0))

def kelpflux():
    def gpu(y, blocks):
        box(0, y, 0, 6.6, 2.1, .34, SLATE, .12)
        box(-3.42, y, -.06, .12, 2.3, .95, SAND, .03, metal=.6, rough=.35)
        for i in range(11): box(-1.9 + i * .26, y - 1.12, .02, .17, .22, .1, GOLD, .02, metal=.8, rough=.3)
        cyl(-2.3, y, .34, .82, .14, "3e4a5d", .04); ring((-2.3, y, .5), .82, .07, PAPER)
        for i in range(9):
            a = 2 * math.pi * i / 9; box(-2.3 + .43 * math.cos(a), y + .43 * math.sin(a), .47, .56, .17, .04, SAND, .015, rot=(.35, 0, a))
        cyl(-2.3, y, .46, .2, .14, BLUE, .04)
        for i in range(4): box(-.72 + i * 1.12, y, .34, 1.02, 1.6, .05, "3e4a5d", .03)
        for i, n, c, up in blocks:
            box(-.72 + (i + (n - 1) / 2) * 1.12, y, .4 + up, 1.12 * n - .14, 1.44, .74, c, .1)
            for j in range(1, n): box(-.72 + (i + j - .5) * 1.12, y, 1.115 + up, .035, 1.2, .03, PAPER, .01)
    gpu(1.75, [(0, 4, ORANGE, 0)])
    gpu(-1.35, [(0, 3, BLUE, 0), (3, 1, SKY, 1.15)])
    x = -3.2
    for n, c in ((1, BLUE), (2, PAPER), (1, ORANGE), (3, SKY)):  # still waiting
        w = .62 * n; box(x + w / 2, -3.75, 0, w, .8, .5, c, .08)
        for j in range(1, n): box(x + .62 * j, -3.75, .485, .025, .64, .025, SLATE, .005)
        x += w + .34

def splat():
    N = 1536; L = 9.0; rng = np.random.default_rng(11)
    yy, xx = np.mgrid[0:N, 0:N] / N * L - L / 2
    ang_noise = lambda a, ph, amp: 1 + amp * (np.sin(5 * a + ph) * .5 + np.sin(9 * a + 2.3 * ph) * .35 + np.sin(17 * a + 4.1 * ph) * .22)
    team = np.zeros((N, N), int); h = np.zeros((N, N))
    def blob(x, y, r, t, amp=.22):
        d = np.hypot(xx - x, yy - y); a = np.arctan2(yy - y, xx - x); e = r * ang_noise(a, rng.uniform(0, 6), amp) - d
        m = e > 0; team[m] = t; h[m] = np.minimum(1, e[m] / .09)
    def splash(x, y, r, t):
        blob(x, y, r, t)
        for _ in range(int(9 + r * 9)):
            a = rng.uniform(0, 2 * math.pi); q = r * rng.uniform(1.02, 1.55); blob(x + q * math.cos(a), y + q * math.sin(a), rng.uniform(.03, .13) * (.6 + r / 2), t, .08)
    for x, y, r, t in ((-2.7, -2.4, 1.6, 1), (-3.3, .2, 1.1, 1), (-.9, -3.1, 1.2, 1), (2.8, 2.5, 1.6, 2), (3.4, -.1, 1.15, 2), (.8, 3.2, 1.2, 2), (-1.2, -.9, 1.15, 1), (1.7, .9, 1.2, 2), (1.4, -2.2, .95, 1), (-1.6, 1.9, 1.0, 2), (.35, -.7, .8, 1), (3.1, -2.7, .75, 2), (-3.4, 2.9, .5, 2)): splash(x, y, r, t)
    base = np.array(lin("e4dfd3")[:3]); cols = np.array([base, lin(ORANGE)[:3], lin(BLUE)[:3]])
    rgb = cols[team]; grid = ((xx % 1.0 < .025) | (yy % 1.0 < .025)) & (team == 0); rgb[grid] *= .8
    def img(n, a, cs):
        i = bpy.data.images.new(n, N, N, float_buffer=True); i.colorspace_settings.name = cs
        px = np.ones((N, N, 4), np.float32); px[..., :3] = a if a.ndim == 3 else a[..., None]; i.pixels.foreach_set(px.ravel()); i.pack(); return i
    m = bpy.data.materials.new("ink"); m.use_nodes = True; nt = m.node_tree; b = next(n for n in nt.nodes if n.type == "BSDF_PRINCIPLED")
    c = nt.nodes.new("ShaderNodeTexImage"); c.image = img("c", rgb, "Linear Rec.709"); hh = nt.nodes.new("ShaderNodeTexImage"); hh.image = img("h", h, "Non-Color")
    bump = nt.nodes.new("ShaderNodeBump"); bump.inputs["Distance"].default_value = .07; bump.inputs["Strength"].default_value = .9
    r = nt.nodes.new("ShaderNodeMapRange"); r.inputs["To Min"].default_value = .7; r.inputs["To Max"].default_value = .13
    nt.links.new(c.outputs[0], b.inputs["Base Color"]); nt.links.new(hh.outputs[0], bump.inputs["Height"]); nt.links.new(bump.outputs[0], b.inputs["Normal"]); nt.links.new(hh.outputs[0], r.inputs[0]); nt.links.new(r.outputs[0], b.inputs["Roughness"])
    def inked(x, y, z, sx, sy, sz):
        bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(sx, sy, sz), verts=bm.verts); bmesh.ops.translate(bm, vec=(x, y, z + sz / 2), verts=bm.verts)
        uv = bm.loops.layers.uv.new(); top = z + sz
        for f in bm.faces:
            nx, ny = f.normal.x, f.normal.y
            for l in f.loops:
                v = l.vert.co; dz = top - v.z; l[uv].uv = ((v.x + nx * dz) / L + .5, (v.y + ny * dz) / L + .5)
        return add(meshobj(bm), m, .05)
    inked(0, 0, -.4, 8, 8, .4)
    inked(.3, .3, 0, 2.6, 2.6, .8); inked(.3, .3, .8, 1.3, 1.3, .7); inked(-2.6, 2.4, 0, 1.2, 1.2, 1.2); inked(2.7, -2.3, 0, 1.2, 1.2, 1.2)
    box(0, 4.1, -.4, 8.4, .25, 1.5, SAND, .05); box(-4.1, 0, -.4, .25, 8.4, 1.5, SAND, .05)
    def kid(x, y, z, a, c):
        k = 1.45; R = Matrix.Rotation(a, 3, "Z")
        def p(dx, dy, dz, sx, sy, sz, col, b=.05):
            v = R @ Vector((dx, dy, 0)) * k; box(x + v.x, y + v.y, z + dz * k, sx * k, sy * k, sz * k, col, b, rot=(0, 0, a))
        for s in (-.13, .13): p(s, 0, 0, .2, .24, .42, SLATE)
        p(0, 0, .42, .52, .32, .5, "ffffff"); p(0, 0, .95, .5, .5, .46, "f0cfae", .08); p(0, -.02, 1.27, .56, .56, .2, c, .07)
        p(.36, .22, .62, .16, .62, .16, SLATE); p(-.34, .1, .55, .15, .3, .16, "ffffff"); p(.36, .5, .58, .26, .22, .26, c)
    kid(-2.0, -2.6, 0, -.55, ORANGE); kid(2.5, 1.9, 0, 2.6, BLUE)

def ids():
    n = 4; pts = [(-4.2 + i * 2.8, .5 * math.sin(i * 1.25)) for i in range(n)]
    for i, (x, y) in enumerate(pts):
        c = ORANGE if i == 2 else (BLUE if i % 2 == 0 else SKY)
        box(x, y, 0, 1.55, 1.55, 1.55, c, .14)
        for j, w in enumerate((.95, .65, .82, .45)):  # the event record on its face
            box(x - (.95 - w) / 2, y - .79, 1.12 - j * .24, w, .05, .1, PAPER, .02)
        box(x, y, 1.55, 1.1, 1.1, .05, PAPER, .02)
        if i == 2: box(x, y, 1.6, .16, .16, .1, ORANGE, .03); box(x, y + .0, 1.6, .16, .16, .1, ORANGE, .03)
        if i < n - 1:
            x2, y2 = pts[i + 1]; a = math.atan2(y2 - y, x2 - x)
            for k, tilt in ((-.42, 0), (.0, math.pi / 2), (.42, 0)):
                ring(((x + x2) / 2 + k * math.cos(a) * 1.05, (y + y2) / 2 + k * math.sin(a) * 1.05, .95), .2, .07, SLATE, rot=(tilt, 0, a), sx=1.35, metal=.3, rough=.35)
    # the next record on its way in
    sx, sy = -3.6, -2.7
    for k in range(3):
        box(sx + k * 1.75, sy - .1 * k, .02, 1.35, 1.0, .06, PAPER, .02, rot=(0, 0, .1 - .12 * k))
        for j, w in enumerate((.9, .6, .75)): box(sx + k * 1.75 - (.9 - w) / 2, sy - .1 * k + .26 - j * .24, .08, w, .09, .03, (ORANGE if k == 1 and j == 0 else SLATE), .01, rot=(0, 0, .1 - .12 * k))

def malware():
    rng = random.Random(4); bad = {(4, 2): 1.5}
    for i in range(9):
        for j in range(6):
            x, y = (i - 4) * .98, (j - 2.5) * .98
            if (i, j) in bad:
                box(x, y, 0, .86, .86, bad[i, j], ORANGE, .08); text("MZ", (x, y, bad[i, j]), .56, PAPER, "consolab.ttf"); continue
            h = rng.choice((.16, .16, .22, .3, .42)); box(x, y, 0, .86, .86, h, rng.choice((PAPER, PAPER, PAPER, SKY, SKY, BLUE)), .06)
    # the scanner's lens, held over the page it flagged
    c = Vector((.0, -.49, 1.5)) + view.normalized() * 1.9; q = (view.normalized()).to_track_quat("Z", "Y").to_euler()
    ring(c, 1.2, .13, SLATE, rot=q); g = cyl(0, 0, 0, 1.16, .05, "ffffff", .01, rough=0, glass=True); g.location = c; g.rotation_euler = q; g.visible_shadow = False
    d = q.to_matrix() @ Vector((.72, -.7, 0)).normalized(); hq = d.to_track_quat("Z", "Y").to_euler()
    h = cyl(0, 0, 0, .15, 1.7, BLUE, .06); h.location = c + d * 2.18; h.rotation_euler = hq

def languages():
    # height = refusal rate with no jailbreak, from the AIS3 2026 deck
    rows = (("A", 66.51, "arialbd.ttf"), ("中", 61.21, "msjhbd.ttc"), ("ꦗ", 40.65, "javatext.ttf"), ("မ", 16.40, "mmrtextb.ttf"), ("ก", 59.74, "LeelaUIb.ttf"), ("Ữ", 58.76, "arialbd.ttf"), ("Ng", 55.68, "arialbd.ttf"), ("Ĉ", 53.37, "arialbd.ttf"))
    for i, (g, v, f) in enumerate(rows):
        x = (i - 3.5) * 1.16; h = v / 66.51 * 3.6; low = g == "မ"
        box(x, 0, 0, 1.0, 1.0, h, ORANGE if low else (BLUE if i % 2 == 0 else SKY), .08)
        box(x, 0, h, .86, .86, .1, PAPER, .03)
        text(g, (x, -.5, max(h - .62, h / 2)), .95 if len(g) == 1 else .66, PAPER if low or i % 2 == 0 else SLATE, f, rot=FRONT, depth=.04)
    box(0, 0, -.16, 9.9, 1.7, .16, SAND, .05)

def apt():
    n = 15; P = []
    for i in range(n):
        t = i / (n - 1); P.append(Vector((-4.3 + 7.4 * t, 1.5 * math.sin(t * math.pi * 1.55 + .35) - .3, 0)))
    for i, p in enumerate(P):
        d = (P[min(i + 1, n - 1)] - P[max(i - 1, 0)]).normalized(); a = math.atan2(d.y, d.x)
        lean = 1.12 if i < 5 else {5: 1.0, 6: .74, 7: .44, 8: .17}.get(i, 0); H = 1.55
        o = box(0, 0, 0, .2, .92, H, ORANGE if i < 9 else PAPER, .05)
        for v in o.data.vertices: v.co.z += H / 2; v.co.x -= .1  # pivot on the leading foot
        o.rotation_euler = (0, lean, a); o.rotation_mode = "XYZ"
        o.matrix_world = Matrix.Translation(p + d * .1) @ Matrix.Rotation(a, 4, "Z") @ Matrix.Rotation(lean, 4, "Y")
    e = P[-1]; x, y = e.x + 1.7, e.y + .1  # the machine at the end of the chain
    box(x, y, 0, 1.25, 1.5, 2.3, BLUE, .1)
    for k in range(4): box(x, y - .76, .35 + k * .48, .95, .06, .3, SKY, .03); box(x + .33, y - .8, .45 + k * .48, .1, .04, .1, ORANGE if k == 9 else PAPER, .02)

def cve():
    box(0, .5, 0, 6.4, .32, 4.2, PAPER, .14); box(0, .33, 3.45, 6.4, .06, .75, BLUE, .02)
    for i, c in enumerate((ORANGE, GOLD, SKY)): cyl(-2.8 + i * .36, .29, 3.71, .12, .06, c, .02, rot=FRONT)
    box(.55, .28, 3.62, 4.6, .06, .42, PAPER, .02); text("?%ADs", (-.95, .24, 3.83), .3, SLATE, "consolab.ttf", rot=FRONT, depth=.01)
    for k, w in enumerate((2.2, 1.5, 1.9)): box(-2.75 + w / 2, .32, 2.75 - k * .42, w, .04, .16, SAND, .015)
    # the calculator both proofs of concept pop open
    G = bpy.data.objects.new("calc", None); S.collection.objects.link(G); before = set(S.objects)
    box(0, 0, 0, 2.5, .5, 3.5, SLATE, .14); box(0, -.26, 2.55, 2.1, .06, .66, SKY, .03); text("0", (.78, -.3, 2.88), .56, SLATE, "consolab.ttf", rot=FRONT, depth=.01)
    for r in range(4):
        for q in range(4): box(-.81 + q * .54, -.29, .22 + r * .56, .43, .14, .43, ORANGE if q == 3 and r == 0 else (BLUE if q == 3 else PAPER), .05)
    for o in set(S.objects) - before: o.parent = G
    G.location = (1.35, -1.15, .32); G.rotation_euler = (.1, -.13, -.2)

{"kelpflux": kelpflux, "tiny-splatoon": splat, "ids-web3": ids, "malware-detector": malware, "llm-languages": languages, "apt41": apt, "cve-report": cve}[name]()
if name in ("llm-languages", "cve-report"): view = Vector((.5, -1.5, .75))
if name == "apt41": view = Vector((.55, -1.4, 1.05))

bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get()
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("c")); S.collection.objects.link(cam); S.camera = cam; cam.data.type = "ORTHO"
q = view.normalized().to_track_quat("Z", "Y"); R = q.to_matrix(); pts = []
for o in S.objects:
    if o.type in ("MESH", "FONT"): pts += [R.transposed() @ (o.matrix_world @ Vector(v)) for v in o.evaluated_get(dg).bound_box]
lo = [min(p[i] for p in pts) for i in (0, 1)]; hi = [max(p[i] for p in pts) for i in (0, 1)]
cam.rotation_euler = q.to_euler(); cam.location = R @ Vector(((lo[0] + hi[0]) / 2, (lo[1] + hi[1]) / 2, 0)) + view.normalized() * 40
cam.data.ortho_scale = max(hi[0] - lo[0], (hi[1] - lo[1]) * 16 / 11) * 1.13; cam.data.clip_end = 200
bm = bmesh.new(); bmesh.ops.create_grid(bm, size=60, x_segments=1, y_segments=1); g = add(meshobj(bm), mat("ffffff"))
g.location.z = min((o.matrix_world @ Vector(v)).z for o in S.objects if o.type == "MESH" and o is not g for v in o.bound_box) - .002; g.is_shadow_catcher = True
def area(loc, size, e, c="ffffff"):
    l = bpy.data.lights.new("l", "AREA"); l.size = size; l.energy = e; l.color = lin(c)[:3]; o = bpy.data.objects.new("l", l); S.collection.objects.link(o); o.location = loc; o.rotation_euler = Vector(loc).to_track_quat("Z", "Y").to_euler()
area((-9, -5, 13), 5, 1900, "fff3e2"); area((11, -9, 7), 9, 620, "e2ecff")
w = bpy.data.worlds.new("w"); S.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == "BACKGROUND"); bg.inputs[0].default_value = lin("f4f3ef"); bg.inputs[1].default_value = .62
S.render.engine = "CYCLES"; S.cycles.samples = samples; S.cycles.use_denoising = True; S.render.film_transparent = True
P = bpy.context.preferences.addons["cycles"].preferences
for t in ("OPTIX", "CUDA"):
    try: P.compute_device_type = t; P.get_devices(); [setattr(d, "use", True) for d in P.devices]; S.cycles.device = "GPU"; break
    except TypeError: pass
S.render.resolution_x = width; S.render.resolution_y = round(width * 11 / 16); S.render.image_settings.file_format = "PNG"; S.render.image_settings.color_mode = "RGBA"
S.view_settings.view_transform = "Standard"; S.render.filepath = out; bpy.ops.render.render(write_still=True)
