"""3D "Noah's ark to scale" Short renderer (Blender Eevee, headless, $0). Same look as tools/pillars/pillars.py (dusk
desert, fog, AgX - Punchy), built for episodes/pillars/p003_ark. The ark (300 x 50 x 30 cubits, Gen 6:15) is drawn at a
stated cubit (data.json "cubit_in", default 18 in) beside real objects at real sizes: an NFL field (360 x 160 ft incl.
end zones), two Boeing 747-400s (231 ft 10 in long, 211 ft 5 in span, 63 ft 8 in tail), a 4-story building (44 ft)
and 6-ft people. All text is drawn later in 2D by tools/pillars/ark_finish.py at the screen positions this script
exports (OUTDIR/anchors.json), so labels stay sharp and inside the safe area.

usage: blender -b -P tools/pillars/ark.py -- DATA.json OUTDIR TEXDIR [--from F] [--to F] [--step N] [--frames 1,90]
       [--scale 0.5] [--samples 8]
TEXDIR holds field.jpg and facade.jpg from tools/pillars/ark_tex.py. Frames: OUTDIR/f_0001.jpg ... (JPEG q92).
"""
import bpy, bmesh, json, math, os, random, sys, time
from mathutils import Vector, noise
from bpy_extras.object_utils import world_to_camera_view

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
argv = sys.argv[sys.argv.index("--") + 1:]
DATA, OUT, TEX = argv[0], argv[1], argv[2]
opt = {"--frames": None, "--from": None, "--to": None, "--step": "1", "--scale": "1", "--samples": "8"}
for i, a in enumerate(argv):
    if a in opt: opt[a] = argv[i + 1]
D = json.load(open(DATA))
W, H, FPS, DUR = D.get("w", 1080), D.get("h", 1920), D.get("fps", 30), D["duration"]
NF = int(round(DUR * FPS))
FT = 0.3048
CUB = D.get("cubit_in", 18) * 0.0254
L, BW, BH = 300 * CUB, 50 * CUB, 30 * CUB          # 137.16 x 22.86 x 13.72 m at 18 in
RL = 300 * D.get("royal_cubit_in", 20.6) * 0.0254  # 156.97 m
EV = D["events"]


def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


def smooth(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a))); return t * t * (3 - 2 * t)


# ---- scene (as pillars.py) ----------------------------------------------------------------------------------------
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
ee.shadow_cascade_size = "4096"; ee.shadow_cube_size = "1024"
ee.use_motion_blur = False
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"
sc.view_settings.exposure = 0.15

FOG_COL, FOG_D, FOG_H = srgb("#d9967a"), 0.0011, 260.0


def add_fog(m):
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


def mat(name, color, rough=0.5, metal=0.0, emit=None, estr=0.0, noise_col=None, bump=0.0, nscale=6.0, fog=True, planks=None):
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
        if planks:   # horizontal planks: a wave texture along Z (plank seams) mixed with stretched grain noise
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


def tex_mat(name, path, rough=0.8, emit=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    tx = nt.nodes.new("ShaderNodeTexImage"); tx.image = bpy.data.images.load(path); tx.interpolation = "Cubic"
    tx.extension = "CLIP"
    nt.links.new(tx.outputs["Color"], b.inputs["Base Color"])
    if emit:
        nt.links.new(tx.outputs["Color"], b.inputs["Emission Color"]); b.inputs["Emission Strength"].default_value = emit
    b.inputs["Roughness"].default_value = rough; b.inputs["Specular IOR Level"].default_value = 0.25
    add_fog(m); return m


def fade_mat(m):
    """Give a material an animatable opacity (node 'fade' value: 1 = solid, 0 = gone)."""
    nt = m.node_tree; out = nt.nodes["Material Output"]; src = out.inputs["Surface"].links[0].from_socket
    tr = nt.nodes.new("ShaderNodeBsdfTransparent"); mx = nt.nodes.new("ShaderNodeMixShader")
    v = nt.nodes.new("ShaderNodeValue"); v.name = "fade"; v.outputs[0].default_value = 1.0
    nt.links.new(v.outputs[0], mx.inputs[0]); nt.links.new(tr.outputs[0], mx.inputs[1]); nt.links.new(src, mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])
    m.blend_method = "BLEND"; m.shadow_method = "HASHED"; m.show_transparent_back = False
    return v


M_HULL = mat("hull", srgb("#7a5232"), 0.72, 0.0, noise_col=(srgb("#55371f"), srgb("#9a6d44")), bump=0.25, nscale=1.6, planks="Z")
M_HULL_NEAR = mat("hull_near", srgb("#7a5232"), 0.72, 0.0, noise_col=(srgb("#55371f"), srgb("#9a6d44")), bump=0.25, nscale=1.6, planks="Z")
FADE_NEAR = fade_mat(M_HULL_NEAR)
M_RIB = mat("rib", srgb("#3b2614"), 0.75, 0.0, noise_col=(srgb("#2e1d0f"), srgb("#4a3019")), bump=0.2, nscale=3)
M_ROOF = mat("roof", srgb("#8a6440"), 0.8, 0.0, noise_col=(srgb("#6a4a2c"), srgb("#a57c52")), bump=0.3, nscale=2.0, planks="X")
M_DECK = mat("deck", srgb("#b88a55"), 0.7, 0.0, noise_col=(srgb("#9c7243"), srgb("#cf9f68")), bump=0.2, nscale=2.0, planks="X")
M_GOLD = mat("gold", srgb("#f2c14e"), 0.25, 1.0, emit=srgb("#f2c14e"), estr=1.4)
M_GOLDLINE = mat("goldline", srgb("#f6cf6a"), 0.3, 0.0, emit=srgb("#ffd36b"), estr=5.0, fog=False)
M_GHOST = bpy.data.materials.new("ghost"); M_GHOST.use_nodes = True
_nt = M_GHOST.node_tree; _nt.nodes.remove(_nt.nodes["Principled BSDF"])
_em = _nt.nodes.new("ShaderNodeEmission"); _em.inputs["Color"].default_value = srgb("#ffd06a"); _em.inputs["Strength"].default_value = 1.4
_tr = _nt.nodes.new("ShaderNodeBsdfTransparent"); _mx = _nt.nodes.new("ShaderNodeMixShader")
_gv = _nt.nodes.new("ShaderNodeValue"); _gv.name = "fade"; _gv.outputs[0].default_value = 0.0
_nt.links.new(_gv.outputs[0], _mx.inputs[0]); _nt.links.new(_tr.outputs[0], _mx.inputs[1]); _nt.links.new(_em.outputs[0], _mx.inputs[2])
_nt.links.new(_mx.outputs[0], _nt.nodes["Material Output"].inputs["Surface"])
M_GHOST.blend_method = "BLEND"; M_GHOST.shadow_method = "NONE"; M_GHOST.show_transparent_back = True
FADE_GHOST = _gv
M_SAND = mat("sand", srgb("#a77a4c"), 0.92, 0.0, noise_col=(srgb("#8a6038"), srgb("#b98d5c")), bump=0.35, nscale=0.08)
M_DUNE = mat("dune", srgb("#6e4a3a"), 0.95, 0.0)
M_PLANE = mat("plane", srgb("#e9ecef"), 0.3, 0.15)
M_BELLY = mat("belly", srgb("#aeb5bd"), 0.35, 0.3)
M_ENG = mat("engine", srgb("#8d949c"), 0.3, 0.7)
M_WIN = mat("win", srgb("#1b2333"), 0.2, 0.0)
M_ACCENT = mat("accent", srgb("#2b4a90"), 0.35, 0.1)
M_PERSON = mat("person", srgb("#2a1d16"), 0.8, 0.0)
M_PERSON2 = mat("person2", srgb("#7a3f2a"), 0.8, 0.0)
M_LANTERN = mat("lantern", (1, 0.85, 0.55, 1), 0.5, 0.0, emit=srgb("#ffc070"), estr=12.0)
M_FIELD = tex_mat("field", os.path.join(TEX, "field.jpg"), 0.85, emit=0.18)
M_FACADE = tex_mat("facade", os.path.join(TEX, "facade.jpg"), 0.8, emit=0.05)
M_CONC = mat("conc", srgb("#a89a86"), 0.85, 0.0)

# ---- world: dusk gradient + sun glow (as pillars.py) --------------------------------------------------------------
SUN_DIR = Vector((-0.55, -0.62, 0.62)).normalized()
GLOW_DIR = Vector((0.35, 0.93, 0.07)).normalized()
world = bpy.data.worlds.new("dusk"); sc.world = world; world.use_nodes = True
wn = world.node_tree.nodes; wl = world.node_tree.links; bg = wn["Background"]
tc = wn.new("ShaderNodeTexCoord"); sep = wn.new("ShaderNodeSeparateXYZ"); wl.new(tc.outputs["Generated"], sep.inputs[0])
ramp = wn.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
cr.elements[0].position, cr.elements[0].color = 0.0, srgb("#3a2a2c")
cr.elements[1].position, cr.elements[1].color = 0.6, srgb("#121a3e")
for p, c in ((0.075, "#f3a457"), (0.13, "#d0704e"), (0.22, "#7a3f58"), (0.36, "#2a2550")):
    e = cr.elements.new(p); e.color = srgb(c)
mr = wn.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = -0.08; mr.inputs["From Max"].default_value = 1.0
wl.new(sep.outputs["Z"], mr.inputs["Value"]); wl.new(mr.outputs["Result"], ramp.inputs["Fac"])
dot = wn.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"; dot.inputs[1].default_value = GLOW_DIR
wl.new(tc.outputs["Generated"], dot.inputs[0])
mx0 = wn.new("ShaderNodeMath"); mx0.operation = "MAXIMUM"; mx0.inputs[1].default_value = 0.0
wl.new(dot.outputs["Value"], mx0.inputs[0])
pw = wn.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 6.0; wl.new(mx0.outputs[0], pw.inputs[0])
glow = wn.new("ShaderNodeMix"); glow.data_type = "RGBA"; glow.blend_type = "ADD"
wl.new(pw.outputs[0], glow.inputs["Factor"]); wl.new(ramp.outputs["Color"], glow.inputs[6]); glow.inputs[7].default_value = srgb("#ffc77a")
cn = wn.new("ShaderNodeTexNoise"); cn.inputs["Scale"].default_value = 2.2; cn.inputs["Detail"].default_value = 6
cm = wn.new("ShaderNodeMapping"); cm.inputs["Scale"].default_value = (1.0, 1.0, 9.0)
wl.new(tc.outputs["Generated"], cm.inputs[0]); wl.new(cm.outputs[0], cn.inputs["Vector"])
crm = wn.new("ShaderNodeMapRange"); crm.inputs["From Min"].default_value = 0.5; crm.inputs["From Max"].default_value = 0.72
wl.new(cn.outputs["Fac"], crm.inputs["Value"])
band = wn.new("ShaderNodeFloatCurve"); bc = band.mapping.curves[0]
bc.points[0].location = (0.0, 0.0); bc.points[1].location = (1.0, 0.0)
for px_, py_ in ((0.03, 0.0), (0.1, 0.9), (0.22, 0.5), (0.4, 0.0)): bc.points.new(px_, py_)
band.mapping.update(); wl.new(sep.outputs["Z"], band.inputs["Value"])
cfac = wn.new("ShaderNodeMath"); cfac.operation = "MULTIPLY"
wl.new(crm.outputs["Result"], cfac.inputs[0]); wl.new(band.outputs["Value"], cfac.inputs[1])
cf2 = wn.new("ShaderNodeMath"); cf2.operation = "MULTIPLY"; cf2.inputs[1].default_value = 0.55; wl.new(cfac.outputs[0], cf2.inputs[0])
cloud = wn.new("ShaderNodeMix"); cloud.data_type = "RGBA"; cloud.blend_type = "SCREEN"
wl.new(cf2.outputs[0], cloud.inputs["Factor"]); wl.new(glow.outputs[2], cloud.inputs[6]); cloud.inputs[7].default_value = srgb("#ffc9a0")
pw2 = wn.new("ShaderNodeMath"); pw2.operation = "POWER"; pw2.inputs[1].default_value = 900.0; wl.new(mx0.outputs[0], pw2.inputs[0])
sd = wn.new("ShaderNodeMath"); sd.operation = "MULTIPLY"; sd.inputs[1].default_value = 6.0; wl.new(pw2.outputs[0], sd.inputs[0])
disk = wn.new("ShaderNodeMix"); disk.data_type = "RGBA"; disk.blend_type = "ADD"
wl.new(sd.outputs[0], disk.inputs["Factor"]); wl.new(cloud.outputs[2], disk.inputs[6]); disk.inputs[7].default_value = srgb("#fff0c8")
wl.new(disk.outputs[2], bg.inputs["Color"]); bg.inputs["Strength"].default_value = 1.0


def look_rot(direction): return direction.to_track_quat("-Z", "Y").to_euler()


sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sc.collection.objects.link(sun)
sun.data.energy, sun.data.color, sun.data.angle = 3.8, (1.0, 0.78, 0.55), math.radians(2)
sun.rotation_euler = look_rot(-SUN_DIR); sun.data.shadow_cascade_max_distance = 600
sun.data.shadow_cascade_count = 4
rim = bpy.data.objects.new("rim", bpy.data.lights.new("rim", "SUN")); sc.collection.objects.link(rim)
rim.data.energy, rim.data.color = 1.2, (1.0, 0.72, 0.45); rim.rotation_euler = look_rot(-GLOW_DIR); rim.data.use_shadow = False
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "SUN")); sc.collection.objects.link(fill)
fill.data.energy, fill.data.color = 0.45, (0.55, 0.62, 1.0)
fill.rotation_euler = look_rot(-Vector((0.3, -1, 0.8)).normalized()); fill.data.use_shadow = False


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


def mesh(name, verts, faces, m, loc=(0, 0, 0), smooth=False):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    for p in me.polygons: p.use_smooth = smooth
    o = add(bpy.data.objects.new(name, me), m); o.location = loc; return o


def prim(op, name, m, loc, scale=(1, 1, 1), rot=(0, 0, 0), **kw):
    op(location=loc, rotation=rot, **kw); o = bpy.context.active_object; o.name = name
    o.scale = scale; o.data.materials.append(m); return o


# ---- ground: flat plain around the field, dunes beyond, mountains far -------------------------------------------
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


def dunes(x, y):
    r = math.hypot(x / 1.25, y - 25)
    lane = smooth(150, 330, r)
    n = noise.noise(Vector((x * 0.004, y * 0.005, 0.3))) * 0.6 + noise.noise(Vector((x * 0.012, y * 0.014, 1.7))) * 0.25
    ridge = 1 - abs(noise.noise(Vector((x * 0.003 + 3, y * 0.007, 5.1))))
    return lane * (10 + 22 * n + 18 * ridge ** 3) - 0.05


terrain("ground", -900, 900, -700, 900, 260, 230, dunes, M_SAND)


def mountains(x, y):
    n = noise.noise(Vector((x * 0.0015, 0.4, 0.2))) * 0.5 + noise.noise(Vector((x * 0.004, 2.2, 0.2))) * 0.25
    ridge = 1 - abs(noise.noise(Vector((x * 0.0022 + 11, 1.3, 4.0))))
    return max(0, (y - 1000) / 300) ** 0.7 * (120 + 180 * n + 140 * ridge ** 2) - 5


terrain("mountains", -3000, 3000, 950, 1350, 240, 12, mountains, M_DUNE)

# NFL field: 360 x 160 ft incl. end zones, centred under the ark
FL, FWD = 360 * FT, 160 * FT
mesh("field", [(-FL / 2, -FWD / 2, 0), (FL / 2, -FWD / 2, 0), (FL / 2, FWD / 2, 0), (-FL / 2, FWD / 2, 0)], [(0, 1, 2, 3)], M_FIELD, (0, 0, 0.03))
me = bpy.data.objects["field"].data; uv = me.uv_layers.new()
for li, (u, v) in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[li].uv = (u, v)
box("field_apron", FL + 12, FWD + 12, 0.04, (0, 0, 0.005), mat("apron", srgb("#3f6e36"), 0.9, 0.0))

# ---- the ark: 300 x 50 x 30 cubits, a box-shaped vessel ("tevah"), three decks, a door in its side --------------
X0, X1 = -L / 2, L / 2; YN, YF = -BW / 2, BW / 2
_before_ark = set(bpy.data.objects.keys())
T = 0.45                       # plank thickness of the walls (m)
ROOF_Z = BH                    # top of the walls; a low-pitched roof sits on them, ridge inside the 30-cubit height
box("ark_bottom", L, BW, T, (0, 0, T / 2 + 0.03), M_HULL)
box("ark_far", L, T, BH - 0.9, (0, YF - T / 2, (BH - 0.9) / 2 + 0.03), M_HULL)
near = box("ark_near", L, T, BH - 0.9, (0, YN + T / 2, (BH - 0.9) / 2 + 0.03), M_HULL_NEAR)
for xs in (X0 + T / 2, X1 - T / 2):
    box("ark_end", T, BW, BH - 0.9, (xs, 0, (BH - 0.9) / 2 + 0.03), M_HULL)
# roof: two shallow slabs meeting at a ridge 0.9 m above the wall tops (inside the 30-cubit height), with eaves
WALL_TOP = BH - 0.9 + 0.03
ang = math.atan2(0.9, BW / 2 + 0.8)
for s in (-1, 1):
    slab = box("roof", L + 1.6, (BW / 2 + 0.8) / math.cos(ang), 0.35, (0, s * (BW / 4 + 0.4), WALL_TOP + 0.45), M_ROOF, rot=(s * ang, 0, 0))
roof_near = [o for o in bpy.data.objects if o.name.startswith("roof")]
# vertical ribs and three rub rails (deck levels) on the outside, so the scale and the three levels read from afar
DECK_Z = [0.5, 0.5 + (BH - 1.0) / 3, 0.5 + 2 * (BH - 1.0) / 3]
for k in range(1, 30):
    x = X0 + k * L / 30
    for y in (YN - 0.12, YF + 0.12):
        o = box("rib", 0.5, 0.35, BH - 1.0, (x, y, (BH - 1.0) / 2 + 0.03), M_RIB)
        if y < 0: o["near"] = 1
for z in DECK_Z[1:] + [WALL_TOP - 0.2]:
    for y in (YN - 0.25, YF + 0.25):
        o = box("rail", L + 0.5, 0.45, 0.45, (0, y, z), M_RIB, bevel=0.08)
        if y < 0: o["near"] = 1
    for x in (X0 - 0.25, X1 + 0.25):
        box("rail", 0.45, BW + 0.5, 0.45, (x, 0, z), M_RIB, bevel=0.08)
# door in the side (Gen 6:16), on the near side (hidden while the near wall is cut away for the three decks)
DX = X0 + L * 0.62
DOOR = [box("door_frame", 8.6, 0.6, 7.6, (DX, YN - 0.3, 0.6 + 3.8), M_RIB), box("door", 7.6, 0.5, 6.6, (DX, YN - 0.45, 0.6 + 3.3), M_DECK)]
# interior: three decks (lower, second, third levels; Gen 6:16), posts, warm lanterns; seen when the near wall fades
for k, z in enumerate(DECK_Z):
    box("deck", L - 2 * T, BW - 2 * T, 0.35, (0, 0, z), M_DECK)
for k in range(1, 15):
    x = X0 + k * L / 15
    for y in (-BW / 4, BW / 4):
        box("post", 0.6, 0.6, BH - 1.0, (x, y, (BH - 1.0) / 2 + 0.03), M_RIB)
LANTERNS = []
for k, z in enumerate(DECK_Z):
    for j in range(4):
        x = X0 + (j + 0.5) * L / 4
        lt = bpy.data.objects.new("lan", bpy.data.lights.new("lan", "POINT")); sc.collection.objects.link(lt)
        lt.location = (x, 2.0, z + 2.6); lt.data.color = (1.0, 0.72, 0.42); lt.data.energy = 0; lt.data.shadow_soft_size = 1.0
        lt.data.use_shadow = False
        prim(bpy.ops.mesh.primitive_uv_sphere_add, "lanb", M_LANTERN, (x, 2.0, z + 2.6), (0.35,) * 3, segments=16, ring_count=8)
        LANTERNS.append(lt)
NEAR_OBJS = [near] + [o for o in bpy.data.objects if o.get("near")]
for o in NEAR_OBJS:
    if o is not near: o.data.materials[0] = M_HULL_NEAR if o.name.startswith("rail") or o.name.startswith("rib") else o.data.materials[0]

ARK = bpy.data.objects.new("ARK", None); sc.collection.objects.link(ARK)
for _n in set(bpy.data.objects.keys()) - _before_ark:
    _o = bpy.data.objects[_n]
    if _o is not ARK and _o.parent is None: _o.parent = ARK
_before_jets = set(bpy.data.objects.keys())

# royal-cubit ghost: the same 300 x 50 x 30 at 20.6 in, from the same stern
GL, GW, GH = RL, 50 * D.get("royal_cubit_in", 20.6) * 0.0254, 30 * D.get("royal_cubit_in", 20.6) * 0.0254
ghost = box("ghost", GL, GW, GH, (X0 + GL / 2, 0, GH / 2 + 0.05), M_GHOST)
gw = box("ghost_edges", GL, GW, GH, (X0 + GL / 2, 0, GH / 2 + 0.05), M_GOLDLINE)
wf = gw.modifiers.new("w", "WIREFRAME"); wf.thickness = 0.35; wf.use_replace = True
gw.hide_render = True

# ---- two Boeing 747-400s, nose to tail, beside the ark (231 ft 10 in long, 211 ft 5 in span, 63 ft 8 in tail) -----
PL, SPAN, TAILH, FUS_D = 70.66, 64.44, 19.41, 6.5
PY = D.get("plane_y", 52.0)


def wing_mesh(name, root_x, root_chord, tip_chord, half_span, sweep_deg, z, thick, m, dihedral=5.0, sym=True, vertical=False):
    """A tapered swept wing (both halves) as a thin slab. root_x = leading edge x at the root (nose is +x)."""
    vs, fs = [], []
    sw = math.tan(math.radians(sweep_deg)); dh = math.tan(math.radians(dihedral))
    sides = (1,) if vertical else ((-1, 1) if sym else (1,))
    for s in sides:
        b = len(vs)
        le_r, te_r = root_x, root_x - root_chord
        le_t = root_x - half_span * sw; te_t = le_t - tip_chord
        if vertical:
            pts = [(le_r, 0, z), (te_r, 0, z), (te_t, 0, z + half_span), (le_t, 0, z + half_span)]
            for (x, y, zz) in pts: vs += [(x, -thick / 2, zz), (x, thick / 2, zz)]
        else:
            zt = z + half_span * dh
            pts = [(le_r, 0, z), (te_r, 0, z), (te_t, s * half_span, zt), (le_t, s * half_span, zt)]
            for (x, y, zz) in pts: vs += [(x, y, zz - thick / 2), (x, y, zz + thick / 2)]
        q = [b + 2 * i for i in range(4)]; r = [b + 2 * i + 1 for i in range(4)]
        fs += [tuple(q[::-1]), tuple(r)] + [(q[i], q[(i + 1) % 4], r[(i + 1) % 4], r[i]) for i in range(4)]
    return mesh(name, vs, fs, m)


def jumbo(x_tail, y):
    """747-400 from primitives, nose toward +x. Overall length PL from tail tip to nose."""
    zc = 5.4; R = FUS_D / 2
    nose_x = x_tail + PL
    body_len = PL - 13.5 - 6.0
    bx0 = x_tail + 13.5                                         # start of the parallel body
    o = prim(bpy.ops.mesh.primitive_cylinder_add, "fus", M_PLANE, (bx0 + body_len / 2, y, zc), (R, R, body_len / 2), (0, math.pi / 2, 0), vertices=48)
    o = prim(bpy.ops.mesh.primitive_uv_sphere_add, "nose", M_PLANE, (bx0 + body_len, y, zc), (6.0, R, R), segments=48, ring_count=24)
    o = prim(bpy.ops.mesh.primitive_cone_add, "tailcone", M_PLANE, (x_tail + 6.75, y, zc + 0.9), (1, 1, 1), (0, -math.pi / 2, 0), vertices=48, radius1=R, radius2=0.5, depth=13.5)
    # upper-deck hump: an elongated ellipsoid over the front third
    prim(bpy.ops.mesh.primitive_uv_sphere_add, "hump", M_PLANE, (nose_x - 19.0, y, zc + 1.8), (14.5, 2.9, 3.0), segments=48, ring_count=24)
    prim(bpy.ops.mesh.primitive_uv_sphere_add, "belly", M_BELLY, (bx0 + body_len / 2, y, zc - 0.6), (body_len / 2 + 2, R * 0.97, R * 0.9), segments=48, ring_count=24)
    # cockpit windows + a cabin window line (no airline livery), blue cheatline
    box("cock", 1.6, 4.4, 0.5, (nose_x - 9.6, y, zc + 3.75), M_WIN, rot=(0, math.radians(-18), 0))
    for s in (-1, 1):
        box("winline", body_len + 4, 0.08, 0.38, (bx0 + body_len / 2 + 2, y + s * (R - 0.02), zc + 0.9), M_WIN)
        box("cheat", body_len + 6, 0.06, 0.32, (bx0 + body_len / 2 + 2, y + s * (R - 0.04), zc + 0.2), M_ACCENT)
    # wing: root LE ~ mid-fuselage, sweep 37.5 deg, span 64.44 m
    wl_ = wing_mesh("wing", x_tail + 44.5, 15.5, 4.0, SPAN / 2, 37.5, zc - 1.6, 0.9, M_PLANE, dihedral=6)
    wl_.location = (0, y, 0)
    for v in wl_.data.vertices: pass
    ht = wing_mesh("hstab", x_tail + 11.5, 7.5, 2.4, 11.0, 35, zc + 1.4, 0.45, M_PLANE, dihedral=7)
    ht.location = (0, y, 0)
    vt = wing_mesh("vstab", x_tail + 14.5, 11.5, 4.0, TAILH - (zc + 2.2), 45, zc + 2.2, 0.55, M_PLANE, vertical=True)
    vt.location = (0, y, 0)
    # 4 engines under the wing
    for s in (-1, 1):
        for off, back in ((11.8, 4.5), (21.0, 11.5)):
            ex = x_tail + 44.5 + 3.5 - back
            prim(bpy.ops.mesh.primitive_cylinder_add, "eng", M_ENG, (ex, y + s * off, zc - 3.3), (1.3, 1.3, 2.6), (0, math.pi / 2, 0), vertices=32)
            box("pylon", 4.0, 0.35, 1.6, (ex + 0.5, y + s * off, zc - 2.2), M_PLANE)
    # landing gear (simple)
    for gx, gys in ((nose_x - 8, (0,)), (x_tail + 38, (-2.0, 2.0, -5.5, 5.5))):
        for gy in gys:
            prim(bpy.ops.mesh.primitive_cylinder_add, "gear", M_ENG, (gx, y + gy, (zc - R) / 2), (0.25, 0.25, (zc - R) / 2), vertices=12)
            prim(bpy.ops.mesh.primitive_cylinder_add, "tyre", M_WIN, (gx, y + gy, 0.65), (0.65, 0.65, 0.4), (math.pi / 2, 0, 0), vertices=24)


jumbo(X0, PY)
jumbo(X0 + PL, PY)
JETS = [bpy.data.objects[n] for n in set(bpy.data.objects.keys()) - _before_jets if not n.startswith(("ghost",))]
_before_bld = set(bpy.data.objects.keys())

# ---- a 4-story building (44 ft) and people (6 ft) near the bow, on the near side -------------------------------
BX, BY = D.get("bldg_x", X1 + 4.0 + 30 * FT), D.get("bldg_y", YN + 20 * FT)
BLD_W, BLD_D, BLD_H = 60 * FT, 40 * FT, 44 * FT
bl = box("bldg", BLD_W, BLD_D, BLD_H, (BX, BY, BLD_H / 2), M_FACADE)
me = bl.data; uvl = me.uv_layers.new()
for poly in me.polygons:   # each side face gets the whole facade image
    n = poly.normal
    for k, li in enumerate(poly.loop_indices):
        co = me.vertices[me.loops[li].vertex_index].co
        if abs(n.z) > 0.5: uvl.data[li].uv = (0.02, 0.98)
        else:
            u = (co.x / BLD_W + 0.5) if abs(n.y) > 0.5 else (co.y / BLD_D + 0.5)
            uvl.data[li].uv = (u if n.x + n.y < 0 else 1 - u, co.z / BLD_H + 0.5)
box("bldg_roof", BLD_W + 0.4, BLD_D + 0.4, 0.5, (BX, BY, BLD_H + 0.25), M_CONC)
rng = random.Random(4)
PEOPLE = []
for k in range(9):
    px = X1 - 26 + k * 3.4 + rng.uniform(-0.6, 0.6); py = YN - 6 - rng.uniform(0, 6)
    hgt = 6 * FT * rng.uniform(0.94, 1.03); mm = M_PERSON if k % 3 else M_PERSON2
    prim(bpy.ops.mesh.primitive_cone_add, "robe", mm, (px, py, hgt * 0.38), (1, 1, 1), vertices=16, radius1=0.32, radius2=0.17, depth=hgt * 0.76)
    prim(bpy.ops.mesh.primitive_uv_sphere_add, "head", mm, (px, py, hgt * 0.87), (0.13, 0.13, 0.15), segments=16, ring_count=8)

BLDG = [bpy.data.objects[n] for n in set(bpy.data.objects.keys()) - _before_bld]

# ---- dimension lines (gold, glowing), grown in at their events --------------------------------------------------
LINES = []


def dimline(name, a, b, t_in, tick=1.6):
    a, b = Vector(a), Vector(b); d = b - a; c = (a + b) / 2
    o = box(name, d.length, 0.45, 0.45, c, M_GOLDLINE)
    o.rotation_euler = d.to_track_quat("X", "Z").to_euler()
    ends = []
    for p in (a, b):
        e = prim(bpy.ops.mesh.primitive_uv_sphere_add, name + "_end", M_GOLDLINE, p, (0.9,) * 3, segments=16, ring_count=8)
        ends.append(e)
    LINES.append((o, ends, t_in))
    return o


ZL = BH + 3.5
dimline("len", (X0, YN - 3.0, ZL), (X1, YN - 3.0, ZL), EV["len"])
dimline("wid", (X0 - 3.0, YN, ZL), (X0 - 3.0, YF, ZL), EV["wid"])
dimline("hgt", (X1 + 3.0, YN - 3.0, 0.1), (X1 + 3.0, YN - 3.0, BH), EV["hgt"])
dimline("fld", (-FL / 2, -FWD / 2 - 4, 0.4), (FL / 2, -FWD / 2 - 4, 0.4), EV.get("fld", -1))
dimline("rlen", (X0, YN - 7.0, ZL + 3), (X0 + RL, YN - 7.0, ZL + 3), EV["royal"])

# label anchors (world points), projected to the screen for every frame
ANCH = {
    "ark": (0, 0, BH + 6), "len": (0, YN - 3.0, ZL + 2.5), "wid": (X0 - 3.0, 0, ZL + 2.5), "hgt": (X1 + 3.0, YN - 3.0, BH / 2),
    "field": (-FL / 2 + 12, -FWD / 2 - 4, 0.5), "fld_mid": (0, -FWD / 2 - 4, 0.5),
    "jet1": (X0 + PL / 2, PY, 9), "jet2": (X0 + PL * 1.5, PY, 9), "jet_nose": (X0 + 2 * PL, PY, 5),
    "bldg": (BX, BY, BLD_H + 3), "people": (X1 - 12, YN - 9, 0.9),
    "deck1": (X0 + L * 0.28, YN, DECK_Z[0] + 2.0), "deck2": (X0 + L * 0.28, YN, DECK_Z[1] + 2.0), "deck3": (X0 + L * 0.28, YN, DECK_Z[2] + 2.0),
    "royal": (X0 + RL / 2, YN - 7.0, ZL + 6), "ark_bow": (X1, YN, BH + 2), "royal_end": (X0 + RL, YN - 7, ZL + 3),
}

# ---- camera: shots of Hermite-interpolated keys (pos, target); a new shot is a hard cut -------------------------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24 * 1.25
cam.data.clip_start, cam.data.clip_end = 0.5, 6000
SHOTS = [(s["t0"], [(k[0], Vector(k[1]), Vector(k[2]), k[3] if len(k) > 3 else 24) for k in s["keys"]]) for s in D["shots"]]


def hermite(keys, t, idx):
    ts = [k[0] for k in keys]
    if len(keys) == 1 or t <= ts[0]: return keys[0][idx]
    if t >= ts[-1]: return keys[-1][idx]
    j = max(i for i in range(len(ts) - 1) if ts[i] <= t)
    def slope(i):
        if i == 0 or i == len(ts) - 1: return keys[i][idx] * 0 if not isinstance(keys[i][idx], (int, float)) else 0.0
        return (keys[i + 1][idx] - keys[i - 1][idx]) / (ts[i + 1] - ts[i - 1])
    def slope2(i):   # first/last keys: the chord slope (keeps the camera moving through a shot's ends)
        if i == 0: return (keys[1][idx] - keys[0][idx]) / (ts[1] - ts[0])
        if i == len(ts) - 1: return (keys[i][idx] - keys[i - 1][idx]) / (ts[i] - ts[i - 1])
        return slope(i)
    h = ts[j + 1] - ts[j]; u = (t - ts[j]) / h
    h00, h10, h01, h11 = 2 * u ** 3 - 3 * u ** 2 + 1, u ** 3 - 2 * u ** 2 + u, -2 * u ** 3 + 3 * u ** 2, u ** 3 - u ** 2
    return keys[j][idx] * h00 + slope2(j) * h * h10 + keys[j + 1][idx] * h01 + slope2(j + 1) * h * h11


def cam_at(t):
    keys = [s for s in SHOTS if s[0] <= t + 1e-6][-1][1]
    return hermite(keys, t, 1), hermite(keys, t, 2), hermite(keys, t, 3)


def apply(t):
    pos, tgt, lens = cam_at(t)
    kz = min(1.0, t / EV["drop"]) if EV.get("drop") else 1.0           # the ark drops onto the field (gravity ease-in)
    ARK.location = (0, 0, D.get("drop_h", 45.0) * (1 - kz * kz))
    if t > EV["drop"] and t < EV["drop"] + 0.45:                        # a small camera shake on impact
        a = (1 - (t - EV["drop"]) / 0.45) * 0.35; pos = pos + Vector((0, 0, a * math.sin(t * 90))); tgt = tgt + Vector((0, 0, a * math.sin(t * 90)))
    for o in JETS: o.hide_render = t < D["jets_from"] or D["bldg_from"] <= t < D["shots"][3]["t0"]
    for o in BLDG: o.hide_render = t < D["bldg_from"]
    cam.location = pos; cam.rotation_euler = (tgt - pos).normalized().to_track_quat("-Z", "Y").to_euler(); cam.data.lens = lens
    for o, ends, t_in in LINES:
        k = smooth(t_in, t_in + 0.7, t) if t_in >= 0 else 0.0
        if o.name == "fld" and t >= D["jets_from"]: k = 0.0
        o.scale = (max(k, 1e-3), 1, 1); o.hide_render = k <= 0.001
        for e in ends: e.hide_render = k <= 0.001
    # three decks: the near wall fades out, the lanterns come up; back in for the last shot
    kd = smooth(EV["decks"], EV["decks"] + 0.9, t) * (1 - smooth(EV["decks_out"], EV["decks_out"] + 0.6, t))
    FADE_NEAR.outputs[0].default_value = 1 - 0.94 * kd
    for lt in LANTERNS: lt.data.energy = 4500 * kd
    for o in DOOR: o.hide_render = EV["decks"] - 0.3 < t < EV["decks_out"]
    kg = smooth(EV["royal"], EV["royal"] + 1.0, t)
    FADE_GHOST.outputs[0].default_value = 0.16 * kg; ghost.hide_render = kg <= 0.001
    gw.hide_render = kg <= 0.001


# ---- render ---------------------------------------------------------------------------------------------------------
os.makedirs(OUT, exist_ok=True)
f0 = int(opt["--from"] or 1); f1 = int(opt["--to"] or NF); st = int(opt["--step"])
frames = [int(x) for x in opt["--frames"].split(",")] if opt["--frames"] else list(range(f0, f1 + 1, st))
anchors = {}
apath = os.path.join(OUT, "anchors.json")
if os.path.exists(apath): anchors = json.load(open(apath))
# anchors for every frame (cheap), whatever subset is rendered
for f in range(1, NF + 1):
    apply((f - 1) / FPS); bpy.context.view_layer.update()
    row = {}
    for k, p in ANCH.items():
        v = world_to_camera_view(sc, cam, Vector(p)); row[k] = [round(v.x * W, 1), round((1 - v.y) * H, 1), round(v.z, 2)]
    anchors[str(f)] = row
json.dump(anchors, open(apath, "w"))
t_start = time.time()
for f in frames:
    apply((f - 1) / FPS); sc.frame_set(f); apply((f - 1) / FPS)
    sc.render.filepath = os.path.join(OUT, f"f_{f:04d}.jpg")
    bpy.ops.render.render(write_still=True)
    print(f"ARK frame {f}/{NF} {time.time() - t_start:.1f}s", flush=True)
json.dump({"frames": NF, "fps": FPS, "duration": DUR, "render_s": round(time.time() - t_start, 1)},
          open(os.path.join(OUT, "render_info.json"), "w"), indent=1)
