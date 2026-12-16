"""3D "What was inside the Ark of the Covenant?" Short renderer (Blender Eevee, headless, $0), for
episodes/pillars/p006_covenant_ark. Built on tools/pillars/og.py (materials, Hermite camera shots, anchors.json for the
2D labels drawn later by tools/pillars/long_finish.py). No volumetrics, so it renders fast enough for a ~2 min Short.

At true size (1 Blender unit = 1 m):
  the ark            2.5 x 1.5 x 1.5 cubits (Exodus 25:10) at data.json "cubit_in" (18 in) = 1.143 x 0.686 x 0.686 m
  standing figure    6 ft (1.829 m), a faceless mannequin, for scale
The ark's look (gold molding, feet and rings, poles, mercy seat, the two cherubim's form) follows Exodus 25:10-22 in
outline; the details (cherubim's bodies, wing shape, the jar, the rod, the tablets' size and the rooms) are illustration.

usage: blender -b -P tools/pillars/covenant.py -- DATA.json OUTDIR [--from F] [--to F] [--step N] [--frames 1,90]
       [--scale 0.5] [--samples 8]
Frames: OUTDIR/f_0001.jpg ... (JPEG q92); OUTDIR/anchors.json (screen positions of label points, every frame).
"""
import bpy, bmesh, json, math, os, sys, time
from mathutils import Vector, noise
from bpy_extras.object_utils import world_to_camera_view

argv = sys.argv[sys.argv.index("--") + 1:]
DATA, OUT = argv[0], argv[1]
opt = {"--frames": None, "--from": None, "--to": None, "--step": "1", "--scale": "1", "--samples": "8"}
for i, a in enumerate(argv):
    if a in opt: opt[a] = argv[i + 1]
D = json.load(open(DATA))
W, H, FPS, DUR = D.get("w", 1080), D.get("h", 1920), D.get("fps", 30), D["duration"]
NF = int(round(DUR * FPS))
FT, IN = 0.3048, 0.0254
CUB = D.get("cubit_in", 18) * IN
AL, AW, AH = 2.5 * CUB, 1.5 * CUB, 1.5 * CUB        # 1.143 x 0.686 x 0.686 m
EV = D["events"]


def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


def smooth(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a))); return t * t * (3 - 2 * t)


def lerp(a, b, k): return a + (b - a) * k


# ---- render settings --------------------------------------------------------------------------------------------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.resolution_percentage = int(float(opt["--scale"]) * 100)
sc.render.fps = FPS
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 92
ee = sc.eevee
ee.taa_render_samples = int(opt["--samples"])
ee.use_gtao, ee.gtao_distance, ee.gtao_factor = True, 0.6, 1.0
ee.use_bloom, ee.bloom_threshold, ee.bloom_intensity, ee.bloom_radius = True, 0.95, 0.05, 5.0
ee.use_ssr = True; ee.use_ssr_refraction = False; ee.use_soft_shadows = True
ee.shadow_cube_size = "1024"; ee.shadow_cascade_size = "1024"
ee.use_motion_blur = False
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"
sc.view_settings.exposure = D.get("exposure", 0.4)


# ---- materials ----------------------------------------------------------------------------------------------------
def principled(name, color, rough=0.5, metal=0.0, emit=None, estr=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = color; b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = emit; b.inputs["Emission Strength"].default_value = estr
    return m


def noisy(name, c0, c1, rough=0.6, metal=0.0, nscale=4.0, bump=0.2, stretch=(1, 1, 1), rough_var=0.0):
    m = principled(name, c0, rough, metal); nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = stretch
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = nscale; nz.inputs["Detail"].default_value = 8
    nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], nz.inputs["Vector"])
    rp = nt.nodes.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].color = c0; rp.color_ramp.elements[1].color = c1
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = 0.35, 0.68
    nt.links.new(nz.outputs["Fac"], rp.inputs["Fac"]); nt.links.new(rp.outputs["Color"], b.inputs["Base Color"])
    if rough_var:
        mr = nt.nodes.new("ShaderNodeMapRange"); mr.inputs["To Min"].default_value = rough - rough_var
        mr.inputs["To Max"].default_value = rough + rough_var
        nt.links.new(nz.outputs["Fac"], mr.inputs["Value"]); nt.links.new(mr.outputs["Result"], b.inputs["Roughness"])
    if bump:
        bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = 0.004
        nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m


def fade_mat(m):
    """An animatable opacity (returns the Value node: 1 = solid, 0 = gone)."""
    nt = m.node_tree; out = nt.nodes["Material Output"]; src = out.inputs["Surface"].links[0].from_socket
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader")
    v = nt.nodes.new("ShaderNodeValue"); v.outputs[0].default_value = 1.0
    nt.links.new(v.outputs[0], mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(src, mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])
    m.blend_method = "BLEND"; m.shadow_method = "HASHED"; m.show_transparent_back = False
    return v


def gold(name):
    return noisy(name, srgb("#e2ad48"), srgb("#f6d47a"), 0.2, 1.0, nscale=14, bump=0.03, rough_var=0.06)


M_GOLD = gold("gold")
M_GOLD_IN = gold("gold_in"); M_GOLD_IN.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.5
for _n in M_GOLD_IN.node_tree.nodes:
    if _n.type == "MAP_RANGE": _n.inputs["To Min"].default_value, _n.inputs["To Max"].default_value = 0.42, 0.55
M_POT = gold("pot"); M_POT.node_tree.nodes["Principled BSDF"].inputs["Roughness"].default_value = 0.18
M_STONE = noisy("stone", srgb("#8d8575"), srgb("#b2aa98"), 0.85, 0.0, nscale=9, bump=0.5)
M_ROD = noisy("rod", srgb("#4a2f1a"), srgb("#6e4a2b"), 0.75, 0.0, nscale=6, bump=0.3, stretch=(1, 1, 10))
M_LEAF = principled("leaf", srgb("#5f8a3a"), 0.55)
M_BLOSSOM = principled("blossom", srgb("#f6e6ea"), 0.5, 0.0, emit=srgb("#fff1f4"), estr=0.15)
M_ALMOND = noisy("almond", srgb("#8b7a4a"), srgb("#a79560"), 0.7, 0.0, nscale=30, bump=0.3)
M_FLOOR = noisy("floor", srgb("#3c2c1e"), srgb("#57412c"), 0.9, 0.0, nscale=1.5, bump=0.3)
M_VEIL = noisy("veil", srgb("#1b2150"), srgb("#3a1f55"), 0.85, 0.0, nscale=2.5, bump=0.1, stretch=(1, 1, 0.3))
M_RED = principled("scarlet", srgb("#6b1418"), 0.85)
M_CEDAR = noisy("cedar", srgb("#7a5230"), srgb("#a87a48"), 0.55, 0.3, nscale=2, bump=0.2, stretch=(1, 1, 8))
M_PANEL = gold("panel")
M_FIG = principled("fig", srgb("#a9bad3"), 0.55, 0.0)
M_GOLDLINE = principled("goldline", srgb("#f6cf6a"), 0.3, 0.0, emit=srgb("#ffd36b"), estr=6.0)
M_GLOW = principled("glow", srgb("#fff2d0"), 0.5, 0.0, emit=srgb("#fff0c8"), estr=6.0)
# carvings on the tablets: faint rows of grooves (a wave texture), no legible letters (the text is not shown)
_nt = M_STONE.node_tree; _b = _nt.nodes["Principled BSDF"]
_tc = _nt.nodes.new("ShaderNodeTexCoord"); _wv = _nt.nodes.new("ShaderNodeTexWave"); _wv.wave_type = "BANDS"; _wv.bands_direction = "Y"
_wv.inputs["Scale"].default_value = 18.0; _wv.inputs["Distortion"].default_value = 6.0; _wv.inputs["Detail"].default_value = 4
_nt.links.new(_tc.outputs["Object"], _wv.inputs["Vector"])
_bp = _nt.nodes.new("ShaderNodeBump"); _bp.inputs["Strength"].default_value = 0.35; _bp.inputs["Distance"].default_value = 0.003
_nt.links.new(_wv.outputs["Fac"], _bp.inputs["Height"]); _nt.links.new(_bp.outputs["Normal"], _b.inputs["Normal"])

FADES = [fade_mat(m) for m in (M_POT, M_ROD, M_LEAF, M_BLOSSOM, M_ALMOND)]

# ---- world: dark to the camera, warm light for reflections (og.py's camera-ray switch); "heaven" brightens it -----
world = bpy.data.worlds.new("w"); sc.world = world; world.use_nodes = True
wn = world.node_tree.nodes; wl = world.node_tree.links; bg = wn["Background"]
tc = wn.new("ShaderNodeTexCoord"); sep = wn.new("ShaderNodeSeparateXYZ"); wl.new(tc.outputs["Generated"], sep.inputs[0])
ramp = wn.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
cr.elements[0].position, cr.elements[0].color = 0.0, srgb("#3a2a1c")
cr.elements[1].position, cr.elements[1].color = 0.6, srgb("#1a1a2a")
e = cr.elements.new(0.12); e.color = srgb("#e0b070")
wl.new(sep.outputs["Z"], ramp.inputs["Fac"])
cam_col = wn.new("ShaderNodeValToRGB"); cc = cam_col.color_ramp
cc.elements[0].position, cc.elements[0].color = 0.0, srgb("#07060a")
cc.elements[1].position, cc.elements[1].color = 1.0, srgb("#0c0d18")
wl.new(sep.outputs["Z"], cam_col.inputs["Fac"])
heav = wn.new("ShaderNodeValToRGB"); hc = heav.color_ramp      # the heaven sky (bright gold-white, brighter above)
hc.elements[0].position, hc.elements[0].color = 0.0, srgb("#c98d3e")
hc.elements[1].position, hc.elements[1].color = 0.85, srgb("#fff6e2")
wl.new(sep.outputs["Z"], heav.inputs["Fac"])
hmix = wn.new("ShaderNodeMix"); hmix.data_type = "RGBA"; hmix.name = "hmix"; hmix.inputs["Factor"].default_value = 0.0
wl.new(cam_col.outputs["Color"], hmix.inputs[6]); wl.new(heav.outputs["Color"], hmix.inputs[7])
lp = wn.new("ShaderNodeLightPath"); wsw = wn.new("ShaderNodeMix"); wsw.data_type = "RGBA"
wl.new(lp.outputs["Is Camera Ray"], wsw.inputs["Factor"]); wl.new(ramp.outputs["Color"], wsw.inputs[6]); wl.new(hmix.outputs[2], wsw.inputs[7])
wl.new(wsw.outputs[2], bg.inputs["Color"]); bg.inputs["Strength"].default_value = 1.0
HMIX = hmix


def look_rot(direction): return direction.to_track_quat("-Z", "Y").to_euler()


def light(name, kind, energy, color, loc=None, aim=None, size=0.5, spot=None):
    lt = bpy.data.objects.new(name, bpy.data.lights.new(name, kind)); sc.collection.objects.link(lt)
    lt.data.energy, lt.data.color = energy, color
    if kind == "AREA": lt.data.size = size
    if kind in ("POINT", "SPOT"): lt.data.shadow_soft_size = size
    if spot: lt.data.spot_size = math.radians(spot); lt.data.spot_blend = 0.6
    if loc: lt.location = loc
    if aim: lt.rotation_euler = look_rot(Vector(aim) - Vector(loc))
    return lt


KEY = light("key", "AREA", D.get("key", 260), (1.0, 0.82, 0.6), (-1.6, -2.2, 2.6), (0, 0, 0.5), size=1.2)
RIM = light("rim", "SPOT", D.get("rim", 220), (0.75, 0.82, 1.0), (1.4, 2.2, 2.2), (0, 0, 0.6), size=0.3, spot=50)
FILL = light("fill", "AREA", D.get("fill", 60), (0.9, 0.75, 0.55), (2.4, -1.6, 1.2), (0, 0, 0.5), size=2.0)
TOP = light("top", "AREA", 0.0, (1.0, 0.93, 0.8), (0, -0.25, 1.7), (0, 0, 0.0), size=0.7)   # into the open ark
LIGHTS0 = {o: o.data.energy for o in (KEY, RIM, FILL)}


# ---- helpers ------------------------------------------------------------------------------------------------------
def add(obj, m=None):
    sc.collection.objects.link(obj)
    if m: obj.data.materials.append(m)
    return obj


def box(name, sx, sy, sz, loc, m, bevel=0.0, segs=2, rot=(0, 0, 0)):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * sx, v.co.y * sy, v.co.z * sz))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = add(bpy.data.objects.new(name, me), m); o.location = loc; o.rotation_euler = rot
    if bevel:
        bv = o.modifiers.new("bevel", "BEVEL"); bv.width = bevel; bv.segments = segs; bv.limit_method = "ANGLE"
    return o


def prim(op, name, m, loc, scale=(1, 1, 1), rot=(0, 0, 0), **kw):
    op(location=loc, rotation=rot, **kw); o = bpy.context.active_object; o.name = name
    o.scale = scale; o.data.materials.append(m)
    if hasattr(o.data, "polygons"):
        for p in o.data.polygons: p.use_smooth = True
    return o


def sph(name, m, loc, s, rot=(0, 0, 0), seg=24):
    return prim(bpy.ops.mesh.primitive_uv_sphere_add, name, m, loc, s, rot, segments=seg, ring_count=seg // 2)


def cyl(name, m, a, b, r, verts=20):
    a, b = Vector(a), Vector(b); d = b - a
    o = prim(bpy.ops.mesh.primitive_cylinder_add, name, m, (a + b) / 2, (r, r, d.length / 2), vertices=verts)
    o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); return o


def group(name, before, parent=None):
    g = bpy.data.objects.new(name, None); sc.collection.objects.link(g)
    for o in set(bpy.data.objects) - before:
        if o is not g and o.parent is None: o.parent = g
    if parent: g.parent = parent
    return g


def kids(g):
    out = []
    for c in g.children: out.append(c); out += kids(c)
    return out


def show(g, vis):
    for c in kids(g): c.hide_render = not vis


# ---- floor, the veil behind (blue, purple, scarlet: Exodus 26:31) and the temple walls (gold-covered cedar) --------
FLOOR = box("floor", 40, 40, 0.2, (0, 0, -0.1), M_FLOOR)
_b = set(bpy.data.objects)
bm = bmesh.new(); nx, nz = 120, 2; VW, VH = 9.0, 4.5
vs = [[bm.verts.new((-VW / 2 + VW * i / nx, 2.4 + 0.12 * math.sin(i * 0.9) + 0.05 * math.sin(i * 0.37), VH * j / nz)) for j in range(nz + 1)] for i in range(nx + 1)]
for i in range(nx):
    for j in range(nz): bm.faces.new((vs[i][j], vs[i + 1][j], vs[i + 1][j + 1], vs[i][j + 1]))
me = bpy.data.meshes.new("veil"); bm.to_mesh(me); bm.free(); vo = add(bpy.data.objects.new("veil", me), M_VEIL)
for p in vo.data.polygons: p.use_smooth = True
for k in range(-4, 5):
    box("stripe", 0.08, 0.02, VH, (k * 1.0 + 0.2, 2.3, VH / 2), M_RED)
VEIL = group("VEIL", _b)
_b = set(bpy.data.objects)
box("twall", 10, 0.3, 6, (0, 2.6, 3), M_CEDAR)
for i in range(-4, 5):
    for j in range(3):
        box("tpanel", 0.85, 0.06, 1.5, (i * 1.0, 2.42, 0.95 + j * 1.75), M_PANEL, bevel=0.02)
box("twall_l", 0.3, 8, 6, (-3.4, -1.4, 3), M_CEDAR)
for j in range(3):
    for i in range(-3, 3):
        box("tpanel", 0.06, 0.85, 1.5, (-3.22, i * 1.0, 0.95 + j * 1.75), M_PANEL, bevel=0.02)
TEMPLE = group("TEMPLE", _b)
# heaven: soft glowing cloud banks below and around (shown only at the end)
_b = set(bpy.data.objects)
M_CLOUD = noisy("cloud", srgb("#f6e3c2"), srgb("#fffaf0"), 0.9, 0.0, nscale=1.2, bump=0.0)
_cb = M_CLOUD.node_tree.nodes["Principled BSDF"]; _cb.inputs["Emission Color"].default_value = srgb("#fff1d6"); _cb.inputs["Emission Strength"].default_value = 1.6
import random
rnd = random.Random(3)
for k in range(46):
    a = rnd.uniform(0, 2 * math.pi); r = rnd.uniform(1.6, 6.0)
    s = rnd.uniform(0.6, 1.5)
    sph("cloud", M_CLOUD, (r * math.cos(a), r * math.sin(a) + 1.0, rnd.uniform(-1.3, -0.7)), (s * 1.4, s * 1.4, s * 0.5), seg=16)
HEAVEN = group("HEAVEN", _b)

# ---- the ark: a hollow box (acacia overlaid with gold inside and out), molding, feet + rings, poles ----------------
_b = set(bpy.data.objects)
T_ = 0.022; Z0 = 0.05                       # wall thickness; bottom of the box (on small feet)
ZT = Z0 + AH                                # top of the box
box("bottom", AL, AW, T_, (0, 0, Z0 + T_ / 2), M_GOLD_IN)
for s in (-1, 1):
    box("side", AL, T_, AH, (0, s * (AW / 2 - T_ / 2), Z0 + AH / 2), M_GOLD, bevel=0.004)
    box("end", T_, AW - 2 * T_, AH, (s * (AL / 2 - T_ / 2), 0, Z0 + AH / 2), M_GOLD, bevel=0.004)
for s in (-1, 1):                           # inner faces in a slightly darker gold
    box("iside", AL - 2 * T_, 0.002, AH - T_, (0, s * (AW / 2 - T_ - 0.001), Z0 + T_ + (AH - T_) / 2), M_GOLD_IN)
# molding ("a gold molding around it", Exodus 25:11) near the top, and a base band
for (z, hgt) in ((ZT - 0.03, 0.045), (Z0 + 0.03, 0.035)):
    for s in (-1, 1):
        box("mold", AL + 0.03, 0.025, hgt, (0, s * (AW / 2 + 0.0125), z), M_GOLD, bevel=0.008, segs=3)
        box("mold", 0.025, AW + 0.055, hgt, (s * (AL / 2 + 0.0125), 0, z), M_GOLD, bevel=0.008, segs=3)
# four feet with rings (Exodus 25:12), poles through the rings (25:13-14)
RINGS = []
for sx in (-1, 1):
    for sy in (-1, 1):
        box("foot", 0.07, 0.07, Z0, (sx * (AL / 2 - 0.06), sy * (AW / 2 - 0.06), Z0 / 2), M_GOLD, bevel=0.01)
        r = prim(bpy.ops.mesh.primitive_torus_add, "ring", M_GOLD, (sx * (AL / 2 - 0.16), sy * (AW / 2 + 0.04), Z0 + 0.14), (1, 1, 1),
                 (0, math.radians(90), 0), major_radius=0.04, minor_radius=0.009, major_segments=24, minor_segments=8)
PL = D.get("pole_len", 2.6)
for sy in (-1, 1):
    cyl("pole", M_GOLD, (-PL / 2, sy * (AW / 2 + 0.04), Z0 + 0.14), (PL / 2, sy * (AW / 2 + 0.04), Z0 + 0.14), 0.022)
ARK = group("ARK", _b)

# ---- the mercy seat (lid) with two cherubim of hammered gold (Exodus 25:17-20) -------------------------------------
_b = set(bpy.data.objects)
LT = 0.045
box("mercy", AL - 0.01, AW - 0.01, LT, (0, 0, LT / 2), M_GOLD, bevel=0.01, segs=3)


def feather(base, d, length, width, m):
    d = Vector(d).normalized(); c = Vector(base) + d * length / 2
    o = sph("feather", m, c, (length / 2, width, 0.012), seg=16)
    o.rotation_euler = d.to_track_quat("X", "Z").to_euler(); return o


def plate(base, d, length, width, m, thick=0.011):
    """A wing plate: a flat ellipsoid from base along d, its broad face upright (seen broadside from the front)."""
    d = Vector(d).normalized(); c = Vector(base) + d * length / 2
    o = sph("wing", m, c, (length / 2, thick, width), seg=20)
    o.rotation_euler = d.to_track_quat("X", "Z").to_euler(); return o


def cherub(x, face):
    """A kneeling winged figure at x on the lid, facing `face` (+1 = toward +x), its two wings raised up and forward
    over the lid (Exodus 25:20: wings spread upward, faces toward one another). Form is illustration."""
    f = face
    sph("knees", M_GOLD, (x + f * 0.04, 0, LT + 0.05), (0.1, 0.11, 0.05))
    sph("hips", M_GOLD, (x - f * 0.03, 0, LT + 0.1), (0.07, 0.095, 0.08))
    sph("torso", M_GOLD, (x, 0, LT + 0.23), (0.065, 0.085, 0.13))
    sph("shoulders", M_GOLD, (x, 0, LT + 0.32), (0.06, 0.11, 0.04))
    cyl("neck", M_GOLD, (x, 0, LT + 0.33), (x + f * 0.01, 0, LT + 0.38), 0.025, verts=12)
    sph("head", M_GOLD, (x + f * 0.015, 0, LT + 0.42), (0.05, 0.048, 0.058))
    for s in (-1, 1):
        cyl("arm", M_GOLD, (x, s * 0.1, LT + 0.31), (x + f * 0.07, s * 0.07, LT + 0.17), 0.022, verts=12)
        sh = Vector((x - f * 0.03, s * 0.1, LT + 0.33))
        for k in range(6):                  # plates from the long top edge down to short lower ones
            e = math.radians(62 - k * 9); ln = 0.50 - 0.055 * k
            d = (f * math.cos(e), s * 0.22, math.sin(e))
            plate(sh + Vector((0, s * 0.004 * k, -0.012 * k)), d, ln, 0.075 - 0.004 * k, M_GOLD)


CX = AL / 2 - 0.2
cherub(-CX, +1); cherub(CX, -1)
LID = group("LID", _b)
LID_HOME = Vector((0, 0, ZT))

# ---- inside: two stone tablets, Aaron's rod (with buds, blossoms, almonds), the golden jar of manna ----------------
_b = set(bpy.data.objects)
TBL = []
for k, x in enumerate((-0.27, 0.19)):
    TBL.append(box("tablet", 0.40, 0.26, 0.055, (x, -0.15, Z0 + T_ + 0.028 + 0.001 * k), M_STONE, bevel=0.012, segs=3))
TABLETS = group("TABLETS", _b)
_b = set(bpy.data.objects)
RX0, RX1, RY, RZ = -0.5, 0.26, 0.17, Z0 + T_ + 0.02
cyl("rod", M_ROD, (RX0, RY, RZ), (RX1, RY, RZ + 0.01), 0.015, verts=12)
BLOOM = []
for k in range(9):
    x = lerp(RX0 + 0.08, RX1 - 0.04, k / 8); side = 1 if k % 2 else -1
    p = Vector((x, RY + side * 0.02, RZ + 0.018))
    lf = sph("leaf", M_LEAF, p + Vector((0.02, side * 0.03, 0.0)), (0.035, 0.014, 0.006), rot=(0, 0, side * 0.6))
    if k % 3 == 0:
        bl = sph("blossom", M_BLOSSOM, p + Vector((0, 0, 0.012)), (0.02, 0.02, 0.012), seg=16)
    elif k % 3 == 1:
        bl = sph("almond", M_ALMOND, p + Vector((0.0, -side * 0.01, 0.01)), (0.022, 0.014, 0.012), seg=16)
    else:
        bl = sph("bud", M_LEAF, p + Vector((0, 0, 0.01)), (0.012, 0.012, 0.014), seg=12)
    BLOOM.append((lf, k)); BLOOM.append((bl, k))
ROD = group("ROD", _b)
_b = set(bpy.data.objects)
PX, PY = 0.40, 0.165; PZ = Z0 + T_
sph("jar", M_POT, (PX, PY, PZ + 0.085), (0.085, 0.085, 0.09))
cyl("neck", M_POT, (PX, PY, PZ + 0.15), (PX, PY, PZ + 0.2), 0.045)
prim(bpy.ops.mesh.primitive_torus_add, "lip", M_POT, (PX, PY, PZ + 0.2), (1, 1, 1), major_radius=0.05, minor_radius=0.01, major_segments=24, minor_segments=8)
sph("lid", M_POT, (PX, PY, PZ + 0.205), (0.048, 0.048, 0.02))
sph("manna", M_BLOSSOM, (PX, PY, PZ + 0.215), (0.03, 0.03, 0.012), seg=12)
POT = group("POT", _b)
ROD_HOME, POT_HOME = Vector((0, 0, 0)), Vector((0, 0, 0))
for g in (TABLETS, ROD, POT): g.parent = ARK
# where they are laid "before the Testimony" (in front of the ark, -y side) during the detail beat
ROD_OUT, POT_OUT = Vector((0.05, -0.75, -(RZ - 0.02))), Vector((-0.65, -0.78, -PZ))


# ---- the 6-ft figure (faceless mannequin), standing beside the ark ------------------------------------------------
def standing(name, s, m, at):
    _f = set(bpy.data.objects)
    def E(nm, cz, hx, hy, hz, y=0.0):
        return sph(nm, m, (at[0] + y, at[1], s - cz * s), (hy * s, hz * s, hx * s))
    E("head", 0.062, 0.062, 0.05, 0.055); E("neck", 0.13, 0.03, 0.03, 0.03); E("chest", 0.25, 0.11, 0.105, 0.06)
    E("belly", 0.38, 0.08, 0.085, 0.052); E("hips", 0.48, 0.06, 0.095, 0.055)
    for sy in (-1, 1):
        E("thigh", 0.63, 0.13, 0.042, 0.042, y=sy * 0.055 * s); E("shin", 0.85, 0.12, 0.032, 0.032, y=sy * 0.055 * s)
        E("foot", 0.975, 0.025, 0.028, 0.06, y=sy * 0.055 * s)
        E("arm", 0.30, 0.12, 0.028, 0.028, y=sy * 0.135 * s); E("forearm", 0.50, 0.10, 0.024, 0.024, y=sy * 0.14 * s)
    return group(name, _f)


MAN = standing("MAN", 6 * FT, M_FIG, tuple(D.get("man_xy", (1.05, -0.25))))

# ---- dimension lines (gold), grown in at their events ---------------------------------------------------------------
LINES = []


def dimline(name, a, b, t_in, t_out, r=0.006):
    a, b = Vector(a), Vector(b); d = b - a; c = (a + b) / 2
    o = box(name, d.length, r * 2, r * 2, c, M_GOLDLINE)
    o.rotation_euler = d.to_track_quat("X", "Z").to_euler()
    ends = [sph(name + "_end", M_GOLDLINE, p, (r * 2.4,) * 3, seg=12) for p in (a, b)]
    LINES.append((o, ends, t_in, t_out)); return o


dimline("len", (-AL / 2, -AW / 2 - 0.12, ZT + 0.08), (AL / 2, -AW / 2 - 0.12, ZT + 0.08), EV["len"], EV["dims_out"])
dimline("wid", (AL / 2 + 0.12, -AW / 2, ZT + 0.08), (AL / 2 + 0.12, AW / 2, ZT + 0.08), EV["wid"], EV["dims_out"])
dimline("hgt", (-AL / 2 - 0.1, -AW / 2 - 0.1, Z0), (-AL / 2 - 0.1, -AW / 2 - 0.1, ZT), EV["hgt"], EV["dims_out"])

ANCH = {
    "ark": (0, 0, ZT + 0.55), "len": (0, -AW / 2 - 0.12, ZT + 0.1), "wid": (AL / 2 + 0.12, 0, ZT + 0.1),
    "hgt": (-AL / 2 - 0.1, -AW / 2 - 0.1, Z0 + AH / 2), "man": (D.get("man_xy", (1.05, -0.25))[0], D.get("man_xy", (1.05, -0.25))[1], 6 * FT + 0.12),
    "pole": (-PL / 2 + 0.2, -AW / 2 - 0.04, Z0 + 0.2), "cherub": (-CX, 0, ZT + 0.62), "mercy": (0.0, 0, ZT + 0.12),
    "pot": (PX, PY, PZ + 0.3), "rod": (-0.15, RY, RZ + 0.08), "tablets": (-0.05, -0.15, Z0 + 0.12),
    "pot_out": (PX + POT_OUT.x, PY + POT_OUT.y, 0.32), "rod_out": (-0.1 + ROD_OUT.x, RY + ROD_OUT.y, 0.12), "inside": (0, 0, ZT),
}

# ---- camera: shots of Hermite-interpolated keys (pos, target, lens); a new shot is a hard cut -----------------------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24 * 1.25
cam.data.clip_start, cam.data.clip_end = 0.02, 200
SHOTS = [(s["t0"], [(k[0], Vector(k[1]), Vector(k[2]), k[3] if len(k) > 3 else 24) for k in s["keys"]]) for s in D["shots"]]


def hermite(keys, t, idx):
    ts = [k[0] for k in keys]
    if len(keys) == 1 or t <= ts[0]: return keys[0][idx]
    if t >= ts[-1]: return keys[-1][idx]
    j = max(i for i in range(len(ts) - 1) if ts[i] <= t)
    def slope(i):
        if i == 0: return (keys[1][idx] - keys[0][idx]) / (ts[1] - ts[0])
        if i == len(ts) - 1: return (keys[i][idx] - keys[i - 1][idx]) / (ts[i] - ts[i - 1])
        return (keys[i + 1][idx] - keys[i - 1][idx]) / (ts[i + 1] - ts[i - 1])
    h = ts[j + 1] - ts[j]; u = (t - ts[j]) / h
    h00, h10, h01, h11 = 2 * u ** 3 - 3 * u ** 2 + 1, u ** 3 - 2 * u ** 2 + u, -2 * u ** 3 + 3 * u ** 2, u ** 3 - u ** 2
    return keys[j][idx] * h00 + slope(j) * h * h10 + keys[j + 1][idx] * h01 + slope(j + 1) * h * h11


def cam_at(t):
    keys = [s for s in SHOTS if s[0] <= t + 1e-6][-1][1]
    return hermite(keys, t, 1), hermite(keys, t, 2), hermite(keys, t, 3)


def lid_open(t):
    """0 = closed, 1 = fully off (beside the ark). Open/close windows from data.json events."""
    k = 0.0
    for a, b, c, d in EV["lid"]:         # [open start, open end, close start, close end]
        if a <= t < d: k = smooth(a, b, t) * (1 - smooth(c, d, t))
    return k


def apply(t):
    pos, tgt, lens = cam_at(t)
    cam.location = pos; cam.rotation_euler = (tgt - pos).normalized().to_track_quat("-Z", "Y").to_euler(); cam.data.lens = lens
    k = lid_open(t)
    up = smooth(0.0, 0.35, k); over = smooth(0.25, 1.0, k)          # lift, then swing to the +y side and down to the floor
    LID.location = LID_HOME + Vector((0, 1.05 * over, 0.45 * up - (ZT + 0.45) * over))
    LID.rotation_euler = (math.radians(-6 * math.sin(math.pi * k)), 0, 0)
    TOP.data.energy = D.get("top", 40) * smooth(0.2, 0.9, k)
    # pot + rod: laid "before" the ark, then back in (the detail beat)
    ko = smooth(EV["out"][0], EV["out"][1], t) * (1 - smooth(EV["back"][0], EV["back"][1], t))
    arc = Vector((0, 0, 0.45 * math.sin(math.pi * ko)))
    ROD.location = ROD_HOME.lerp(ROD_OUT, ko) + arc; POT.location = POT_HOME.lerp(POT_OUT, ko) + arc
    fa = 1 - smooth(EV["fade"][0], EV["fade"][1], t) if t < EV.get("unfade", 1e9) else 1.0
    for v in FADES: v.outputs[0].default_value = fa
    show(ROD, fa > 0.01); show(POT, fa > 0.01)
    # the rod's buds, blossoms and almonds: shown from the start ("Aaron's rod that budded"); during the rod beat they
    # vanish at "bloom_hide" and grow back one by one from "bloom" (sprouted, blossomed, bore ripe almonds)
    for o, kk in BLOOM:
        if "s0" not in o: o["s0"] = list(o.scale)
        g = 1.0 if t < EV["bloom_hide"] else smooth(EV["bloom"] + 0.3 * kk, EV["bloom"] + 0.3 * kk + 0.45, t)
        o.scale = [v * max(g, 0.02) for v in o["s0"]]
        if g < 0.03: o.hide_render = True
    show(MAN, EV["man_in"] <= t < EV["man_out"])
    for o, ends, t_in, t_out in LINES:
        kk = smooth(t_in, t_in + 0.6, t) if t < t_out else 0.0
        o.scale = (max(kk, 1e-3), 1, 1); o.hide_render = kk <= 0.001
        for e in ends: e.hide_render = kk <= 0.001
    temple = EV["temple"][0] <= t < EV["temple"][1]; heaven = t >= EV["heaven"]
    show(VEIL, not temple and not heaven); show(TEMPLE, temple); show(HEAVEN, heaven); FLOOR.hide_render = heaven
    # the fate beat: lights dim; heaven: the world turns bright gold-white
    dim = 1 - 0.75 * smooth(EV["dim"][0], EV["dim"][1], t) * (1 - smooth(EV["heaven"] - 0.01, EV["heaven"], t))
    for o, e0 in LIGHTS0.items(): o.data.energy = e0 * dim
    hk = smooth(EV["heaven"], EV["heaven"] + 2.0, t)
    HMIX.inputs["Factor"].default_value = hk
    sc.world.node_tree.nodes["Background"].inputs["Strength"].default_value = 1.0 + 0.4 * hk
    # the ark in heaven rises a little (tablets, rod and jar are parented to it)
    rise = 0.25 * smooth(EV["heaven"], DUR, t)
    ARK.location = (0, 0, rise); LID.location.z += rise


# ---- render ---------------------------------------------------------------------------------------------------------
os.makedirs(OUT, exist_ok=True)
f0 = int(opt["--from"] or 1); f1 = int(opt["--to"] or NF); stp = int(opt["--step"])
frames = [int(x) for x in opt["--frames"].split(",")] if opt["--frames"] else list(range(f0, f1 + 1, stp))
anchors = {}
if not os.path.exists(os.path.join(OUT, "anchors.json")) or "--anchors" in argv:
    for f in range(1, NF + 1):
        apply((f - 1) / FPS); bpy.context.view_layer.update()
        row = {}
        for k, p in ANCH.items():
            v = world_to_camera_view(sc, cam, Vector(p)); row[k] = [round(v.x * W, 1), round((1 - v.y) * H, 1), round(v.z, 2)]
        anchors[str(f)] = row
    json.dump(anchors, open(os.path.join(OUT, "anchors.json"), "w"))
t_start = time.time()
for f in frames:
    apply((f - 1) / FPS); sc.frame_set(f); apply((f - 1) / FPS)
    sc.render.filepath = os.path.join(OUT, f"f_{f:04d}.jpg")
    bpy.ops.render.render(write_still=True)
    print(f"COV frame {f}/{NF} {time.time() - t_start:.1f}s", flush=True)
