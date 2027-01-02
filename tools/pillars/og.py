"""3D "King Og's bed to scale" Short renderer (Blender Eevee, headless, $0), for episodes/pillars/p004_og. Built on
tools/pillars/ark.py (materials, Hermite camera shots, anchors.json for the 2D labels drawn by ark_finish.py), with a
night look instead of the ark's hazy dusk: a moonlit stone bedchamber (cool moonlight through a window behind the
headboard, warm oil lamps, light haze so the moonbeam reads), so the bed reads as a clear silhouette.

Everything is at true size (1 Blender unit = 1 m):
  Og's iron bedstead   9 x 4 cubits (Deut 3:11) at data.json "cubit_in" (18 in) = 4.115 x 1.829 m (13.5 x 6 ft)
  king-size bed        76 x 80 in (1.930 x 2.032 m), US standard king
  two lying figures    6 ft (1.829 m) each, head to toe
  tallest man recorded 8 ft 11.1 in (2.72 m), Robert Wadlow (Guinness World Records)
The bedstead's look (posts, bars, mattress, blanket) is illustration: the text gives only its size and "iron".

usage: blender -b -P tools/pillars/og.py -- DATA.json OUTDIR [--from F] [--to F] [--step N] [--frames 1,90]
       [--scale 0.5] [--samples 8] [--novol]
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
NOVOL = "--novol" in argv
D = json.load(open(DATA))
W, H, FPS, DUR = D.get("w", 1080), D.get("h", 1920), D.get("fps", 30), D["duration"]
NF = int(round(DUR * FPS))
FT, IN = 0.3048, 0.0254
CUB = D.get("cubit_in", 18) * IN
L, BW = 9 * CUB, 4 * CUB                    # 4.1148 x 1.8288 m at 18 in
EV = D["events"]


def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


def smooth(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a))); return t * t * (3 - 2 * t)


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
ee.use_gtao, ee.gtao_distance, ee.gtao_factor = True, 1.2, 1.0
ee.use_bloom, ee.bloom_threshold, ee.bloom_intensity, ee.bloom_radius = True, 0.9, 0.06, 5.0
ee.use_ssr = True; ee.use_soft_shadows = True
ee.shadow_cube_size = "1024"; ee.shadow_cascade_size = "2048"
ee.use_motion_blur = False
ee.volumetric_start, ee.volumetric_end = 0.5, 30.0
ee.volumetric_tile_size = "8"; ee.volumetric_samples = 48
ee.use_volumetric_lights = True; ee.use_volumetric_shadows = True; ee.volumetric_shadow_samples = 24
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"
sc.view_settings.exposure = D.get("exposure", 0.6)
if "--lite" in argv:   # faster test: smaller shadow maps, fewer volume samples
    ee.shadow_cube_size = "512"; ee.shadow_cascade_size = "1024"; ee.volumetric_samples = 32; ee.volumetric_shadow_samples = 16


# ---- materials ----------------------------------------------------------------------------------------------------
def principled(name, color, rough=0.5, metal=0.0, emit=None, estr=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = color; b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = emit; b.inputs["Emission Strength"].default_value = estr
    return m


def noisy(name, c0, c1, rough=0.6, metal=0.0, nscale=4.0, bump=0.2, stretch=(1, 1, 1)):
    m = principled(name, c0, rough, metal); nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = stretch
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = nscale; nz.inputs["Detail"].default_value = 8
    nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], nz.inputs["Vector"])
    rp = nt.nodes.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].color = c0; rp.color_ramp.elements[1].color = c1
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = 0.35, 0.68
    nt.links.new(nz.outputs["Fac"], rp.inputs["Fac"]); nt.links.new(rp.outputs["Color"], b.inputs["Base Color"])
    if bump:
        bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = 0.01
        nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m


def stone(name, c1, c2, mortar, scale, size=(1.0, 1.0), rough=0.88, bump=0.6, axes="XZ"):
    """Stone blocks: a brick texture on object coordinates (axes picks the plane), mottled with noise."""
    m = principled(name, c1, rough); nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); sp = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(tc.outputs["Object"], sp.inputs[0])
    cb = nt.nodes.new("ShaderNodeCombineXYZ")
    nt.links.new(sp.outputs[axes[0]], cb.inputs[0]); nt.links.new(sp.outputs[axes[1]], cb.inputs[1])
    br = nt.nodes.new("ShaderNodeTexBrick"); br.offset = 0.5
    br.inputs["Color1"].default_value = c1; br.inputs["Color2"].default_value = c2; br.inputs["Mortar"].default_value = mortar
    br.inputs["Scale"].default_value = scale; br.inputs["Mortar Size"].default_value = 0.012; br.inputs["Mortar Smooth"].default_value = 0.3
    br.inputs["Brick Width"].default_value = size[0]; br.inputs["Row Height"].default_value = size[1]; br.inputs["Bias"].default_value = 0.0
    nt.links.new(cb.outputs[0], br.inputs["Vector"])
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 9.0; nz.inputs["Detail"].default_value = 10
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    mx = nt.nodes.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs["Factor"].default_value = 0.45
    nt.links.new(br.outputs["Color"], mx.inputs[6]); nt.links.new(nz.outputs["Color"], mx.inputs[7])
    nt.links.new(mx.outputs[2], b.inputs["Base Color"])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = 0.02
    hm = nt.nodes.new("ShaderNodeMath"); hm.operation = "ADD"
    nt.links.new(br.outputs["Fac"], hm.inputs[0]); nt.links.new(nz.outputs["Fac"], hm.inputs[1])
    nt.links.new(hm.outputs[0], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    return m


M_WALL = stone("wall", srgb("#8a7457"), srgb("#76614a"), srgb("#3a3026"), 1.0, (0.9, 0.42))
M_WALLY = stone("wally", srgb("#8a7457"), srgb("#76614a"), srgb("#3a3026"), 1.0, (0.9, 0.42), axes="YZ")
M_FLOOR = stone("floor", srgb("#5d4a38"), srgb("#4c3c2e"), srgb("#231b14"), 0.9, (1.2, 0.8), bump=0.35, axes="XY")
M_IRON = noisy("iron", srgb("#2a2826"), srgb("#3b3530"), 0.42, 0.85, nscale=18, bump=0.15)
M_LINEN = noisy("linen", srgb("#cdb895"), srgb("#dfcfae"), 0.9, 0.0, nscale=30, bump=0.08)
M_WOOL = noisy("wool", srgb("#5e1d1a"), srgb("#7a2a22"), 0.95, 0.0, nscale=40, bump=0.15, stretch=(1, 6, 1))
M_WOOD = noisy("wood", srgb("#3d2716"), srgb("#5a3a20"), 0.7, 0.0, nscale=3, bump=0.2, stretch=(1, 1, 8))
M_CLAY = noisy("clay", srgb("#8a4f2c"), srgb("#a8673d"), 0.8, 0.0, nscale=12, bump=0.1)
M_FLAME = principled("flame", srgb("#ffb24a"), 0.5, 0.0, emit=srgb("#ffa63d"), estr=60.0)
M_GOLDLINE = principled("goldline", srgb("#f6cf6a"), 0.3, 0.0, emit=srgb("#ffd36b"), estr=6.0)
M_KMAT = noisy("kmat", srgb("#e9e9ec"), srgb("#f4f4f6"), 0.85, 0.0, nscale=20, bump=0.05)
M_KFRAME = principled("kframe", srgb("#5b6170"), 0.7, 0.0)
M_FIG = principled("fig", srgb("#a9bad3"), 0.55, 0.0)
M_FIGW = principled("figw", srgb("#c8d3e4"), 0.5, 0.0)
M_FIG2 = principled("fig2", srgb("#7f95b8"), 0.55, 0.0)
M_HILL = principled("hill", srgb("#0b1222"), 0.95, 0.0)
M_CEIL = noisy("ceil", srgb("#2a1c12"), srgb("#3b2818"), 0.8, 0.0, nscale=2, bump=0.1, stretch=(1, 8, 1))
M_CEIL.use_backface_culling = True                 # invisible from above (high shots look through it), still casts shadow

# ---- world: night sky, stars, a low moon in the window --------------------------------------------------------------
MOON_SKY = Vector((-1.0, 0.03, 0.05)).normalized()
world = bpy.data.worlds.new("night"); sc.world = world; world.use_nodes = True
wn = world.node_tree.nodes; wl = world.node_tree.links; bg = wn["Background"]
tc = wn.new("ShaderNodeTexCoord"); sep = wn.new("ShaderNodeSeparateXYZ"); wl.new(tc.outputs["Generated"], sep.inputs[0])
ramp = wn.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
cr.elements[0].position, cr.elements[0].color = 0.0, srgb("#0e1b42")
cr.elements[1].position, cr.elements[1].color = 0.5, srgb("#03060e")
e = cr.elements.new(0.08); e.color = srgb("#0a1433")
wl.new(sep.outputs["Z"], ramp.inputs["Fac"])
dot = wn.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"; dot.inputs[1].default_value = MOON_SKY
wl.new(tc.outputs["Generated"], dot.inputs[0])
mx0 = wn.new("ShaderNodeMath"); mx0.operation = "MAXIMUM"; mx0.inputs[1].default_value = 0.0; wl.new(dot.outputs["Value"], mx0.inputs[0])
halo = wn.new("ShaderNodeMath"); halo.operation = "POWER"; halo.inputs[1].default_value = 120.0; wl.new(mx0.outputs[0], halo.inputs[0])
hm = wn.new("ShaderNodeMath"); hm.operation = "MULTIPLY"; hm.inputs[1].default_value = 0.9; wl.new(halo.outputs[0], hm.inputs[0])
g1 = wn.new("ShaderNodeMix"); g1.data_type = "RGBA"; g1.blend_type = "ADD"
wl.new(hm.outputs[0], g1.inputs["Factor"]); wl.new(ramp.outputs["Color"], g1.inputs[6]); g1.inputs[7].default_value = srgb("#3a5590")
disk = wn.new("ShaderNodeMath"); disk.operation = "GREATER_THAN"; disk.inputs[1].default_value = 0.99992; wl.new(mx0.outputs[0], disk.inputs[0])
dm = wn.new("ShaderNodeMath"); dm.operation = "MULTIPLY"; dm.inputs[1].default_value = 14.0; wl.new(disk.outputs[0], dm.inputs[0])
g2 = wn.new("ShaderNodeMix"); g2.data_type = "RGBA"; g2.blend_type = "ADD"
wl.new(dm.outputs[0], g2.inputs["Factor"]); wl.new(g1.outputs[2], g2.inputs[6]); g2.inputs[7].default_value = srgb("#eef3ff")
st = wn.new("ShaderNodeTexVoronoi"); st.inputs["Scale"].default_value = 260.0; st.feature = "F1"
wl.new(tc.outputs["Generated"], st.inputs["Vector"])
sm = wn.new("ShaderNodeMapRange"); sm.inputs["From Min"].default_value = 0.06; sm.inputs["From Max"].default_value = 0.0
sm.inputs["To Min"].default_value = 0.0; sm.inputs["To Max"].default_value = 3.0; wl.new(st.outputs["Distance"], sm.inputs["Value"])
sz = wn.new("ShaderNodeMath"); sz.operation = "MULTIPLY"; wl.new(sm.outputs["Result"], sz.inputs[0])
ab = wn.new("ShaderNodeMapRange"); ab.inputs["From Min"].default_value = 0.02; ab.inputs["From Max"].default_value = 0.2
wl.new(sep.outputs["Z"], ab.inputs["Value"]); wl.new(ab.outputs["Result"], sz.inputs[1])
g3 = wn.new("ShaderNodeMix"); g3.data_type = "RGBA"; g3.blend_type = "ADD"
wl.new(sz.outputs[0], g3.inputs["Factor"]); wl.new(g2.outputs[2], g3.inputs[6]); g3.inputs[7].default_value = srgb("#cfd8ff")
lp = wn.new("ShaderNodeLightPath"); wsw = wn.new("ShaderNodeMix"); wsw.data_type = "RGBA"
wl.new(lp.outputs["Is Camera Ray"], wsw.inputs["Factor"]); wsw.inputs[6].default_value = srgb("#0a1024")
wl.new(g3.outputs[2], wsw.inputs[7])
wl.new(wsw.outputs[2], bg.inputs["Color"]); bg.inputs["Strength"].default_value = 1.0
def look_rot(direction): return direction.to_track_quat("-Z", "Y").to_euler()


# moonlight through the window behind the headboard (cool), lamps (warm)
MOON_DIR = Vector((-1.0, 0.22, 0.68)).normalized()
moon = bpy.data.objects.new("moon", bpy.data.lights.new("moon", "SUN")); sc.collection.objects.link(moon)
moon.data.energy, moon.data.color, moon.data.angle = D.get("moon_energy", 5.0), (0.62, 0.74, 1.0), math.radians(1.5)
moon.rotation_euler = look_rot(-MOON_DIR); moon.data.shadow_cascade_max_distance = 40; moon.data.shadow_cascade_count = 4
moon.data.volume_factor = D.get("moon_vol", 2.5)
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "SUN")); sc.collection.objects.link(fill)
fill.data.energy, fill.data.color = 0.06, (0.5, 0.6, 1.0); fill.data.use_shadow = False; fill.data.volume_factor = 0.0
fill.rotation_euler = look_rot(-Vector((0.6, -0.5, 0.8)).normalized())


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


def group(name, before):
    g = bpy.data.objects.new(name, None); sc.collection.objects.link(g)
    for o in set(bpy.data.objects) - before:
        if o is not g and o.parent is None: o.parent = g
    return g


# ---- the room: stone floor, back wall with a window (behind the headboard), right wall, beamed ceiling -------------
WX = -L / 2 - 0.35                  # inner face of the back wall
RY = 3.3                            # inner face of the right wall
CZ = 4.2                            # ceiling height
box("floor", 16, 14, 0.2, (2.5, -1.5, -0.1), M_FLOOR)
WIN_Y0, WIN_Y1, WIN_Z0, WIN_Z1 = -0.75, 0.75, 1.55, 3.35
T_ = 0.6
xw = WX - T_ / 2
box("wall_l", T_, 5.5, CZ, (xw, WIN_Y0 - 2.75, CZ / 2), M_WALLY)
box("wall_r", T_, RY - WIN_Y1 + T_, CZ, (xw, (WIN_Y1 + RY + T_) / 2, CZ / 2), M_WALLY)
box("wall_lo", T_, WIN_Y1 - WIN_Y0, WIN_Z0, (xw, 0, WIN_Z0 / 2), M_WALLY)
box("wall_hi", T_, WIN_Y1 - WIN_Y0, CZ - WIN_Z1, (xw, 0, (CZ + WIN_Z1) / 2), M_WALLY)
box("sill", T_ + 0.12, WIN_Y1 - WIN_Y0 + 0.3, 0.1, (xw + 0.04, 0, WIN_Z0 - 0.04), M_WALLY, bevel=0.02)
box("lintel", T_ + 0.12, WIN_Y1 - WIN_Y0 + 0.5, 0.26, (xw + 0.04, 0, WIN_Z1 + 0.13), M_WOOD, bevel=0.02)
box("wall_side", 12, T_, CZ, (WX + 6, RY + T_ / 2, CZ / 2), M_WALL)
cz = box("ceiling", 12, 12, 0.15, (WX + 6, RY - 6, CZ + 0.075), M_CEIL)
for k in range(9):
    box("beam", 0.22, 12, 0.26, (WX + 0.8 + k * 1.25, RY - 6, CZ - 0.13), M_CEIL)
# wall niche lamp on the right wall, two lampstands
LAMPS = []


def lampstand(x, y, h, energy, seed):
    prim(bpy.ops.mesh.primitive_cylinder_add, "stand", M_WOOD, (x, y, h / 2), (0.035, 0.035, h / 2), vertices=16)
    prim(bpy.ops.mesh.primitive_cylinder_add, "foot", M_WOOD, (x, y, 0.03), (0.2, 0.2, 0.03), vertices=24)
    prim(bpy.ops.mesh.primitive_uv_sphere_add, "bowl", M_CLAY, (x, y, h + 0.03), (0.11, 0.11, 0.05), segments=24, ring_count=12)
    prim(bpy.ops.mesh.primitive_uv_sphere_add, "flame", M_FLAME, (x, y, h + 0.11), (0.018, 0.018, 0.05), segments=12, ring_count=8)
    lt = bpy.data.objects.new("lamp", bpy.data.lights.new("lamp", "POINT")); sc.collection.objects.link(lt)
    lt.location = (x, y, h + 0.2); lt.data.color = (1.0, 0.58, 0.26); lt.data.energy = energy
    lt.data.shadow_soft_size = 0.04; lt.data.volume_factor = 0.6
    LAMPS.append((lt, energy, seed))


lampstand(-1.75, -1.16, 1.55, D.get("lamp1", 140), 1.0)
lampstand(2.9, 2.5, 1.45, D.get("lamp2", 120), 7.0)
box("niche", 0.6, 0.25, 0.55, (-0.4, RY + 0.08, 1.75), principled("niche", srgb("#1a120c"), 0.9))
prim(bpy.ops.mesh.primitive_uv_sphere_add, "nbowl", M_CLAY, (-0.4, RY - 0.05, 1.55), (0.1, 0.1, 0.045), segments=24, ring_count=12)
prim(bpy.ops.mesh.primitive_uv_sphere_add, "nflame", M_FLAME, (-0.4, RY - 0.05, 1.62), (0.016, 0.016, 0.045), segments=12, ring_count=8)
nl = bpy.data.objects.new("lamp", bpy.data.lights.new("lamp", "POINT")); sc.collection.objects.link(nl)
nl.location = (-0.4, RY - 0.2, 1.75); nl.data.color = (1.0, 0.56, 0.25); nl.data.energy = D.get("lamp3", 70)
nl.data.shadow_soft_size = 0.04; nl.data.volume_factor = 0.6; LAMPS.append((nl, nl.data.energy, 13.0))
# clay jars by the right wall (props)
for (x, y, s) in ((3.6, 2.85, 1.0), (4.15, 2.95, 0.8)):
    prim(bpy.ops.mesh.primitive_uv_sphere_add, "jar", M_CLAY, (x, y, 0.36 * s), (0.22 * s, 0.22 * s, 0.36 * s), segments=24, ring_count=16)
    prim(bpy.ops.mesh.primitive_cylinder_add, "neck", M_CLAY, (x, y, 0.74 * s), (0.08 * s, 0.08 * s, 0.06 * s), vertices=20)
# hills outside the window
bm = bmesh.new(); pts = []
for i in range(81):
    y = -60 + i * 1.5; z = 1.6 + 1.6 * noise.noise(Vector((y * 0.04, 0.3, 0.1))) + 0.8 * noise.noise(Vector((y * 0.12, 1.3, 0.1)))
    pts.append((bm.verts.new((-55, y, -45)), bm.verts.new((-55, y, z))))
for i in range(80):
    bm.faces.new((pts[i][0], pts[i + 1][0], pts[i + 1][1], pts[i][1]))
me = bpy.data.meshes.new("hills"); bm.to_mesh(me); bm.free(); add(bpy.data.objects.new("hills", me), M_HILL)

if not NOVOL:   # thin haze inside the room only (so the moonbeam and lamp glow read and the sky stays clear)
    M_HAZE = bpy.data.materials.new("haze"); M_HAZE.use_nodes = True; hn = M_HAZE.node_tree
    hn.nodes.remove(hn.nodes["Principled BSDF"]); vol = hn.nodes.new("ShaderNodeVolumePrincipled")
    vol.inputs["Density"].default_value = D.get("haze", 0.02); vol.inputs["Color"].default_value = (0.9, 0.92, 1.0, 1)
    hn.links.new(vol.outputs[0], hn.nodes["Material Output"].inputs["Volume"])
    hz = box("haze", 14, 12.5, CZ, (WX + 7, RY - 6.25, CZ / 2), M_HAZE)

# ---- Og's iron bedstead (illustrative form at the stated size), mattress, blanket, pillow -------------------------
_b = set(bpy.data.objects)
X0, X1, Y0, Y1 = -L / 2, L / 2, -BW / 2, BW / 2
P = 0.085                              # post section
RAIL_Z = 0.42
for (x, hgt) in ((X0 + P / 2, 1.38), (X1 - P / 2, 0.82)):
    for y in (Y0 + P / 2, Y1 - P / 2):
        box("post", P, P, hgt, (x, y, hgt / 2), M_IRON, bevel=0.012)
        prim(bpy.ops.mesh.primitive_uv_sphere_add, "knob", M_IRON, (x, y, hgt + 0.05), (0.065, 0.065, 0.065), segments=20, ring_count=10)
for y in (Y0 + P / 2, Y1 - P / 2):
    box("rail", L - 2 * P, 0.06, 0.12, (0, y, RAIL_Z), M_IRON, bevel=0.01)
for (x, top, low) in ((X0 + P / 2, 1.30, 0.80), (X1 - P / 2, 0.74, RAIL_Z)):
    for z in (top, low):
        box("bar", 0.05, BW - 2 * P, 0.07, (x, 0, z), M_IRON, bevel=0.01)
    n = 9
    for k in range(1, n):
        y = Y0 + P + k * (BW - 2 * P) / n
        box("spindle", 0.03, 0.03, top - low, (x, y, (top + low) / 2), M_IRON)
box("slats", L - 2 * P, BW - 2 * P, 0.05, (0, 0, RAIL_Z + 0.02), M_WOOD)
MZ0, MZ1 = RAIL_Z + 0.045, RAIL_Z + 0.27
box("mattress", L - 2 * P - 0.02, BW - 2 * P - 0.02, MZ1 - MZ0, (0, 0, (MZ0 + MZ1) / 2), M_LINEN, bevel=0.06, segs=4)
TOP = MZ1
box("blanket", L * 0.46, BW - 2 * P + 0.06, 0.035, (X1 - P - L * 0.23, 0, TOP + 0.012), M_WOOL, bevel=0.015)
for s in (-1, 1):
    box("drape", L * 0.46, 0.03, 0.3, (X1 - P - L * 0.23, s * (BW / 2 - P + 0.03), TOP - 0.12), M_WOOL, bevel=0.01)
prim(bpy.ops.mesh.primitive_uv_sphere_add, "pillow", M_LINEN, (X0 + P + 0.32, 0, TOP + 0.07), (0.25, 0.55, 0.08), segments=32, ring_count=16)
BED = group("BED", _b)

# ---- a king-size bed (76 x 80 in), headboards in line, slides in from the left ------------------------------------
_b = set(bpy.data.objects)
KL, KW = 80 * IN, 76 * IN
KY = Y0 - 0.55 - KW / 2
kx0 = X0
box("kbase", KL, KW, 0.3, (kx0 + KL / 2, 0, 0.17), M_KFRAME, bevel=0.03)
box("kmat", KL - 0.02, KW - 0.02, 0.28, (kx0 + KL / 2, 0, 0.46), M_KMAT, bevel=0.07, segs=4)
box("khead", 0.1, KW + 0.04, 1.15, (kx0 + 0.05, 0, 0.575), M_KFRAME, bevel=0.04, segs=3)
for s in (-1, 1):
    prim(bpy.ops.mesh.primitive_uv_sphere_add, "kpillow", M_KMAT, (kx0 + 0.38, s * KW / 4, 0.66), (0.24, 0.42, 0.08), segments=24, ring_count=12)
KING = group("KING", _b)
KING_HOME = Vector((0, KY, 0))


# ---- lying scale figures (faceless mannequins), head toward the headboard ------------------------------------------
def figure(name, length, m, head_x, width=1.0, stand=None):
    """A lying mannequin from ellipsoids: head top at head_x, heels at head_x + length, on the mattress. With
    stand=(x, y): the same figure standing on the floor at (x, y), facing -y."""
    _f = set(bpy.data.objects); s = length; w = width
    z = TOP + 0.11 * s * 0.8
    def E(nm, cx, hx, hy, hz, y=0.0, dz=0.0):
        if stand:
            if nm == "foot": return prim(bpy.ops.mesh.primitive_uv_sphere_add, nm, m, (stand[0] + y, stand[1] - 0.04 * s, 0.025 * s), (hy * s * w, hz * s * w, hx * s), segments=24, ring_count=12)
            return prim(bpy.ops.mesh.primitive_uv_sphere_add, nm, m, (stand[0] + y, stand[1], s - cx * s), (hy * s * w, hz * s * w, hx * s), segments=24, ring_count=12)
        return prim(bpy.ops.mesh.primitive_uv_sphere_add, nm, m, (head_x + cx * s, y, z + dz), (hx * s, hy * s * w, hz * s * w), segments=24, ring_count=12)
    E("head", 0.062, 0.062, 0.05, 0.055, dz=0.01)
    E("neck", 0.13, 0.03, 0.03, 0.03)
    E("chest", 0.25, 0.11, 0.105, 0.06)
    E("belly", 0.38, 0.08, 0.085, 0.052)
    E("hips", 0.48, 0.06, 0.095, 0.055)
    for sy in (-1, 1):
        E("thigh", 0.63, 0.13, 0.042, 0.042, y=sy * 0.055 * s * w)
        E("shin", 0.85, 0.12, 0.032, 0.032, y=sy * 0.055 * s * w)
        E("foot", 0.975, 0.025, 0.028, 0.06, y=sy * 0.055 * s * w, dz=0.04 * s)
        E("arm", 0.30, 0.12, 0.028, 0.028, y=sy * 0.135 * s * w)
        E("forearm", 0.50, 0.10, 0.024, 0.024, y=sy * 0.14 * s * w)
    return group(name, _f)


HX = X0 + P                                       # inner face of the headboard posts
MAN1 = figure("MAN1", 6 * FT, M_FIG, HX)
MAN2 = figure("MAN2", 6 * FT, M_FIG2, HX + 6 * FT)
WAD = figure("WAD", 8 * FT + 11.1 * IN, M_FIGW, HX, width=0.82)
STAND = figure("STAND", 6 * FT, M_FIG, 0, stand=tuple(D.get("stand_xy", (1.0, -1.45))))
FIGS = [(MAN1, EV["man1"], EV["men_out"]), (MAN2, EV["man2"], EV["men_out"]), (WAD, EV["wad"], EV["wad_out"])]

# ---- dimension lines (gold), grown in at their events ---------------------------------------------------------------
LINES = []


def dimline(name, a, b, t_in, t_out=99.0, r=0.018):
    a, b = Vector(a), Vector(b); d = b - a; c = (a + b) / 2
    o = box(name, d.length, r * 2, r * 2, c, M_GOLDLINE)
    o.rotation_euler = d.to_track_quat("X", "Z").to_euler()
    ends = [prim(bpy.ops.mesh.primitive_uv_sphere_add, name + "_end", M_GOLDLINE, p, (r * 2.4,) * 3, segments=12, ring_count=6) for p in (a, b)]
    LINES.append((o, ends, t_in, t_out))
    return o


ZL = 1.55
dimline("len", (X0, Y0 - 0.22, ZL - 0.55), (X1, Y0 - 0.22, ZL - 0.55), EV["len"], EV["len_out"])
dimline("wid", (X1 + 0.25, Y0, 0.95), (X1 + 0.25, Y1, 0.95), EV["wid"], EV["len_out"])
dimline("spare", (HX + 8 * FT + 11.1 * IN, Y1 + 0.18, TOP + 0.08), (X1, Y1 + 0.18, TOP + 0.08), EV["spare"], EV["wad_out"])

ANCH = {
    "bed": (0, 0, TOP + 0.5), "len": (0, Y0 - 0.22, ZL - 0.5), "wid": (X1 + 0.25, 0, 1.0),
    "og_end": (X1 - 0.1, 0, TOP + 0.3), "king": (X0 + KL / 2, KY, 0.9), "og_mid": (0.4, 0, TOP + 0.4),
    "man1": (HX + 3 * FT, 0, TOP + 0.25), "man2": (HX + 9 * FT, 0, TOP + 0.25), "wad": (HX + 4.4 * FT, 0, TOP + 0.3),
    "spare": ((HX + 8 * FT + 11.1 * IN + X1) / 2, Y1 + 0.18, TOP + 0.12), "head": (X0, 0, 1.45), "window": (WX, 0, 2.5), "stand": (D.get("stand_xy", (1.0, -1.45))[0], D.get("stand_xy", (1.0, -1.45))[1], 6 * FT + 0.15),
}

# ---- camera: shots of Hermite-interpolated keys (pos, target, lens); a new shot is a hard cut -----------------------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24 * 1.25
cam.data.clip_start, cam.data.clip_end = 0.05, 500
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


def apply(t):
    pos, tgt, lens = cam_at(t)
    kz = min(1.0, t / EV["drop"])                                    # the bed drops onto the floor (gravity ease-in)
    BED.location = (0, 0, D.get("drop_h", 2.6) * (1 - kz * kz))
    if EV["drop"] < t < EV["drop"] + 0.4:                             # a small camera shake on impact
        a = (1 - (t - EV["drop"]) / 0.4) * 0.03; sh = Vector((0, 0, a * math.sin(t * 95)))
        pos = pos + sh; tgt = tgt + sh
    cam.location = pos; cam.rotation_euler = (tgt - pos).normalized().to_track_quat("-Z", "Y").to_euler(); cam.data.lens = lens
    ks = smooth(EV["king_in"], EV["king_in"] + 0.8, t)                # king bed slides in from the left
    KING.location = KING_HOME + Vector((0, -4.5 * (1 - ks), 0)); KING.hide_render = ks <= 0.001 or t >= EV["king_out"]
    for ch in KING.children: ch.hide_render = KING.hide_render
    for g, t_in, t_out in FIGS:                                       # figures settle onto the mattress
        k = smooth(t_in, t_in + 0.5, t); vis = k > 0.001 and t < t_out
        g.location = (0, 0, 0.6 * (1 - k))
        for ch in g.children: ch.hide_render = not vis
    for o, ends, t_in, t_out in LINES:
        k = smooth(t_in, t_in + 0.6, t) if t < t_out else 0.0
        o.scale = (max(k, 1e-3), 1, 1); o.hide_render = k <= 0.001
        for e in ends: e.hide_render = k <= 0.001
    for ch in STAND.children: ch.hide_render = not (t < EV["stand_out"] or t >= EV.get("stand_back", 99))
    for lt, e0, sd in LAMPS:                                          # gentle flame flicker
        lt.data.energy = e0 * (1 + 0.10 * noise.noise(Vector((t * 5.0, sd, 0.5))) + 0.04 * noise.noise(Vector((t * 17.0, sd, 2.0))))


# ---- render ---------------------------------------------------------------------------------------------------------
os.makedirs(OUT, exist_ok=True)
f0 = int(opt["--from"] or 1); f1 = int(opt["--to"] or NF); stp = int(opt["--step"])
frames = [int(x) for x in opt["--frames"].split(",")] if opt["--frames"] else list(range(f0, f1 + 1, stp))
anchors = {}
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
    print(f"OG frame {f}/{NF} {time.time() - t_start:.1f}s", flush=True)
