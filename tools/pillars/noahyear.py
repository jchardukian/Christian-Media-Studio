"""3D "Noah was in the ark for over a year" Short renderer (Blender Eevee, headless, $0), for
episodes/pillars/p005_noah_year. The ark is the p003 model (tools/pillars/ark.py: 300 x 50 x 30 cubits at an 18-in
cubit, plank walls, ribs, three rub rails, a door in the side), here afloat on a code-drawn sea instead of the desert.

The scene follows Genesis 7-8 as a time-lapse (all drawn in code; illustration, not a reconstruction):
  storm and rain (7:11-12) -> calm sea, the waters "prevail" (7:24) -> the waters go down and the ark comes to rest on a
  mountain (8:3-5) -> the earth dries in the light of a new day (8:13-14) -> the door opens (8:16).
The day counter and the calendar are drawn in 2D by tools/pillars/noahyear_finish.py at the times in data.json.

usage: blender -b -P tools/pillars/noahyear.py -- DATA.json OUTDIR [--from F] [--to F] [--step N] [--frames 1,90]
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
CUB = D.get("cubit_in", 18) * 0.0254
L, BW, BH = 300 * CUB, 50 * CUB, 30 * CUB          # 137.16 x 22.86 x 13.72 m at 18 in
EV = D["events"]
DRAFT = 4.5                                        # how deep the hull sits in the water (m), illustration


def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


def smooth(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a))); return t * t * (3 - 2 * t)


def lerp(a, b, k): return tuple(x + (y - x) * k for x, y in zip(a, b))


# ---- render settings (as ark.py) -----------------------------------------------------------------------------------
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.resolution_percentage = int(float(opt["--scale"]) * 100)
sc.render.fps = FPS
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 92
ee = sc.eevee
ee.taa_render_samples = int(opt["--samples"])
ee.use_gtao, ee.gtao_distance, ee.gtao_factor = True, 3.0, 1.0
ee.use_bloom, ee.bloom_threshold, ee.bloom_intensity, ee.bloom_radius = True, 1.1, 0.05, 6.5
ee.use_ssr = True; ee.use_soft_shadows = True
ee.shadow_cascade_size = "2048"; ee.shadow_cube_size = "512"
ee.use_motion_blur = False
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"
sc.view_settings.exposure = D.get("exposure", 0.15)

# palette keyframes: 0 = storm, 1 = grey calm, 2 = dawn (8:13-14), blended by time in apply()
FOG_STORM, FOG_GREY, FOG_DAWN = srgb("#3c4656"), srgb("#7d8794"), srgb("#c99a86")
FOG_NODES = []
FOG_D, FOG_H = 0.0007, 320.0


def add_fog(m, dens=1.0):
    nt = m.node_tree; out = nt.nodes["Material Output"]; src = out.inputs["Surface"].links[0].from_socket
    cd = nt.nodes.new("ShaderNodeCameraData"); ge = nt.nodes.new("ShaderNodeNewGeometry")
    sp = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(ge.outputs["Position"], sp.inputs[0])
    m1 = nt.nodes.new("ShaderNodeMath"); m1.operation = "MULTIPLY"; m1.inputs[1].default_value = -FOG_D * dens
    nt.links.new(cd.outputs["View Distance"], m1.inputs[0])
    ex = nt.nodes.new("ShaderNodeMath"); ex.operation = "EXPONENT"; nt.links.new(m1.outputs[0], ex.inputs[0])
    inv = nt.nodes.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
    nt.links.new(ex.outputs[0], inv.inputs[1])
    hz = nt.nodes.new("ShaderNodeMapRange"); hz.inputs["From Min"].default_value = -80; hz.inputs["From Max"].default_value = FOG_H
    hz.inputs["To Min"].default_value = 1.0; hz.inputs["To Max"].default_value = 0.4
    nt.links.new(sp.outputs["Z"], hz.inputs["Value"])
    fac = nt.nodes.new("ShaderNodeMath"); fac.operation = "MULTIPLY"; fac.use_clamp = True
    nt.links.new(inv.outputs[0], fac.inputs[0]); nt.links.new(hz.outputs["Result"], fac.inputs[1])
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = FOG_STORM
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(fac.outputs[0], mx.inputs[0]); nt.links.new(src, mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])
    FOG_NODES.append(em)


def mat(name, color, rough=0.5, metal=0.0, emit=None, estr=0.0, noise_col=None, bump=0.0, nscale=6.0, fog=True, planks=None):
    """As ark.py mat(): principled + optional noise colour, plank bands and bump, + distance fog."""
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = color; b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = emit; b.inputs["Emission Strength"].default_value = estr
    tc = nt.nodes.new("ShaderNodeTexCoord")
    if noise_col or bump:
        nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = nscale; nz.inputs["Detail"].default_value = 8; nz.inputs["Roughness"].default_value = 0.6
        nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
        col_src = nz.outputs["Fac"]
        if planks:
            wv = nt.nodes.new("ShaderNodeTexWave"); wv.wave_type = "BANDS"; wv.bands_direction = planks
            wv.inputs["Scale"].default_value = nscale * 0.55; wv.inputs["Distortion"].default_value = 0.6
            wv.wave_profile = "SAW"
            nt.links.new(tc.outputs["Object"], wv.inputs["Vector"])
            mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (0.08, 0.08, 3.0)
            nt.links.new(tc.outputs["Object"], mp.inputs["Vector"]); nt.links.new(mp.outputs[0], nz.inputs["Vector"])
            mix = nt.nodes.new("ShaderNodeMath"); mix.operation = "MULTIPLY"
            nt.links.new(wv.outputs["Fac"], mix.inputs[0]); nt.links.new(nz.outputs["Fac"], mix.inputs[1])
            col_src = mix.outputs[0]
        if noise_col:
            ramp = nt.nodes.new("ShaderNodeValToRGB")
            ramp.color_ramp.elements[0].color = noise_col[0]; ramp.color_ramp.elements[1].color = noise_col[1]
            ramp.color_ramp.elements[0].position = 0.12 if planks else 0.35; ramp.color_ramp.elements[1].position = 0.6 if planks else 0.68
            nt.links.new(col_src, ramp.inputs["Fac"]); nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
        if bump:
            bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = 0.05
            nt.links.new(col_src, bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    if fog: add_fog(m)
    return m


M_HULL = mat("hull", srgb("#7a5232"), 0.72, 0.0, noise_col=(srgb("#55371f"), srgb("#9a6d44")), bump=0.25, nscale=1.6, planks="Z")
M_RIB = mat("rib", srgb("#3b2614"), 0.75, 0.0, noise_col=(srgb("#2e1d0f"), srgb("#4a3019")), bump=0.2, nscale=3)
M_ROOF = mat("roof", srgb("#8a6440"), 0.8, 0.0, noise_col=(srgb("#6a4a2c"), srgb("#a57c52")), bump=0.3, nscale=2.0, planks="X")
M_DECK = mat("deck", srgb("#b88a55"), 0.7, 0.0, noise_col=(srgb("#9c7243"), srgb("#cf9f68")), bump=0.2, nscale=2.0, planks="X")
M_DARK = mat("inside", srgb("#120b06"), 0.9, 0.0, fog=False)
M_GLOW = mat("glow", srgb("#ffcf8a"), 0.5, 0.0, emit=srgb("#ffc070"), estr=6.0, fog=False)


# rock that is dark and wet under water and dries to warm stone and green slopes (value node "dry": 0 wet -> 1 dry)
def rock_mat():
    m = mat("rock", srgb("#5b4a3c"), 0.9, 0.0, noise_col=(srgb("#4a3b2f"), srgb("#7a6650")), bump=0.6, nscale=0.05)
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    ramp_out = b.inputs["Base Color"].links[0].from_socket
    ge = nt.nodes.new("ShaderNodeNewGeometry"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(ge.outputs["Normal"], sp.inputs[0])
    gr = nt.nodes.new("ShaderNodeMapRange"); gr.inputs["From Min"].default_value = 0.75; gr.inputs["From Max"].default_value = 0.95
    nt.links.new(sp.outputs["Z"], gr.inputs["Value"])                               # flat ground -> green
    mxg = nt.nodes.new("ShaderNodeMix"); mxg.data_type = "RGBA"; nt.links.new(gr.outputs["Result"], mxg.inputs["Factor"])
    nt.links.new(ramp_out, mxg.inputs[6]); mxg.inputs[7].default_value = srgb("#5f6b37")
    dry = nt.nodes.new("ShaderNodeValue"); dry.name = "dry"; dry.outputs[0].default_value = 0.0
    gdry = nt.nodes.new("ShaderNodeMath"); gdry.operation = "MULTIPLY"
    nt.links.new(dry.outputs[0], gdry.inputs[0]); nt.links.new(gr.outputs["Result"], gdry.inputs[1])
    nt.links.new(gdry.outputs[0], mxg.inputs["Factor"])
    wet = nt.nodes.new("ShaderNodeMix"); wet.data_type = "RGBA"; wet.blend_type = "MULTIPLY"
    inv = nt.nodes.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
    nt.links.new(dry.outputs[0], inv.inputs[1]); nt.links.new(inv.outputs[0], wet.inputs["Factor"])
    nt.links.new(mxg.outputs[2], wet.inputs[6]); wet.inputs[7].default_value = srgb("#6a6a70")
    nt.links.new(wet.outputs[2], b.inputs["Base Color"])
    rr = nt.nodes.new("ShaderNodeMapRange"); rr.inputs["To Min"].default_value = 0.35; rr.inputs["To Max"].default_value = 0.92
    nt.links.new(dry.outputs[0], rr.inputs["Value"]); nt.links.new(rr.outputs["Result"], b.inputs["Roughness"])
    return m, dry


M_ROCK, DRY = rock_mat()

# sea: deep blue-green, glossy, a fine animated ripple bump (noise W = time) on top of the moving mesh waves
M_SEA = bpy.data.materials.new("sea"); M_SEA.use_nodes = True
_nt = M_SEA.node_tree; _b = _nt.nodes["Principled BSDF"]
_b.inputs["Base Color"].default_value = srgb("#123642"); _b.inputs["Roughness"].default_value = 0.22
_b.inputs["Specular IOR Level"].default_value = 0.6
_tc = _nt.nodes.new("ShaderNodeTexCoord"); _nz = _nt.nodes.new("ShaderNodeTexNoise"); _nz.noise_dimensions = "4D"
_nz.inputs["Scale"].default_value = 0.35; _nz.inputs["Detail"].default_value = 6; _nt.links.new(_tc.outputs["Object"], _nz.inputs["Vector"])
SEA_W = _nz.inputs["W"]
_bp = _nt.nodes.new("ShaderNodeBump"); _bp.inputs["Strength"].default_value = 0.35; _bp.inputs["Distance"].default_value = 0.3
_nt.links.new(_nz.outputs["Fac"], _bp.inputs["Height"]); _nt.links.new(_bp.outputs["Normal"], _b.inputs["Normal"])
_fr = _nt.nodes.new("ShaderNodeLayerWeight"); _fr.inputs["Blend"].default_value = 0.35
_cr = _nt.nodes.new("ShaderNodeValToRGB"); _cr.color_ramp.elements[0].color = srgb("#0d2a35"); _cr.color_ramp.elements[1].color = srgb("#3e6b78")
_nt.links.new(_fr.outputs["Facing"], _cr.inputs["Fac"]); _nt.links.new(_cr.outputs["Color"], _b.inputs["Base Color"])
SEA_BASE = _cr.color_ramp.elements
add_fog(M_SEA, 0.8)

# ---- world: sky gradient, colours blended per frame -------------------------------------------------------------
world = bpy.data.worlds.new("sky"); sc.world = world; world.use_nodes = True
wn = world.node_tree.nodes; wl = world.node_tree.links; bg = wn["Background"]
tc = wn.new("ShaderNodeTexCoord"); sep = wn.new("ShaderNodeSeparateXYZ"); wl.new(tc.outputs["Generated"], sep.inputs[0])
ramp = wn.new("ShaderNodeValToRGB"); SKY = ramp.color_ramp
SKY.elements[0].position = 0.0; SKY.elements[1].position = 0.55
SKY.elements.new(0.12)
mr = wn.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = -0.05; mr.inputs["From Max"].default_value = 1.0
wl.new(sep.outputs["Z"], mr.inputs["Value"]); wl.new(mr.outputs["Result"], ramp.inputs["Fac"])
cn = wn.new("ShaderNodeTexNoise"); cn.inputs["Scale"].default_value = 3.0; cn.inputs["Detail"].default_value = 8
cm = wn.new("ShaderNodeMapping"); cm.inputs["Scale"].default_value = (1.0, 1.0, 6.0)
wl.new(tc.outputs["Generated"], cm.inputs[0]); wl.new(cm.outputs[0], cn.inputs["Vector"])
CLOUD_OFF = cm.inputs["Location"]
crm = wn.new("ShaderNodeMapRange"); crm.inputs["From Min"].default_value = 0.42; crm.inputs["From Max"].default_value = 0.7
wl.new(cn.outputs["Fac"], crm.inputs["Value"])
cfm = wn.new("ShaderNodeMath"); cfm.operation = "MULTIPLY"; wl.new(crm.outputs["Result"], cfm.inputs[0])
CLOUD_AMT = cfm.inputs[1]
cloud = wn.new("ShaderNodeMix"); cloud.data_type = "RGBA"
wl.new(cfm.outputs[0], cloud.inputs["Factor"]); wl.new(ramp.outputs["Color"], cloud.inputs[6])
CLOUD_COL = cloud.inputs[7]
SUN_DIR = Vector((0.75, 0.62, 0.16)).normalized()          # a low morning sun for the dawn shots
dot = wn.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"; dot.inputs[1].default_value = SUN_DIR
wl.new(tc.outputs["Generated"], dot.inputs[0])
mx0 = wn.new("ShaderNodeMath"); mx0.operation = "MAXIMUM"; mx0.inputs[1].default_value = 0.0; wl.new(dot.outputs["Value"], mx0.inputs[0])
pw = wn.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 8.0; wl.new(mx0.outputs[0], pw.inputs[0])
gm = wn.new("ShaderNodeMath"); gm.operation = "MULTIPLY"; wl.new(pw.outputs[0], gm.inputs[0])
GLOW_AMT = gm.inputs[1]
glow = wn.new("ShaderNodeMix"); glow.data_type = "RGBA"; glow.blend_type = "ADD"
wl.new(gm.outputs[0], glow.inputs["Factor"]); wl.new(cloud.outputs[2], glow.inputs[6]); glow.inputs[7].default_value = srgb("#ffc77a")
wl.new(glow.outputs[2], bg.inputs["Color"]); SKY_STR = bg.inputs["Strength"]
SKY_KEYS = {  # (horizon, low, zenith, cloud colour, cloud amount, glow)
    "storm": ("#4a5363", "#2b323f", "#151a24", "#5a6372", 0.9, 0.0),
    "grey": ("#a3acb6", "#7a8591", "#46525f", "#b9c0c8", 0.6, 0.0),
    "dawn": ("#f2b27a", "#c98d78", "#3d5a86", "#ffd9b8", 0.45, 1.0),
}


def look_rot(direction): return direction.to_track_quat("-Z", "Y").to_euler()


sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sc.collection.objects.link(sun)
sun.data.angle = math.radians(2); sun.data.shadow_cascade_max_distance = 700; sun.data.shadow_cascade_count = 4
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "SUN")); sc.collection.objects.link(fill)
fill.data.color = (0.6, 0.68, 1.0); fill.rotation_euler = look_rot(-Vector((-0.3, -1, 0.9)).normalized()); fill.data.use_shadow = False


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


def grid(name, x0, x1, y0, y1, nx, ny, fz, m):
    xs = [x0 + (x1 - x0) * i / nx for i in range(nx + 1)]; ys = [y0 + (y1 - y0) * j / ny for j in range(ny + 1)]
    X = [x for y in ys for x in xs]; Y = [y for y in ys for x in xs]
    verts = [(x, y, fz(x, y) if fz else 0.0) for x, y in zip(X, Y)]
    faces = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    return add(bpy.data.objects.new(name, me), m), X, Y


# ---- the ark (the p003 model: tools/pillars/ark.py) -----------------------------------------------------------------
X0, X1 = -L / 2, L / 2; YN, YF = -BW / 2, BW / 2
_before = set(bpy.data.objects.keys())
T = 0.45
box("ark_bottom", L, BW, T, (0, 0, T / 2 + 0.03), M_HULL)
box("ark_far", L, T, BH - 0.9, (0, YF - T / 2, (BH - 0.9) / 2 + 0.03), M_HULL)
box("ark_near", L, T, BH - 0.9, (0, YN + T / 2, (BH - 0.9) / 2 + 0.03), M_HULL)
for xs in (X0 + T / 2, X1 - T / 2):
    box("ark_end", T, BW, BH - 0.9, (xs, 0, (BH - 0.9) / 2 + 0.03), M_HULL)
WALL_TOP = BH - 0.9 + 0.03
ang = math.atan2(0.9, BW / 2 + 0.8)
for s in (-1, 1):
    box("roof", L + 1.6, (BW / 2 + 0.8) / math.cos(ang), 0.35, (0, s * (BW / 4 + 0.4), WALL_TOP + 0.45), M_ROOF, rot=(s * ang, 0, 0))
DX = X0 + L * 0.62; DZ = 0.6                 # the door (Gen 6:16): ribs and the lowest rail leave its opening clear
for k in range(1, 30):
    x = X0 + k * L / 30
    for y in (YN - 0.12, YF + 0.12):
        if y < 0 and abs(x - DX) < 5.0: continue
        box("rib", 0.5, 0.35, BH - 1.0, (x, y, (BH - 1.0) / 2 + 0.03), M_RIB)
for z in [0.5 + (BH - 1.0) / 3, 0.5 + 2 * (BH - 1.0) / 3, WALL_TOP - 0.2]:
    for y in (YN - 0.25, YF + 0.25):
        if y < 0 and z < DZ + 7.6:
            for xa, xb in ((X0 - 0.25, DX - 4.4), (DX + 4.4, X1 + 0.25)):
                box("rail", xb - xa, 0.45, 0.45, ((xa + xb) / 2, y, z), M_RIB, bevel=0.08)
            continue
        box("rail", L + 0.5, 0.45, 0.45, (0, y, z), M_RIB, bevel=0.08)
    for x in (X0 - 0.25, X1 + 0.25):
        box("rail", 0.45, BW + 0.5, 0.45, (x, 0, z), M_RIB, bevel=0.08)
# the door in the side (Gen 6:16): a dark, warm-lit opening behind a door that swings down as a ramp at "door"
box("door_frame_l", 0.6, 0.7, 7.4, (DX - 4.1, YN - 0.35, DZ + 3.7), M_RIB)
box("door_frame_r", 0.6, 0.7, 7.4, (DX + 4.1, YN - 0.35, DZ + 3.7), M_RIB)
box("door_frame_t", 8.8, 0.7, 0.6, (DX, YN - 0.35, DZ + 7.1), M_RIB)
box("door_hole", 7.6, 0.1, 6.6, (DX, YN - 0.08, DZ + 3.3), M_DARK)
box("door_glow", 6.2, 0.1, 5.4, (DX, YN - 0.16, DZ + 2.9), M_GLOW)       # warm lamplight inside the opening
HINGE = bpy.data.objects.new("hinge", None); sc.collection.objects.link(HINGE); HINGE.location = (DX, YN - 0.55, DZ)
door = box("door", 7.6, 0.5, 6.6, (0, 0, 3.3), M_DECK); door.parent = HINGE
for k in range(5):
    box("door_slat", 7.2, 0.25, 0.25, (0, -0.35, 0.8 + k * 1.25), M_RIB).parent = HINGE
M_P = [mat("robe%d" % i, srgb(c), 0.85, 0.0) for i, c in enumerate(("#6b4a35", "#8a6a4a", "#5a3d2b", "#7a3f2a", "#9a7a55", "#4f3a2c", "#7d5a3c", "#6a5040"))]
PEOPLE = []
for i in range(8):
    hgt = 1.8 * (1.0 if i % 2 == 0 else 0.93)
    rb = bpy.data.meshes.new("robe"); bm = bmesh.new()
    bmesh.ops.create_cone(bm, cap_ends=True, segments=14, radius1=0.34, radius2=0.17, depth=hgt * 0.78)
    bm.to_mesh(rb); bm.free()
    o = add(bpy.data.objects.new("person", rb), M_P[i]); o.location = (0, 0, -100)
    hm = bpy.data.meshes.new("head"); bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=12, v_segments=8, radius=0.13)
    bm.to_mesh(hm); bm.free(); hd = add(bpy.data.objects.new("head", hm), M_P[i]); hd.parent = o; hd.location = (0, 0, hgt * 0.47)
    o["h"] = hgt; PEOPLE.append(o)
ARK = bpy.data.objects.new("ARK", None); sc.collection.objects.link(ARK)
for _n in set(bpy.data.objects.keys()) - _before:
    _o = bpy.data.objects[_n]
    if _o is not ARK and _o.parent is None: _o.parent = ARK

# ---- terrain: a mountain range under the sea; the ark's resting place is a broad saddle at REST_Z -----------------
REST_Z = D.get("rest_z", -38.0)      # ground level under the ark when it rests (sea level at the start = 0)


def land(x, y):
    r = math.hypot(x / 1.4, y)
    saddle = REST_Z - 0.0006 * r * r                                             # a gentle dome under the ark
    n = noise.noise(Vector((x * 0.004, y * 0.004, 0.7))) * 26 + noise.noise(Vector((x * 0.013, y * 0.013, 2.1))) * 7
    ridge = (1 - abs(noise.noise(Vector((x * 0.0021 + 5, y * 0.0026, 9.3))))) ** 3
    far = REST_Z - 45 + ridge * 75 + n                                             # ridges and valleys around the saddle
    big = smooth(500, 1200, r) * (25 + 30 * ridge)                                 # higher ranges far off
    k = smooth(70, 200, r)
    z = saddle * (1 - k) + (far + big) * k
    if r < 70: z = REST_Z - 0.3 + 0.25 * noise.noise(Vector((x * 0.05, y * 0.05, 4)))
    elif r < 95: z = min(z, REST_Z - 0.3 - 0.02 * (r - 70) ** 1.5)
    top = -6.0 - 2 * abs(noise.noise(Vector((x * 0.01, y * 0.01, 7))))             # everything is under the sea at first:
    a = (top - z) / 8.0                                                            # soft min(z, top)
    return z if a > 30 else top - 8.0 * math.log1p(math.exp(a))


TERR, _, _ = grid("land", -1500, 1500, -1400, 1700, 300, 300, land, M_ROCK)

# ---- sea: a moving wave mesh near the ark (numpy per frame), a flat far sea to the horizon --------------------------
SEA, SX, SY = grid("sea", -420, 420, -420, 420, 210, 210, None, M_SEA)
FAR = grid("farsea", -6000, 6000, -6000, 6000, 1, 1, None, M_SEA)[0]
_sx, _sy = SX, SY
WAVES = [(0.045, 0.9, (1.0, 0.25), 1.0), (0.07, 1.25, (0.4, 1.0), 0.6), (0.12, 1.7, (-0.7, 0.8), 0.35), (0.21, 2.3, (0.9, -0.5), 0.2)]


_WN = [(k * dx / math.hypot(dx, dy), k * dy / math.hypot(dx, dy), w, a) for k, w, (dx, dy), a in WAVES]


def sea_z(x, y, t, amp):
    s_ = math.sin
    return amp * sum(a * s_(kx * x + ky * y - w * t) for kx, ky, w, a in _WN)


# ---- label anchors (world points) -------------------------------------------------------------------------------
ANCH = {"ark": (0, 0, BH + 6), "door": (DX, YN - 1.0, DZ + 8.5)}

# ---- camera (as ark.py: shots of Hermite keys (pos, target, lens); positions relative to the ark if "rel") -----------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24 * 1.25
cam.data.clip_start, cam.data.clip_end = 0.5, 9000
SHOTS = [(s["t0"], [(k[0], Vector(k[1]), Vector(k[2]), k[3] if len(k) > 3 else 24) for k in s["keys"]]) for s in D["shots"]]


def hermite(keys, t, idx):
    ts = [k[0] for k in keys]
    if len(keys) == 1 or t <= ts[0]: return keys[0][idx]
    if t >= ts[-1]: return keys[-1][idx]
    j = max(i for i in range(len(ts) - 1) if ts[i] <= t)
    def slope2(i):
        if i == 0: return (keys[1][idx] - keys[0][idx]) / (ts[1] - ts[0])
        if i == len(ts) - 1: return (keys[i][idx] - keys[i - 1][idx]) / (ts[i] - ts[i - 1])
        return (keys[i + 1][idx] - keys[i - 1][idx]) / (ts[i + 1] - ts[i - 1])
    h = ts[j + 1] - ts[j]; u = (t - ts[j]) / h
    h00, h10, h01, h11 = 2 * u ** 3 - 3 * u ** 2 + 1, u ** 3 - 2 * u ** 2 + u, -2 * u ** 3 + 3 * u ** 2, u ** 3 - u ** 2
    return keys[j][idx] * h00 + slope2(j) * h * h10 + keys[j + 1][idx] * h01 + slope2(j + 1) * h * h11


def cam_at(t):
    s0, keys = [s for s in SHOTS if s[0] <= t + 1e-6][-1]
    return hermite(keys, t - s0, 1), hermite(keys, t - s0, 2), hermite(keys, t - s0, 3)


def water_level(t):
    return (REST_Z - 30.0) * smooth(EV["recede0"], EV["recede1"], t)               # 0 -> 30 m below the saddle


def apply(t, full=True):
    # weather: storm -> grey calm -> dawn
    k1 = smooth(EV["calm0"], EV["calm1"], t); k2 = smooth(EV["dawn0"], EV["dawn1"], t)
    pal = lambda key, i: srgb(SKY_KEYS[key][i])
    hor = lerp(lerp(pal("storm", 0), pal("grey", 0), k1), pal("dawn", 0), k2)
    low = lerp(lerp(pal("storm", 1), pal("grey", 1), k1), pal("dawn", 1), k2)
    zen = lerp(lerp(pal("storm", 2), pal("grey", 2), k1), pal("dawn", 2), k2)
    els = sorted(SKY.elements, key=lambda e: e.position)
    els[0].color, els[1].color, els[2].color = hor, low, zen
    CLOUD_COL.default_value = lerp(lerp(pal("storm", 3), pal("grey", 3), k1), pal("dawn", 3), k2)
    CLOUD_AMT.default_value = 0.9 + (0.6 - 0.9) * k1 + (0.45 - 0.6) * k2
    GLOW_AMT.default_value = 1.6 * k2
    CLOUD_OFF.default_value = (0.004 * t, 0.002 * t, 0.0)
    flash = sum(max(0.0, 1 - abs(t - f) / 0.09) for f in D.get("flashes", []))
    SKY_STR.default_value = 1.0 + 3.0 * flash
    fogc = lerp(lerp(FOG_STORM, FOG_GREY, k1), FOG_DAWN, k2)
    for em in FOG_NODES: em.inputs["Color"].default_value = fogc
    hi = Vector((-0.35, 0.25, 0.9)).normalized()                                  # overcast: light from high up (no glare)
    sun.rotation_euler = look_rot(-(hi.lerp(SUN_DIR, k2)).normalized())
    sun.data.energy = 0.6 + 1.2 * k1 + 3.4 * k2 + 6 * flash
    sun.data.color = lerp(lerp((0.75, 0.82, 1.0), (0.9, 0.92, 1.0), k1), (1.0, 0.8, 0.58), k2)
    fill.data.energy = 0.5 + 0.3 * k1
    # sea: wave height storm -> calm; level drops after "recede0"
    amp = 1.7 + (0.35 - 1.7) * k1
    wz = water_level(t)
    if full:
        co = []
        for x, y in zip(_sx, _sy): co += (x, y, sea_z(x, y, t, amp) + wz)
        SEA.data.vertices.foreach_set("co", co); SEA.data.update()
    FAR.location.z = wz; SEA_W.default_value = t * 0.25
    # the ark rides the waves (heave, roll, pitch); once the water has dropped to the saddle it rests there
    heave = sea_z(0.0, 0.0, t, amp * 0.55)
    rz = max(wz + heave - DRAFT, REST_Z - 0.4)
    resting = wz + heave - DRAFT <= REST_Z - 0.4
    ARK.location = (0, 0, rz)
    roll = 0.0 if resting else amp * 0.018 * math.sin(0.83 * t + 0.4)
    pitch = 0.0 if resting else amp * 0.006 * math.sin(0.61 * t + 1.3)
    ARK.rotation_euler = (roll, pitch, 0)
    # the ground dries after the waters are gone (8:13-14)
    DRY.outputs[0].default_value = smooth(EV["dry0"], EV["dry1"], t)
    HINGE.rotation_euler = (-math.radians(94) * smooth(EV["door"], EV["door"] + 1.6, t), 0, 0)
    for i, o in enumerate(PEOPLE):     # walk out in pairs, about 1.15 m/s, from inside the door down the ramp and away
        u = t - (EV["walk"] + 0.45 * i)
        for c in [o] + list(o.children): c.hide_render = u < 0
        if u < 0: o.location = (0, 0, -100); continue
        d = 1.15 * u; y = YN + 1.5 - d
        zf = DZ * max(0.0, min(1.0, (y - (YN - 7.1)) / 6.55))                    # feet: door sill -> ramp -> ground
        side = (i % 2 - 0.5) * 1.1
        o.location = (DX + side + side * 1.5 * smooth(8, 14, d), y, zf + o["h"] * 0.39)
    pos, tgt, lens = cam_at(t)
    if D["shots_rel"]:
        pos = pos + Vector((0, 0, rz)); tgt = tgt + Vector((0, 0, rz))
    for f in D.get("flashes", []):
        if f <= t < f + 0.4:
            a = (1 - (t - f) / 0.4) * 0.25; pos = pos + Vector((0, 0, a * math.sin(t * 80)))
    cam.location = pos; cam.rotation_euler = (tgt - pos).normalized().to_track_quat("-Z", "Y").to_euler(); cam.data.lens = lens


# ---- render ---------------------------------------------------------------------------------------------------------
os.makedirs(OUT, exist_ok=True)
f0 = int(opt["--from"] or 1); f1 = int(opt["--to"] or NF); st = int(opt["--step"])
frames = [int(x) for x in opt["--frames"].split(",")] if opt["--frames"] else list(range(f0, f1 + 1, st))
apath = os.path.join(OUT, "anchors.json")
anchors = json.load(open(apath)) if os.path.exists(apath) else {}
for f in range(1, NF + 1):
    apply((f - 1) / FPS, full=False); bpy.context.view_layer.update()
    row = {}
    for k, p in ANCH.items():
        wp = ARK.matrix_world @ Vector(p)
        v = world_to_camera_view(sc, cam, wp); row[k] = [round(v.x * W, 1), round((1 - v.y) * H, 1), round(v.z, 2)]
    anchors[str(f)] = row
json.dump(anchors, open(apath, "w"))
t_start = time.time()
for f in frames:
    apply((f - 1) / FPS); sc.frame_set(f); apply((f - 1) / FPS)
    sc.render.filepath = os.path.join(OUT, f"f_{f:04d}.jpg")
    bpy.ops.render.render(write_still=True)
    print(f"NOAH frame {f}/{NF} {time.time() - t_start:.1f}s", flush=True)
json.dump({"frames": NF, "fps": FPS, "duration": DUR, "render_s": round(time.time() - t_start, 1)},
          open(os.path.join(OUT, "render_info.json"), "w"), indent=1)
