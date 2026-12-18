"""3D "ascending pillars" Short renderer (Blender, Eevee, headless, $0). Reusable for any ranked-value topic.

The camera glides sideways past gold/stone pillars that grow taller (height proportional to the value); each pillar
carries a navy name plate, a big counting number, a unit line and a small sub-label (e.g. the verse). The last (largest)
pillar gets the finale: the camera dives to its base, tilts up to find the top, then cranes up to its label while a light
blooms on its crown. Each pillar can carry its own stone/metal tint ("tint") and a framed picture standing on its cap,
flush with the front face ("portrait": a PNG path relative to the repo root); pillars without a picture keep a small
emblem made from primitives. Numbers show their real final value from the first frame (no count-up); only the hero
shows "???" until the camera finds its top.

usage:
  blender -b -P tools/pillars/pillars.py -- DATA.json OUTDIR [--from F] [--to F] [--step N] [--frames 1,90,300] [--scale 0.5] [--samples 32]
Frames are written as OUTDIR/f_0001.jpg ... (JPEG q92, to keep disk use small); tools/pillars/finish.py adds the 2D
header, the music bed and encodes the MP4.

DATA.json keys: items [{name, value, sub, emblem, display?, unit?, sub2?, tint?, portrait?}], unit, w, h, fps, duration (or "auto"),
dt (s between pillar focus times, default 1.0), dwell (0..0.8: how much the glide slows at each label, default 0),
hmax (tallest pillar in m, default 19.5), ruler (tick step on the hero pillar, in value units) and ruler_fmt ("{} YRS").
display is the final text of the number (e.g. "9¾"). tint is one of the TINTS keys below (default gold);
portrait_size (m, default 1.2) and cam_lift (m, raises the glide camera to fit the picture under the header). emblem is one of
tablets, globe, star, beam, tent, scroll, tree, ark, hourglass, crown, harp, temple, sword, wings, statue, bed, cube
(anything else -> a gold medallion).

Opt-in timeline mode (v026 / p009, 2026-12-18; every key below is optional and the default render is unchanged):
  keep_order (true: pillars stand in the JSON order, e.g. chronological, instead of sorted by value);
  item keys: flood (a slot with no pillar: a band of code-drawn water across the row that rises at flood_t [t0, t1]),
  compact (only the big number on the face: for pillars too short for the full label), emit (glow strength of the shaft);
  hero (index of the pillar that gets the crown light; default the tallest), crown_t [t0, t1] (the crown light swells),
  shots [{t0, keys: [[t, pos, target, lens], ...]}] (the camera follows these keys instead of the glide + finale; numbers show
  from frame 1, no "???" tease), level_line {value, from, to, t0, t1, fade: [t0, t1]} (a thin gold line at the height of
  value, drawn from pillar index "from" to "to" over [t0, t1]), anchors {name: [x, y, z] | item index} exported per frame
  to OUTDIR/anchors.json for 2D labels (tools/pillars/noahyear_finish.py).
"""
import bpy, bmesh, json, math, os, random, sys, time
from mathutils import Vector, noise

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FONT = os.path.join(ROOT, "assets/fonts/NunitoBlack-static-noverlap.ttf")  # overlaps removed (fontTools): Blender mis-fills overlapping contours

argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
DATA, OUT = argv[0], argv[1]
opt = {"--frames": None, "--from": None, "--to": None, "--step": "1", "--scale": "1", "--samples": "16", "--fast": "0"}
for i, a in enumerate(argv):
    if a in opt: opt[a] = argv[i + 1]
D = json.load(open(DATA))
ITEMS = list(D["items"]) if D.get("keep_order") else sorted(D["items"], key=lambda e: e["value"])
VAL = lambda e: e.get("value") or 0
W, H, FPS = D.get("w", 1080), D.get("h", 1920), D.get("fps", 30)
UNIT = D.get("unit", "YEARS")

# ---- layout -----------------------------------------------------------------------------------------------------
SPACING, PW = 3.3, 1.7                     # pillar spacing and width (m)
FACE_Y = -PW / 2                           # front face plane
VMAX = max(VAL(e) for e in ITEMS)
HMAX = D.get("hmax", 19.5)
K = HMAX / VMAX                             # tallest pillar HMAX m; heights strictly proportional
SC = HMAX / 19.5                            # finale framing was tuned for a 19.5 m hero
HMIN_LABEL = 2.35
PX = [i * SPACING for i in range(len(ITEMS))]
PH = [max(VAL(e) * K, 0.2) for e in ITEMS]
N = len(ITEMS)
HERO = D.get("hero", max(range(N), key=lambda i: VAL(ITEMS[i])) if D.get("keep_order") else N - 1)
TIMELINE = "shots" in D

NAVY, GOLD, CREAM = (0.0035, 0.0056, 0.016), (0.89, 0.53, 0.075), (0.96, 0.90, 0.78)


def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


# ---- scene ------------------------------------------------------------------------------------------------------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.resolution_percentage = int(float(opt["--scale"]) * 100)
sc.render.fps = FPS
sc.render.image_settings.file_format = "JPEG"
sc.render.image_settings.quality = 92
ee = sc.eevee
ee.taa_render_samples = int(opt["--samples"])
ee.use_gtao, ee.gtao_distance, ee.gtao_factor = True, 1.2, 1.0
ee.use_bloom, ee.bloom_threshold, ee.bloom_intensity, ee.bloom_radius = True, 1.1, 0.06, 6.5
FAST = opt["--fast"] == "1"
ee.use_ssr = not FAST
ee.use_soft_shadows = False
ee.shadow_cascade_size = "2048"
ee.shadow_cube_size = "1024"
ee.use_motion_blur = False   # 8-16 TAA samples give stepped ghosts on text; a clean glide reads better
ee.motion_blur_shutter = 0.32
ee.motion_blur_steps = 1
try:
    sc.view_settings.view_transform = "AgX"
    sc.view_settings.look = "AgX - Punchy"
except Exception:
    sc.view_settings.view_transform = "Filmic"
sc.view_settings.exposure = 0.15


def mat(name, color, rough=0.5, metal=0.0, emit=None, estr=0.0, noise_col=None, bump=0.0, nscale=6.0, fog=True):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = color
    b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = emit; b.inputs["Emission Strength"].default_value = estr
    if noise_col or bump:
        tc = nt.nodes.new("ShaderNodeTexCoord"); nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = nscale; nz.inputs["Detail"].default_value = 8; nz.inputs["Roughness"].default_value = 0.6
        nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
        if noise_col:
            ramp = nt.nodes.new("ShaderNodeValToRGB")
            ramp.color_ramp.elements[0].color = noise_col[0]; ramp.color_ramp.elements[1].color = noise_col[1]
            ramp.color_ramp.elements[0].position = 0.35; ramp.color_ramp.elements[1].position = 0.68
            nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"]); nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
        if bump:
            bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = 0.02
            nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    if fog: add_fog(m)
    return m


FOG_COL, FOG_D, FOG_H = srgb("#d9967a"), 0.0105, 70.0


def add_fog(m):
    """Mix the surface toward the horizon colour with camera distance (thinner with height)."""
    nt = m.node_tree; out = nt.nodes["Material Output"]; src = out.inputs["Surface"].links[0].from_socket
    cd = nt.nodes.new("ShaderNodeCameraData"); ge = nt.nodes.new("ShaderNodeNewGeometry")
    sp = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(ge.outputs["Position"], sp.inputs[0])
    m1 = nt.nodes.new("ShaderNodeMath"); m1.operation = "MULTIPLY"; m1.inputs[1].default_value = -FOG_D
    nt.links.new(cd.outputs["View Distance"], m1.inputs[0])
    ex = nt.nodes.new("ShaderNodeMath"); ex.operation = "EXPONENT"; nt.links.new(m1.outputs[0], ex.inputs[0])
    inv = nt.nodes.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
    nt.links.new(ex.outputs[0], inv.inputs[1])
    hz = nt.nodes.new("ShaderNodeMapRange"); hz.inputs["From Min"].default_value = 0; hz.inputs["From Max"].default_value = FOG_H
    hz.inputs["To Min"].default_value = 1.0; hz.inputs["To Max"].default_value = 0.35
    nt.links.new(sp.outputs["Z"], hz.inputs["Value"])
    fac = nt.nodes.new("ShaderNodeMath"); fac.operation = "MULTIPLY"; fac.use_clamp = True
    nt.links.new(inv.outputs[0], fac.inputs[0]); nt.links.new(hz.outputs["Result"], fac.inputs[1])
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = FOG_COL
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(fac.outputs[0], mx.inputs[0]); nt.links.new(src, mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])


M_PILLAR = mat("pillar", srgb("#d9a85a"), 0.33, 0.6, noise_col=(srgb("#cf9b52"), srgb("#e2b870")), bump=0.03, nscale=1.3)
# per-pillar tints: (base, noise lo, noise hi, roughness, metallic, trim colour, light text?)
TINTS = {
    "gold":      ("#d9a85a", "#cf9b52", "#e2b870", 0.33, 0.6, "#f2c14e", False),
    "marble":    ("#e9e4dc", "#d3ccc1", "#f4f1ec", 0.26, 0.0, "#f2c14e", False),
    "silver":    ("#c3c8cf", "#b0b6be", "#d6dae0", 0.27, 0.9, "#e4e8ee", False),
    "pewter":    ("#9aa0a9", "#878e97", "#adb3bb", 0.36, 0.85, "#d5d9df", False),
    "iron":      ("#4b5058", "#3d4249", "#5a6068", 0.42, 0.85, "#aeb4bc", True),
    "lapis":     ("#2b4a90", "#21397a", "#3b62ae", 0.3, 0.1, "#f2c14e", True),
    "verdigris": ("#5f9e8d", "#4c8979", "#7ab5a4", 0.5, 0.2, "#f2c14e", False),
    "jade":      ("#3d8a5b", "#2d7349", "#58a474", 0.3, 0.05, "#f2c14e", True),
    "porphyry":  ("#7e2f35", "#69262b", "#94404a", 0.32, 0.1, "#f2c14e", True),
    "bronze":    ("#9a6234", "#83512a", "#ae7643", 0.38, 0.85, "#d79a5c", True),
    "rose":      ("#c98c7c", "#b97b6b", "#d9a08f", 0.3, 0.8, "#e8b4a2", False),
    "amethyst":  ("#6a4a8c", "#563a76", "#7f5ea3", 0.3, 0.1, "#f2c14e", True),
}
_TM = {}


def tint_mats(name):
    """(pillar, trim, number text, small text) materials for a tint, made once."""
    if name not in _TM:
        b, lo, hi, r, me, trim, light = TINTS[name]
        mp = M_PILLAR if name == "gold" else mat("pillar_" + name, srgb(b), r, me, noise_col=(srgb(lo), srgb(hi)), bump=0.03, nscale=1.3)
        mt = M_CAP if trim == "#f2c14e" else mat("trim_" + name, srgb(trim), 0.22, 1.0)
        if light:
            tx = mat("txt_light_" + name, srgb("#f6eedd"), 0.4, 0.0, emit=srgb("#f6eedd"), estr=0.35)
            tx2 = mat("txt_light2_" + name, srgb("#eadfca"), 0.45, 0.0, emit=srgb("#eadfca"), estr=0.25)
        else:
            tx, tx2 = M_TXT_NAVY, M_TXT_NAVY2
        _TM[name] = (mp, mt, tx, tx2)
    return _TM[name]


def picture_mat(path):
    """A picture that reads on a phone: the image as base colour plus a matching emission, so it never falls into shadow."""
    m = bpy.data.materials.new("pic_" + os.path.basename(path)); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tex = nt.nodes.new("ShaderNodeTexImage"); tex.image = bpy.data.images.load(os.path.join(ROOT, path))
    tex.interpolation = "Cubic"
    nt.links.new(tex.outputs["Color"], b.inputs["Base Color"]); nt.links.new(tex.outputs["Color"], b.inputs["Emission Color"])
    b.inputs["Emission Strength"].default_value = D.get("portrait_glow", 0.55)
    b.inputs["Roughness"].default_value = 0.5; b.inputs["Specular IOR Level"].default_value = 0.2
    add_fog(m)
    return m
M_PLINTH = mat("plinth", srgb("#5b4430"), 0.75, 0.0, noise_col=(srgb("#4a3624"), srgb("#6e543a")), bump=0.3, nscale=9)
M_CAP = mat("cap", srgb("#f2c14e"), 0.2, 1.0)
M_GOLD = mat("gold", srgb("#f2c14e"), 0.22, 1.0, emit=srgb("#f2c14e"), estr=0.15)
M_NAVY = mat("navy", srgb("#0b1022"), 0.35, 0.2)
M_PLATE = mat("plate", srgb("#101733"), 0.3, 0.3)
M_TXT_GOLD = mat("txt_gold", srgb("#f6cf6a"), 0.3, 0.4, emit=srgb("#f2c14e"), estr=0.9)
M_TXT_NAVY = mat("txt_navy", srgb("#0b1022"), 0.45, 0.0)
M_TXT_NAVY2 = mat("txt_navy2", srgb("#1c2547"), 0.5, 0.0)
M_STONE = mat("stone", srgb("#d8ccb4"), 0.7, 0.0, bump=0.2, nscale=14)
M_SAND = mat("sand", srgb("#a77a4c"), 0.92, 0.0, noise_col=(srgb("#8a6038"), srgb("#b98d5c")), bump=0.35, nscale=0.8)
M_DUNE = mat("dune", srgb("#6e4a3a"), 0.95, 0.0)
M_LIGHT = mat("light", (1, 0.85, 0.55, 1), 0.5, 0.0, emit=srgb("#ffd88a"), estr=6.0)
M_BEAM = bpy.data.materials.new("beam"); M_BEAM.use_nodes = True
_nt = M_BEAM.node_tree; _nt.nodes.remove(_nt.nodes["Principled BSDF"])
_em = _nt.nodes.new("ShaderNodeEmission"); _em.inputs["Color"].default_value = srgb("#ffe2a6"); _em.inputs["Strength"].default_value = 1.6
_tr = _nt.nodes.new("ShaderNodeBsdfTransparent"); _mx = _nt.nodes.new("ShaderNodeMixShader"); _mx.inputs["Fac"].default_value = 0.22
_nt.links.new(_tr.outputs[0], _mx.inputs[1]); _nt.links.new(_em.outputs[0], _mx.inputs[2])
_nt.links.new(_mx.outputs[0], _nt.nodes["Material Output"].inputs["Surface"])
M_BEAM.blend_method = "BLEND"; M_BEAM.shadow_method = "NONE"
# code-drawn water (the p005/p008 sea shader) for "flood" slots
M_SEA = bpy.data.materials.new("sea"); M_SEA.use_nodes = True
_nt = M_SEA.node_tree; _b = _nt.nodes["Principled BSDF"]
_b.inputs["Roughness"].default_value = 0.2; _b.inputs["Specular IOR Level"].default_value = 0.6
_tc = _nt.nodes.new("ShaderNodeTexCoord"); _nz = _nt.nodes.new("ShaderNodeTexNoise"); _nz.noise_dimensions = "4D"
_nz.inputs["Scale"].default_value = 0.5; _nz.inputs["Detail"].default_value = 6; _nt.links.new(_tc.outputs["Object"], _nz.inputs["Vector"])
SEA_W = _nz.inputs["W"]
_bp = _nt.nodes.new("ShaderNodeBump"); _bp.inputs["Strength"].default_value = 0.4; _bp.inputs["Distance"].default_value = 0.25
_nt.links.new(_nz.outputs["Fac"], _bp.inputs["Height"]); _nt.links.new(_bp.outputs["Normal"], _b.inputs["Normal"])
_fr = _nt.nodes.new("ShaderNodeLayerWeight"); _fr.inputs["Blend"].default_value = 0.35
_cr = _nt.nodes.new("ShaderNodeValToRGB"); _cr.color_ramp.elements[0].color = srgb("#0c4566"); _cr.color_ramp.elements[1].color = srgb("#5fb2d6")
_b.inputs["Emission Color"].default_value = srgb("#1f6f9a"); _b.inputs["Emission Strength"].default_value = 0.35
_nt.links.new(_fr.outputs["Facing"], _cr.inputs["Fac"]); _nt.links.new(_cr.outputs["Color"], _b.inputs["Base Color"])
add_fog(M_SEA)

# ---- world: dusk gradient + sun glow + fog ---------------------------------------------------------------------
SUN_DIR = Vector((-0.55, -0.62, 0.20)).normalized()   # direction TO the sun (front-left, low): warm light on the faces
GLOW_DIR = Vector((0.35, 0.93, 0.07)).normalized()    # bright horizon glow behind the pillars
world = bpy.data.worlds.new("dusk"); sc.world = world; world.use_nodes = True
wn = world.node_tree.nodes; wl = world.node_tree.links
bg = wn["Background"]
tc = wn.new("ShaderNodeTexCoord")
sep = wn.new("ShaderNodeSeparateXYZ"); wl.new(tc.outputs["Generated"], sep.inputs[0])
ramp = wn.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
cr.elements[0].position, cr.elements[0].color = 0.0, srgb("#3a2a2c")
cr.elements[1].position, cr.elements[1].color = 0.6, srgb("#121a3e")
for p, c in ((0.075, "#f3a457"), (0.13, "#d0704e"), (0.22, "#7a3f58"), (0.36, "#2a2550")):
    e = cr.elements.new(p); e.color = srgb(c)
mr = wn.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = -0.08; mr.inputs["From Max"].default_value = 1.0
wl.new(sep.outputs["Z"], mr.inputs["Value"]); wl.new(mr.outputs["Result"], ramp.inputs["Fac"])
dot = wn.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"; dot.inputs[1].default_value = GLOW_DIR
wl.new(tc.outputs["Generated"], dot.inputs[0])
pw = wn.new("ShaderNodeMath"); pw.operation = "POWER"; pw.use_clamp = False; pw.inputs[1].default_value = 6.0
mx0 = wn.new("ShaderNodeMath"); mx0.operation = "MAXIMUM"; mx0.inputs[1].default_value = 0.0
wl.new(dot.outputs["Value"], mx0.inputs[0]); wl.new(mx0.outputs[0], pw.inputs[0])
glow = wn.new("ShaderNodeMix"); glow.data_type = "RGBA"; glow.blend_type = "ADD"
wl.new(pw.outputs[0], glow.inputs["Factor"]); wl.new(ramp.outputs["Color"], glow.inputs[6])
glow.inputs[7].default_value = srgb("#ffc77a")
# soft cloud streaks in the low sky
cn = wn.new("ShaderNodeTexNoise"); cn.inputs["Scale"].default_value = 2.2; cn.inputs["Detail"].default_value = 6
cm = wn.new("ShaderNodeMapping"); cm.inputs["Scale"].default_value = (1.0, 1.0, 9.0)
wl.new(tc.outputs["Generated"], cm.inputs[0]); wl.new(cm.outputs[0], cn.inputs["Vector"])
crm = wn.new("ShaderNodeMapRange"); crm.inputs["From Min"].default_value = 0.5; crm.inputs["From Max"].default_value = 0.72
wl.new(cn.outputs["Fac"], crm.inputs["Value"])
band = wn.new("ShaderNodeFloatCurve")
bc = band.mapping.curves[0]; bc.points[0].location = (0.0, 0.0); bc.points[1].location = (1.0, 0.0)
for px_, py_ in ((0.03, 0.0), (0.1, 0.9), (0.22, 0.5), (0.4, 0.0)): bc.points.new(px_, py_)
band.mapping.update(); wl.new(sep.outputs["Z"], band.inputs["Value"])
cfac = wn.new("ShaderNodeMath"); cfac.operation = "MULTIPLY"
wl.new(crm.outputs["Result"], cfac.inputs[0]); wl.new(band.outputs["Value"], cfac.inputs[1])
cf2 = wn.new("ShaderNodeMath"); cf2.operation = "MULTIPLY"; cf2.inputs[1].default_value = 0.55
wl.new(cfac.outputs[0], cf2.inputs[0])
cloud = wn.new("ShaderNodeMix"); cloud.data_type = "RGBA"; cloud.blend_type = "SCREEN"
wl.new(cf2.outputs[0], cloud.inputs["Factor"]); wl.new(glow.outputs[2], cloud.inputs[6])
cloud.inputs[7].default_value = srgb("#ffc9a0")
# sun disk
pw2 = wn.new("ShaderNodeMath"); pw2.operation = "POWER"; pw2.inputs[1].default_value = 900.0
wl.new(mx0.outputs[0], pw2.inputs[0])
sd = wn.new("ShaderNodeMath"); sd.operation = "MULTIPLY"; sd.inputs[1].default_value = 6.0; sd.use_clamp = False
wl.new(pw2.outputs[0], sd.inputs[0])
disk = wn.new("ShaderNodeMix"); disk.data_type = "RGBA"; disk.blend_type = "ADD"
wl.new(sd.outputs[0], disk.inputs["Factor"]); wl.new(cloud.outputs[2], disk.inputs[6]); disk.inputs[7].default_value = srgb("#fff0c8")
wl.new(disk.outputs[2], bg.inputs["Color"]); bg.inputs["Strength"].default_value = 1.0

# ---- lights -----------------------------------------------------------------------------------------------------
def look_rot(direction):
    return direction.to_track_quat("-Z", "Y").to_euler()


sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sc.collection.objects.link(sun)
sun.data.energy, sun.data.color, sun.data.angle = 3.6, (1.0, 0.78, 0.55), math.radians(3)
sun.rotation_euler = look_rot(-SUN_DIR)
sun.data.shadow_cascade_max_distance = 120
rim = bpy.data.objects.new("rim", bpy.data.lights.new("rim", "SUN")); sc.collection.objects.link(rim)
rim.data.energy, rim.data.color = 1.4, (1.0, 0.72, 0.45)
rim.rotation_euler = look_rot(-GLOW_DIR); rim.data.use_shadow = False
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "SUN")); sc.collection.objects.link(fill)
fill.data.energy, fill.data.color = 0.35, (0.55, 0.62, 1.0)
fill.rotation_euler = look_rot(-Vector((0.3, -1, 0.8)).normalized()); fill.data.use_shadow = False


# ---- helpers ----------------------------------------------------------------------------------------------------
def add(obj, m=None):
    sc.collection.objects.link(obj)
    if m: obj.data.materials.append(m)
    return obj


def box(name, sx, sy, sz, loc, m, bevel=0.0, segs=3):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * sx, v.co.y * sy, v.co.z * sz))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = add(bpy.data.objects.new(name, me), m); o.location = loc
    if bevel:
        bv = o.modifiers.new("bevel", "BEVEL"); bv.width = bevel; bv.segments = segs; bv.limit_method = "ANGLE"
    for p in me.polygons: p.use_smooth = True
    return o


def prim(op, name, m, loc, scale=(1, 1, 1), rot=(0, 0, 0), **kw):
    op(location=loc, rotation=rot, **kw); o = bpy.context.active_object; o.name = name
    o.scale = scale; o.data.materials.append(m)
    return o


def text(body, size, loc, m, extrude=0.012, maxw=None, align="CENTER"):
    cu = bpy.data.curves.new("t", "FONT"); cu.body = body; cu.font = FONTOBJ; cu.size = size
    cu.align_x = align; cu.align_y = "CENTER"; cu.extrude = extrude; cu.resolution_u = 5
    o = add(bpy.data.objects.new("t_" + body[:12], cu), m)
    o.location = loc; o.rotation_euler = (math.pi / 2, 0, 0)
    if maxw:
        bpy.context.view_layer.update()
        if o.dimensions.x > maxw: s = maxw / o.dimensions.x; o.scale = (s, s, 1)
    return o


FONTOBJ = bpy.data.fonts.load(FONT)


def collect(objs, parent):
    for o in objs: o.parent = parent; o.matrix_parent_inverse = parent.matrix_world.inverted()


PSIZE = D.get("portrait_size", 1.2)   # picture side (m); the frame adds a border


def picture(path, x, top, trim):
    """Framed picture standing on the cap, flush with the front face: base step, trim frame, navy mat, the image."""
    y = FACE_Y + 0.16; fw = PSIZE + 0.16
    box("pic_base", fw + 0.1, 0.34, 0.1, (x, y + 0.05, top + 0.05), trim, bevel=0.02)
    zc = top + 0.1 + fw / 2
    box("pic_frame", fw, 0.12, fw, (x, y + 0.06, zc), trim, bevel=0.025)
    box("pic_mat", PSIZE + 0.05, 0.02, PSIZE + 0.05, (x, y - 0.005, zc), M_PLATE)
    o = prim(bpy.ops.mesh.primitive_plane_add, "pic", picture_mat(path), (x, y - 0.02, zc), (PSIZE / 2, PSIZE / 2, 1), (math.pi / 2, 0, 0))
    return top + 0.1 + fw


def emblem(kind, x, top):
    """Small primitive emblem on a pillar top; returns a spinning root empty."""
    root = bpy.data.objects.new("emb_" + kind, None); sc.collection.objects.link(root)
    root.location = (x, 0, top); z = top; parts = []
    if kind == "none":
        return root
    if kind == "tablets":
        for dx in (-0.2, 0.2):
            parts.append(box("tab", 0.34, 0.09, 0.56, (x + dx, 0, z + 0.3), M_STONE, bevel=0.05))
            parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "tabtop", M_STONE, (x + dx, 0, z + 0.58), (0.17, 0.045, 0.17), (math.pi / 2, 0, 0), vertices=32))
    elif kind == "globe":
        parts.append(prim(bpy.ops.mesh.primitive_uv_sphere_add, "globe", M_PLATE, (x, 0, z + 0.5), (0.36,) * 3, segments=48, ring_count=24))
        parts.append(prim(bpy.ops.mesh.primitive_torus_add, "ring1", M_GOLD, (x, 0, z + 0.5), (1, 1, 1), (math.radians(90), 0, 0), major_radius=0.42, minor_radius=0.022))
        parts.append(prim(bpy.ops.mesh.primitive_torus_add, "ring2", M_GOLD, (x, 0, z + 0.5), (1, 1, 1), (0, 0, 0), major_radius=0.42, minor_radius=0.022))
        parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "stand", M_GOLD, (x, 0, z + 0.06), (0.16, 0.16, 0.06), vertices=32))
    elif kind == "star":
        bm = bmesh.new(); vs = []
        for i in range(10):
            r = 0.46 if i % 2 == 0 else 0.19; a = math.pi / 2 + i * math.pi / 5
            vs.append(bm.verts.new((r * math.cos(a), 0, r * math.sin(a))))
        bm.faces.new(vs); me = bpy.data.meshes.new("star"); bm.to_mesh(me); bm.free()
        o = add(bpy.data.objects.new("star", me), M_GOLD); o.location = (x, 0, z + 0.55)
        so = o.modifiers.new("s", "SOLIDIFY"); so.thickness = 0.12; so.offset = 0
        bv = o.modifiers.new("b", "BEVEL"); bv.width = 0.02; bv.segments = 2
        parts.append(o); parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "stand", M_GOLD, (x, 0, z + 0.05), (0.14, 0.14, 0.05), vertices=32))
    elif kind == "beam":
        o = prim(bpy.ops.mesh.primitive_cylinder_add, "beam", M_BEAM, (x, 0, z + 30), (0.16, 0.16, 30), vertices=48)
        parts.append(o)
        parts.append(prim(bpy.ops.mesh.primitive_torus_add, "halo", M_LIGHT, (x, 0, z + 0.35), (1, 1, 1), (0, 0, 0), major_radius=0.45, minor_radius=0.03))
    elif kind == "tent":
        parts.append(prim(bpy.ops.mesh.primitive_cone_add, "tent", M_STONE, (x, 0, z + 0.36), (0.62, 0.5, 0.72), (0, 0, math.pi / 4), vertices=4, depth=1.0))
        parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "pole", M_GOLD, (x, 0, z + 0.8), (0.025, 0.025, 0.12), vertices=12))
    elif kind == "scroll":
        parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "scroll", M_STONE, (x, 0, z + 0.2), (0.17, 0.17, 0.55), (0, math.pi / 2, 0), vertices=40))
        for dx in (-0.62, 0.62):
            parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "knob", M_GOLD, (x + dx, 0, z + 0.2), (0.07, 0.07, 0.09), (0, math.pi / 2, 0), vertices=24))
    elif kind == "tree":
        parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "trunk", M_PLINTH, (x, 0, z + 0.3), (0.07, 0.07, 0.3), vertices=16))
        for dx, dz, r in ((0, 0.86, 0.3), (-0.24, 0.7, 0.23), (0.24, 0.7, 0.23), (0, 0.66, 0.24)):
            parts.append(prim(bpy.ops.mesh.primitive_ico_sphere_add, "leaf", M_GOLD, (x + dx, 0, z + dz), (r, r, r * 0.9), subdivisions=3))
    elif kind == "ark":
        h = box("hull", 1.25, 0.42, 0.26, (x, 0, z + 0.16), M_PLINTH, bevel=0.1, segs=4)
        parts += [h, box("cabin", 0.62, 0.3, 0.22, (x, 0, z + 0.4), M_STONE, bevel=0.03), box("roof", 0.7, 0.36, 0.05, (x, 0, z + 0.53), M_GOLD, bevel=0.015)]
    elif kind == "hourglass":
        for dz, r in ((0.08, 0.36), (1.02, 0.36)):
            parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "disc", M_GOLD, (x, 0, z + dz), (r, r, 0.05), vertices=48))
        parts.append(prim(bpy.ops.mesh.primitive_cone_add, "lo", M_LIGHT, (x, 0, z + 0.32), (1, 1, 1), vertices=40, radius1=0.27, radius2=0.03, depth=0.42))
        parts.append(prim(bpy.ops.mesh.primitive_cone_add, "hi", M_LIGHT, (x, 0, z + 0.78), (1, 1, 1), (math.pi, 0, 0), vertices=40, radius1=0.27, radius2=0.03, depth=0.42))
        for a in range(3):
            ang = a * 2 * math.pi / 3
            parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "post", M_GOLD, (x + 0.3 * math.cos(ang), 0.3 * math.sin(ang), z + 0.55), (0.025, 0.025, 0.47), vertices=12))
    elif kind == "crown":
        parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "band", M_GOLD, (x, 0, z + 0.17), (0.34, 0.34, 0.12), vertices=48))
        parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "cushion", M_PLATE, (x, 0, z + 0.2), (0.3, 0.3, 0.12), vertices=40))
        for a in range(8):
            ang = a * math.pi / 4
            px_, py_ = x + 0.32 * math.cos(ang), 0.32 * math.sin(ang)
            parts.append(prim(bpy.ops.mesh.primitive_cone_add, "pt", M_GOLD, (px_, py_, z + 0.4), (1, 1, 1), vertices=16, radius1=0.07, radius2=0.0, depth=0.22))
            parts.append(prim(bpy.ops.mesh.primitive_uv_sphere_add, "pearl", M_LIGHT if a % 2 else M_GOLD, (px_, py_, z + 0.53), (0.045,) * 3, segments=16, ring_count=8))
    elif kind == "harp":
        bm = bmesh.new(); vs = [bm.verts.new(v) for v in ((-0.3, 0, 0.0), (0.3, 0, 0.0), (0.38, 0, 0.95), (-0.3, 0, 0.75))]
        bm.faces.new(vs); me = bpy.data.meshes.new("harp"); bm.to_mesh(me); bm.free()
        o = add(bpy.data.objects.new("harp", me), M_GOLD); o.location = (x, 0, z + 0.05)
        w = o.modifiers.new("w", "WIREFRAME"); w.thickness = 0.07
        parts.append(o)
        for k in range(5):
            xx = -0.2 + k * 0.1; top_ = 0.78 + (xx + 0.3) * 0.25
            parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "str", M_LIGHT, (x + xx, 0, z + 0.05 + top_ / 2), (0.008, 0.008, top_ / 2), vertices=8))
    elif kind == "temple":
        parts.append(box("base", 1.05, 0.7, 0.1, (x, 0, z + 0.05), M_STONE, bevel=0.02))
        for dx in (-0.4, -0.13, 0.13, 0.4):
            parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "col", M_GOLD, (x + dx, -0.22, z + 0.36), (0.055, 0.055, 0.26), vertices=20))
        parts.append(box("cella", 0.8, 0.36, 0.5, (x, 0.08, z + 0.35), M_STONE, bevel=0.02))
        parts.append(box("lintel", 1.05, 0.7, 0.08, (x, 0, z + 0.66), M_GOLD, bevel=0.015))
        parts.append(prim(bpy.ops.mesh.primitive_cone_add, "roof", M_STONE, (x, 0, z + 0.82), (0.75, 0.5, 1), (0, 0, math.pi / 4), vertices=4, radius1=1.0, depth=0.26))
    elif kind == "sword":
        parts.append(box("blade", 0.16, 0.04, 1.05, (x, 0, z + 0.8), M_GOLD, bevel=0.012))
        parts.append(prim(bpy.ops.mesh.primitive_cone_add, "tip", M_GOLD, (x, 0, z + 1.42), (1, 0.28, 1), vertices=4, radius1=0.115, depth=0.2))
        parts.append(box("guard", 0.62, 0.1, 0.09, (x, 0, z + 0.27), M_CAP, bevel=0.025))
        parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "grip", M_PLATE, (x, 0, z + 0.14), (0.05, 0.05, 0.1), vertices=16))
        parts.append(prim(bpy.ops.mesh.primitive_uv_sphere_add, "pommel", M_CAP, (x, 0, z + 0.04), (0.08,) * 3, segments=20, ring_count=10))
    elif kind == "wings":
        for sgn in (-1, 1):
            parts.append(prim(bpy.ops.mesh.primitive_uv_sphere_add, "wing", M_GOLD, (x + sgn * 0.3, 0, z + 0.55), (0.34, 0.05, 0.16),
                              (0, sgn * math.radians(-50), 0), segments=32, ring_count=16))
            parts.append(prim(bpy.ops.mesh.primitive_uv_sphere_add, "wing2", M_GOLD, (x + sgn * 0.24, 0.04, z + 0.36), (0.26, 0.04, 0.11),
                              (0, sgn * math.radians(-30), 0), segments=32, ring_count=16))
        parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "stand", M_GOLD, (x, 0, z + 0.06), (0.12, 0.12, 0.06), vertices=32))
        parts.append(prim(bpy.ops.mesh.primitive_uv_sphere_add, "orb", M_LIGHT, (x, 0, z + 0.3), (0.09,) * 3, segments=24, ring_count=12))
    elif kind == "statue":   # faceless robed figure, 1.5x the usual emblem size (it is the hero of its Short)
        g = 1.5
        parts.append(box("ped", 0.42 * g, 0.42 * g, 0.14 * g, (x, 0, z + 0.07 * g), M_STONE, bevel=0.02))
        parts.append(prim(bpy.ops.mesh.primitive_cone_add, "robe", M_GOLD, (x, 0, z + 0.48 * g), (1, 0.8, 1), vertices=40, radius1=0.2 * g, radius2=0.1 * g, depth=0.68 * g))
        parts.append(prim(bpy.ops.mesh.primitive_uv_sphere_add, "head", M_GOLD, (x, 0, z + 0.92 * g), (0.1 * g, 0.1 * g, 0.12 * g), segments=24, ring_count=12))
        for sgn in (-1, 1):
            parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "arm", M_GOLD, (x + sgn * 0.17 * g, 0, z + 0.52 * g), (0.035 * g, 0.035 * g, 0.2 * g), (0, -sgn * 0.12, 0), vertices=12))
    elif kind == "bed":
        parts.append(box("frame", 1.1, 0.5, 0.1, (x, 0, z + 0.25), M_PLATE, bevel=0.02))
        parts.append(box("mattress", 1.0, 0.44, 0.08, (x, 0, z + 0.33), M_STONE, bevel=0.03))
        parts.append(box("head", 0.08, 0.5, 0.36, (x - 0.53, 0, z + 0.36), M_PLATE, bevel=0.02))
        for dx in (-0.5, 0.5):
            for dy in (-0.21, 0.21):
                parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "leg", M_PLATE, (x + dx, dy, z + 0.1), (0.03, 0.03, 0.1), vertices=12))
    elif kind == "cube":
        o = box("cube", 0.62, 0.62, 0.62, (x, 0, z + 0.36), M_GOLD, bevel=0.03); parts.append(o)
        parts.append(prim(bpy.ops.mesh.primitive_torus_add, "halo", M_LIGHT, (x, 0, z + 0.95), (1, 1, 1), (0, 0, 0), major_radius=0.3, minor_radius=0.02))
    else:
        parts.append(prim(bpy.ops.mesh.primitive_cylinder_add, "medal", M_GOLD, (x, 0, z + 0.45), (0.38, 0.38, 0.05), (math.pi / 2, 0, 0), vertices=48))
    for o in parts:
        for p in o.data.polygons: p.use_smooth = True
    bpy.context.view_layer.update()
    collect(parts, root)
    return root


# ---- pillars ----------------------------------------------------------------------------------------------------
NUMS, ROOTS, PTOP = [], [], []   # PTOP: top of whatever stands on each cap
FLOOD = []        # (water object, rest z) per flood slot
for i, e in enumerate(ITEMS):
    x, h = PX[i], PH[i]
    if e.get("flood"):   # no pillar: a band of water across the row (rises at flood_t)
        PTOP.append(0.0); ROOTS.append(emblem("none", x, 0.0))
        bm = bmesh.new(); nx_, ny_ = 24, 120; x0_, x1_, y0_, y1_ = x - SPACING / 2 + 0.2, x + SPACING / 2 - 0.2, -60.0, 90.0
        g_ = [[bm.verts.new((x0_ + (x1_ - x0_) * a_ / nx_, y0_ + (y1_ - y0_) * b_ / ny_, 0.0)) for a_ in range(nx_ + 1)] for b_ in range(ny_ + 1)]
        for b_ in range(ny_):
            for a_ in range(nx_): bm.faces.new((g_[b_][a_], g_[b_][a_ + 1], g_[b_ + 1][a_ + 1], g_[b_ + 1][a_]))
        me_ = bpy.data.meshes.new("flood"); bm.to_mesh(me_); bm.free()
        for p_ in me_.polygons: p_.use_smooth = True
        wo = add(bpy.data.objects.new("flood", me_), M_SEA)
        FLOOD.append((wo, [(v.co.x, v.co.y) for v in me_.vertices]))
        continue
    mp, mt, mtx, mtx2 = tint_mats(e.get("tint", "gold"))
    if e.get("emit"):
        mp = mp.copy(); mp.name = "pillar_glow_%d" % i; bb = mp.node_tree.nodes["Principled BSDF"]
        bb.inputs["Emission Color"].default_value = srgb(e.get("emit_col", "#fff1c8")); bb.inputs["Emission Strength"].default_value = e["emit"]

    box("plinth", PW + 0.5, PW + 0.5, 0.26, (x, 0, 0.13), M_PLINTH, bevel=0.05)
    box("pillar", PW, PW, h, (x, 0, h / 2), mp, bevel=0.07, segs=4)
    box("cap", PW + 0.18, PW + 0.18, 0.16, (x, 0, h + 0.08), mt, bevel=0.04)
    box("band", PW + 0.06, PW + 0.06, 0.08, (x, 0, h - 0.18), mt, bevel=0.02)
    top = max(h, HMIN_LABEL)
    if e.get("compact"):   # a short pillar: only its number on the face
        t = text(e.get("display", str(e["value"])), e.get("num_size", 0.62), (x, FACE_Y - 0.02, h * 0.55 + 0.1), mtx, extrude=0.012, maxw=PW - 0.25)
        NUMS.append((t, e["value"], e.get("display", str(e["value"]))))
        if e.get("portrait"):
            PTOP.append(picture(e["portrait"], x, h + 0.16, mt)); ROOTS.append(emblem("none", x, h + 0.16))
        else:
            PTOP.append(h + 0.16); ROOTS.append(emblem(e.get("emblem", ""), x, h + 0.16))
        continue
    # name plate (navy) with gold name
    pz = top - 0.56
    box("plate", PW - 0.14, 0.05, 0.42, (x, FACE_Y - 0.03, pz), M_PLATE, bevel=0.02)
    text(e["name"], 0.27, (x, FACE_Y - 0.065, pz - 0.005), M_TXT_GOLD, extrude=0.006, maxw=PW - 0.36)
    nz = pz - 0.62
    disp = e.get("display", str(e["value"]))
    t = text(disp, 0.78, (x, FACE_Y - 0.02, nz), mtx, extrude=0.012, maxw=PW - 0.2)
    NUMS.append((t, e["value"], disp))
    text(e.get("unit", UNIT), 0.2, (x, FACE_Y - 0.015, nz - 0.47), mtx, extrude=0.006, maxw=PW - 0.3)
    text(e.get("sub", ""), 0.15, (x, FACE_Y - 0.015, nz - 0.74), mtx2, extrude=0.004, maxw=PW - 0.24)
    if e.get("sub2"):
        text(e["sub2"], 0.12, (x, FACE_Y - 0.015, nz - 0.93), mtx2, extrude=0.004, maxw=PW - 0.24)
    if e.get("portrait"):
        PTOP.append(picture(e["portrait"], x, h + 0.16, mt))
        ROOTS.append(emblem("none", x, h + 0.16))
    else:
        PTOP.append(h + 0.16)
        ROOTS.append(emblem(e.get("emblem", ""), x, h + 0.16))

# ruler ticks up the hero's face (something to read while the camera climbs it)
if D.get("ruler"):
    xr, hr, step = PX[HERO], PH[HERO], D["ruler"]
    k = 1
    while step * k * K < hr - 2.7:
        z = step * k * K
        box("tick", 0.5, 0.04, 0.06, (xr - PW / 2 + 0.3, FACE_Y - 0.01, z), M_CAP, bevel=0.012)
        text(D.get("ruler_fmt", "{}").format(step * k), 0.3, (xr - PW / 2 + 0.62, FACE_Y - 0.02, z), M_TXT_NAVY,
             extrude=0.008, align="LEFT")
        k += 1

# crown light on the last pillar
XL, HL = PX[HERO], PH[HERO]
crown = bpy.data.objects.new("crown", bpy.data.lights.new("crown", "POINT")); sc.collection.objects.link(crown)
HERO_PIC = bool(ITEMS[HERO].get("portrait"))
if HERO_PIC:   # light just behind the picture: the bloom rims its frame and the cap, and never washes out the face
    crown.location = (XL, 0.45, PTOP[HERO] + 0.2 + D.get("crown_dz", 0))
else:
    crown.location = (XL, -0.4 - D.get("crown_dz", 0) * 0.5, HL + 1.6 + D.get("crown_dz", 0))
crown.data.color = (1.0, 0.82, 0.5); crown.data.shadow_soft_size = 0.6
halo = prim(bpy.ops.mesh.primitive_torus_add, "crown_halo", M_LIGHT, (XL, 0, (PTOP[HERO] + 0.45) if HERO_PIC else HL + 1.55), (1, 1, 1), (0, 0, 0), major_radius=0.62, minor_radius=0.025)
if not D.get("hero_halo", True): halo.hide_render = True   # e.g. no halo over an idol (p001)
LL = D.get("level_line")
if LL:   # thin glowing gold line at the height of a value, drawn from pillar "from" toward pillar "to"
    M_LINE = mat("line", srgb("#ffd36b"), 0.3, 0.0, emit=srgb("#ffd36b"), estr=6.0, fog=False); M_LINE.shadow_method = "NONE"
    xa, xb = PX[LL["from"]], PX[LL["to"]]; LZ = LL["value"] * K
    LLINE = box("level_line", 1.0, 0.08, 0.08, (xa, 0.0, LZ), M_LINE)   # through the shafts: never drawn over a label
    LLINE.visible_shadow = False
    LDOT = prim(bpy.ops.mesh.primitive_uv_sphere_add, "level_dot", M_LINE, (xa, 0.0, LZ), (0.11,) * 3, segments=24, ring_count=12)

# ---- ground, dunes, mountains -----------------------------------------------------------------------------------
def terrain(name, x0, x1, y0, y1, nx, ny, fz, m):
    bm = bmesh.new(); grid = []
    for j in range(ny + 1):
        row = []
        for i in range(nx + 1):
            x = x0 + (x1 - x0) * i / nx; y = y0 + (y1 - y0) * j / ny
            row.append(bm.verts.new((x, y, fz(x, y))))
        grid.append(row)
    for j in range(ny):
        for i in range(nx):
            bm.faces.new((grid[j][i], grid[j][i + 1], grid[j + 1][i + 1], grid[j + 1][i]))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    for p in me.polygons: p.use_smooth = True
    return add(bpy.data.objects.new(name, me), m)


def smoothstep(a, b, x):
    t = min(1, max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t)


XMID = PX[-1] / 2
PHMAX = max(PH)


def dunes(x, y):
    lane = smoothstep(7, 30, y) + smoothstep(9, 30, -y) * 0.6
    n = noise.noise(Vector((x * 0.018, y * 0.022, 0.3))) * 0.6 + noise.noise(Vector((x * 0.05, y * 0.06, 1.7))) * 0.25
    ridge = 1 - abs(noise.noise(Vector((x * 0.012 + 3, y * 0.03, 5.1))))
    return lane * (3.5 + 6.5 * n + 5.0 * ridge ** 3) - 0.02


terrain("ground", XMID - 260, XMID + 260, -90, 170, 200, 130, dunes, M_SAND)


def mountains(x, y):
    n = noise.noise(Vector((x * 0.006, 0.4, 0.2))) * 0.5 + noise.noise(Vector((x * 0.017, 2.2, 0.2))) * 0.25
    ridge = 1 - abs(noise.noise(Vector((x * 0.009 + 11, 1.3, 4.0))))
    return max(0, (y - 230) / 70) ** 0.7 * (30 + 45 * n + 35 * ridge ** 2) - 2


terrain("mountains", XMID - 700, XMID + 700, 220, 320, 220, 12, mountains, M_DUNE)

# dust motes: tiny emissive specks drifting near the camera path
rng = random.Random(3)
MOTES = []
M_MOTE = mat("mote", (1, 0.9, 0.7, 1), 0.5, 0.0, emit=srgb("#ffe0a0"), estr=3.0)
M_MOTE.shadow_method = "NONE"   # Eevee: no specks of shadow on the pillars
for k in range(70):
    o = prim(bpy.ops.mesh.primitive_uv_sphere_add, "mote", M_MOTE, (0, 0, 0), (1, 1, 1), segments=16, ring_count=8, radius=rng.uniform(0.01, 0.022))
    for pg in o.data.polygons: pg.use_smooth = True
    o.visible_shadow = False
    MOTES.append((o, Vector((rng.uniform(-4, PX[-1] + 4), rng.uniform(-4.2, -1.4), rng.uniform(0.3, PHMAX + 2))),
                  Vector((rng.uniform(0.05, 0.25), rng.uniform(-0.02, 0.02), rng.uniform(-0.03, 0.08))), rng.uniform(0, 6.28)))

# ---- camera path ------------------------------------------------------------------------------------------------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.lens = 24; cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24 * 1.25
cam.data.clip_start, cam.data.clip_end = 0.1, 1500
cam.data.dof.use_dof = False


def label_z(i): return max(PH[i], HMIN_LABEL) - 1.05


def pose_track(i, dist=D.get("cam_dist", 5.4), yaw=22.0):
    """Camera pose looking at pillar i's label from front-left (pos, target)."""
    zl = label_z(i) + D.get("cam_lift", 0.0); y = math.radians(yaw)
    tgt = Vector((PX[i] + 0.55, FACE_Y, zl + 0.35))
    pos = Vector((PX[i] - dist * math.sin(y), FACE_Y - dist * math.cos(y), zl - 0.35))
    return pos, tgt


SHOTS = [(s_["t0"], [(k_[0], Vector(k_[1]), Vector(k_[2]), k_[3] if len(k_) > 3 else 24) for k_ in s_["keys"]]) for s_ in D.get("shots", [])]


def hermite_c(keys, t, idx):
    """Clamped Hermite through timeline keys (as tools/pillars/methuselah.py)."""
    ts = [k[0] for k in keys]
    if len(keys) == 1 or t <= ts[0]: return keys[0][idx]
    if t >= ts[-1]: return keys[-1][idx]
    j = max(i for i in range(len(ts) - 1) if ts[i] <= t)
    def sl(i):
        if i == 0: return (keys[1][idx] - keys[0][idx]) / (ts[1] - ts[0])
        if i == len(ts) - 1: return (keys[i][idx] - keys[i - 1][idx]) / (ts[i] - ts[i - 1])
        return (keys[i + 1][idx] - keys[i - 1][idx]) / (ts[i + 1] - ts[i - 1])
    h = ts[j + 1] - ts[j]; u = (t - ts[j]) / h
    h00, h10, h01, h11 = 2 * u ** 3 - 3 * u ** 2 + 1, u ** 3 - 2 * u ** 2 + u, -2 * u ** 3 + 3 * u ** 2, u ** 3 - u ** 2
    return keys[j][idx] * h00 + sl(j) * h * h10 + keys[j + 1][idx] * h01 + sl(j + 1) * h * h11


DT = D.get("dt", 1.0)        # spacing between pillar focus times
T0 = 0.6 * DT                 # focus time of pillar 0
DWELL = D.get("dwell", 0.0)   # 0..0.8: the glide slows to (1-DWELL) of its mean speed at each label
keys = []  # (t, pos, tgt)
p, tg = pose_track(0); keys.append((0.0, p - Vector((SPACING * 0.62, 0, 0)), tg - Vector((SPACING * 0.62, 0, 0))))
for i in range(N - 1):
    p, tg = pose_track(i); keys.append((T0 + DT * i, p, tg))
tn = T0 + DT * (N - 2)          # focus on the second-tallest
xl = PX[-1]
# finale: pull back to see the row, swoop to the hero's lower shaft, climb its ruler, find the top, face the label
F_WIDE, F_CLIMB, F_TOP, F_LABEL = tn + 1.8, tn + 3.2, tn + 4.9, tn + 6.2
if TIMELINE: F_WIDE = F_CLIMB = F_LABEL = 0.0; F_TOP = -1.0   # no finale, no tease
DUR = D["duration"] if isinstance(D.get("duration"), (int, float)) else round(F_LABEL + D.get("end_hold", 3.3), 2)
NF = int(round(DUR * FPS)); sc.frame_start, sc.frame_end = 1, NF
zc = max(0.3 * HL, 3.0)
FL = Vector((0, 0, D.get("finale_lift", 0.5 if HERO_PIC else 0.0)))   # keeps the hero's picture clear of the end caption
keys += [
    (F_WIDE, Vector((xl - 12.0, FACE_Y - 21.0 * SC, 8.5 * SC)), Vector((xl - 7.0, FACE_Y, 8.0 * SC))),   # pull back: the whole row
    (F_CLIMB, Vector((xl - 2.8, FACE_Y - 6.4, zc)), Vector((xl + 0.1, FACE_Y, zc + 1.6))),               # low on the hero shaft, ruler in view
    (F_TOP, Vector((xl - 2.7, FACE_Y - 6.6, HL - 4.6)) + FL, Vector((xl + 0.05, FACE_Y, HL + 0.4)) + FL),         # find the top
    (F_LABEL, Vector((xl - 2.0, FACE_Y - 6.0, HL - 1.5)) + FL, Vector((xl + 0.05, FACE_Y, HL - 0.6)) + FL),       # face the label
    (DUR + 0.3, Vector((xl - 1.0, FACE_Y - 5.5, HL - 1.05)) + FL, Vector((xl, FACE_Y, HL - 0.55)) + FL),          # slow push
]


def warp(t):
    """Slow the glide near each label (same path, same arrival times)."""
    if DWELL <= 0 or t <= T0 or t >= tn: return t
    u = (t - T0) / DT; k = math.floor(u); fr = u - k
    return T0 + DT * (k + fr - DWELL * math.sin(2 * math.pi * fr) / (2 * math.pi))


def hermite(keys, t, idx):
    ts = [k[0] for k in keys]
    if t <= ts[0]: return keys[0][idx]
    j = max(i for i in range(len(ts) - 1) if ts[i] <= t) if t < ts[-1] else len(ts) - 2
    def slope(i):
        if i == 0: return (keys[1][idx] - keys[0][idx]) / (ts[1] - ts[0])
        if i == len(ts) - 1: return (keys[i][idx] - keys[i - 1][idx]) / (ts[i] - ts[i - 1])
        return (keys[i + 1][idx] - keys[i - 1][idx]) / (ts[i + 1] - ts[i - 1])
    h = ts[j + 1] - ts[j]; u = min(1.0, (t - ts[j]) / h)
    h00, h10, h01, h11 = 2 * u ** 3 - 3 * u ** 2 + 1, u ** 3 - 2 * u ** 2 + u, -2 * u ** 3 + 3 * u ** 2, u ** 3 - u ** 2
    return keys[j][idx] * h00 + slope(j) * h * h10 + keys[j + 1][idx] * h01 + slope(j + 1) * h * h11


def cam_at(t):
    if TIMELINE:
        s0, ks = [s_ for s_ in SHOTS if s_[0] <= t + 1e-6][-1]
        cam.data.lens = hermite_c(ks, t - s0, 3)
        return hermite_c(ks, t - s0, 1), hermite_c(ks, t - s0, 2)
    tw = warp(t)
    pos, tgt = hermite(keys, tw, 1), hermite(keys, tw, 2)
    return pos, tgt


# keyframe camera (position + rotation) on every frame, so motion blur sees the true path
for f in range(1, NF + 2):
    t = (f - 1) / FPS
    pos, tgt = cam_at(t)
    cam.location = pos
    d = (tgt - pos).normalized()
    q = d.to_track_quat("-Z", "Y")
    cam.rotation_euler = q.to_euler("XYZ", cam.rotation_euler) if f > 1 else q.to_euler()
    cam.keyframe_insert("location", frame=f); cam.keyframe_insert("rotation_euler", frame=f)
    if TIMELINE: cam.data.keyframe_insert("lens", frame=f)
    for o, p0, v, ph in MOTES:
        o.location = p0 + v * t + Vector((0, 0, 0.06 * math.sin(t * 0.9 + ph)))
        o.keyframe_insert("location", frame=f)
    for k, r in enumerate(ROOTS):
        r.rotation_euler = (0, 0, 0.35 * math.sin(t * 0.55 + k) + (t * 0.25 if ITEMS[k].get("emblem") in ("globe", "star", "hourglass") else 0))
        r.keyframe_insert("rotation_euler", frame=f)
    kf = max(0.0, min(1.0, (t - (F_TOP - 1.0)) / 2.2))
    if TIMELINE:
        ct = D.get("crown_t"); kf = max(0.0, min(1.0, (t - ct[0]) / (ct[1] - ct[0]))) if ct else 0.0
    crown.data.energy = 30 + D.get("crown_energy", 2400) * kf * kf * (3 - 2 * kf)
    crown.data.keyframe_insert("energy", frame=f)
    halo.scale = (1 + 0.6 * kf,) * 3; halo.keyframe_insert("scale", frame=f)
    halo.rotation_euler = (0.25 * math.sin(t), 0.2 * math.cos(t * 0.7), t * 0.4); halo.keyframe_insert("rotation_euler", frame=f)
for act in [o.animation_data.action for o in bpy.data.objects if o.animation_data] + [crown.data.animation_data.action] + \
        ([cam.data.animation_data.action] if TIMELINE else []):
    for fc in act.fcurves:
        for kp in fc.keyframe_points: kp.interpolation = "LINEAR"


def set_numbers(t):
    """Every label shows its real number from the first frame (a count-up showed values such as Goliath "7" that read as
    measurements). Only the hero is a "???" tease until the camera finds its top (the chime), then its real number."""
    for i, (o, v, disp) in enumerate(NUMS):
        o.data.body = "???" if (i == N - 1 and t < F_TOP) else disp


def sm(a, b, t):
    x = min(1.0, max(0.0, (t - a) / max(1e-6, b - a))); return x * x * (3 - 2 * x)


def animate(t, full=True):
    """Timeline-mode extras, set directly before each render: the flood water and the level line."""
    if FLOOD:
        ft = D.get("flood_t", [0, 0.01]); z = -0.6 + 0.9 * sm(ft[0], ft[1], t)
        SEA_W.default_value = t * 0.3
        for wo, xy in FLOOD:
            wo.hide_render = z < -0.4
            if full:
                co = []
                for x_, y_ in xy: co += (x_, y_, z + 0.07 * (math.sin(1.6 * x_ + 0.9 * y_ - 3.0 * t) + 0.6 * math.sin(0.9 * x_ - 1.7 * y_ - 2.3 * t)))
                wo.data.vertices.foreach_set("co", co); wo.data.update()
    if LL:
        g = sm(LL["t0"], LL["t1"], t); fd = LL.get("fade"); g *= (1 - sm(fd[0], fd[1], t)) if fd else 1
        ln = abs(xb - xa) * sm(LL["t0"], LL["t1"], t); sgn = 1 if xb >= xa else -1
        LLINE.scale = (max(ln, 1e-3), 1, 1); LLINE.location.x = xa + sgn * ln / 2
        LDOT.location.x = xa + sgn * ln
        th = max(g, 1e-3); LLINE.scale = (max(ln, 1e-3), th, th); LDOT.scale = (0.11 * th,) * 3
        LLINE.hide_render = LDOT.hide_render = g <= 0.01


ANCH = {}
for k_, v_ in D.get("anchors", {}).items():
    if isinstance(v_, int): ANCH[k_] = (PX[v_], FACE_Y, PTOP[v_] if PTOP[v_] > 0 else 0.4)
    else: ANCH[k_] = tuple(v_)


# ---- render -----------------------------------------------------------------------------------------------------
os.makedirs(OUT, exist_ok=True)
f0 = int(opt["--from"] or 1); f1 = int(opt["--to"] or NF); st = int(opt["--step"])
if ANCH:   # screen points of 3D anchors on every frame, for the 2D labels
    from bpy_extras.object_utils import world_to_camera_view
    apath = os.path.join(OUT, "anchors.json"); anchors = {}
    for f in range(1, NF + 1):
        sc.frame_set(f)
        anchors[str(f)] = {k_: [round(v.x * W, 1), round((1 - v.y) * H, 1), round(v.z, 2)]
                           for k_, v in ((k_, world_to_camera_view(sc, cam, Vector(p_))) for k_, p_ in ANCH.items())}
    json.dump(anchors, open(apath, "w"))
t_start = time.time()
for f in ([int(x) for x in opt["--frames"].split(",")] if opt["--frames"] else range(f0, f1 + 1, st)):
    sc.frame_set(f); set_numbers((f - 1) / FPS)
    if TIMELINE: animate((f - 1) / FPS)
    sc.render.filepath = os.path.join(OUT, f"f_{f:04d}.jpg")
    bpy.ops.render.render(write_still=True)
    print(f"PILLARS frame {f}/{f1} {time.time() - t_start:.1f}s", flush=True)
json.dump({"frames": NF, "fps": FPS, "duration": DUR, "render_s": round(time.time() - t_start, 1),
           "finale": {"wide": F_WIDE, "climb": F_CLIMB, "top_found": F_TOP, "label": F_LABEL}},
          open(os.path.join(OUT, "render_info.json"), "w"), indent=1)
