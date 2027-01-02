"""3D "Methuselah died the year of the Flood" Short renderer (Blender Eevee, headless, $0), for
episodes/pillars/p008_methuselah. Two towers in the pillars' look (dusk plain, gold and coloured blocks), 1 year =
data.json "m_per_year" metres (default 0.06):
  left tower, stacked:  Methuselah's 187 years to Lamech (Gen 5:25, gold) + Lamech's 182 years to Noah (5:28-29, teal)
                        + Noah's 600 years to the Flood (7:6, blue) = 969
  right tower:          all the days of Methuselah, 969 years (5:27, gold)
They end at the same height; a gold line marks the Flood year and the water rises to it.
All text is drawn later in 2D by tools/pillars/noahyear_finish.py at the screen points exported to anchors.json.

usage: blender -b -P tools/pillars/methuselah.py -- DATA.json OUTDIR [--from F] [--to F] [--step N] [--frames 1,90]
       [--scale 0.5] [--samples 8]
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
EV = D["events"]
S = D.get("m_per_year", 0.06)
Y1, Y2, Y3 = 187, 182, 600              # Gen 5:25; 5:28-29; 7:6
TOTAL = Y1 + Y2 + Y3                    # 969 = Gen 5:27
assert TOTAL == 969
HT = TOTAL * S
TW = D.get("tower_w", 9.0); XL, XR = -D.get("tower_dx", 7.5), D.get("tower_dx", 7.5)


def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


def smooth(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a))); return t * t * (3 - 2 * t)


bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.resolution_percentage = int(float(opt["--scale"]) * 100)
sc.render.fps = FPS
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 92
ee = sc.eevee
ee.taa_render_samples = int(opt["--samples"])
ee.use_gtao, ee.gtao_distance, ee.gtao_factor = True, 2.0, 1.0
ee.use_bloom, ee.bloom_threshold, ee.bloom_intensity, ee.bloom_radius = True, 1.0, 0.06, 6.0
ee.use_ssr = True; ee.use_soft_shadows = True
ee.shadow_cascade_size = "2048"; ee.shadow_cube_size = "512"
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"
sc.view_settings.exposure = D.get("exposure", 0.2)

FOG_COL, FOG_D = srgb("#c98a74"), 0.0011


def add_fog(m, dens=1.0):
    nt = m.node_tree; out = nt.nodes["Material Output"]; src = out.inputs["Surface"].links[0].from_socket
    cd = nt.nodes.new("ShaderNodeCameraData")
    m1 = nt.nodes.new("ShaderNodeMath"); m1.operation = "MULTIPLY"; m1.inputs[1].default_value = -FOG_D * dens
    nt.links.new(cd.outputs["View Distance"], m1.inputs[0])
    ex = nt.nodes.new("ShaderNodeMath"); ex.operation = "EXPONENT"; nt.links.new(m1.outputs[0], ex.inputs[0])
    inv = nt.nodes.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
    nt.links.new(ex.outputs[0], inv.inputs[1])
    em = nt.nodes.new("ShaderNodeEmission"); em.inputs["Color"].default_value = FOG_COL
    mx = nt.nodes.new("ShaderNodeMixShader")
    nt.links.new(inv.outputs[0], mx.inputs[0]); nt.links.new(src, mx.inputs[1]); nt.links.new(em.outputs[0], mx.inputs[2])
    nt.links.new(mx.outputs[0], out.inputs["Surface"])


def mat(name, color, rough=0.5, metal=0.0, emit=None, estr=0.0, noise_col=None, bump=0.0, nscale=6.0, fog=True):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = color; b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if emit:
        b.inputs["Emission Color"].default_value = emit; b.inputs["Emission Strength"].default_value = estr
    if noise_col or bump:
        tc = nt.nodes.new("ShaderNodeTexCoord"); nz = nt.nodes.new("ShaderNodeTexNoise")
        nz.inputs["Scale"].default_value = nscale; nz.inputs["Detail"].default_value = 8
        nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
        if noise_col:
            ramp = nt.nodes.new("ShaderNodeValToRGB")
            ramp.color_ramp.elements[0].color = noise_col[0]; ramp.color_ramp.elements[1].color = noise_col[1]
            ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[1].position = 0.35, 0.68
            nt.links.new(nz.outputs["Fac"], ramp.inputs["Fac"]); nt.links.new(ramp.outputs["Color"], b.inputs["Base Color"])
        if bump:
            bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = bump; bp.inputs["Distance"].default_value = 0.05
            nt.links.new(nz.outputs["Fac"], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    if fog: add_fog(m)
    return m


M_GOLD = mat("gold", srgb("#e9b949"), 0.28, 1.0, emit=srgb("#f2c14e"), estr=0.25)
M_TEAL = mat("teal", srgb("#2fb0a6"), 0.3, 0.5, emit=srgb("#2f9e96"), estr=0.35)
M_BLUE = mat("blue", srgb("#4a7ad0"), 0.3, 0.5, emit=srgb("#3f6fc4"), estr=0.35)
M_RIM = mat("rim", srgb("#fff1c4"), 0.3, 0.0, emit=srgb("#ffe39a"), estr=4.0, fog=False)
M_LINE = mat("line", srgb("#ffd36b"), 0.3, 0.0, emit=srgb("#ffd36b"), estr=7.0, fog=False)
M_STONE = mat("plinth", srgb("#6c5a4a"), 0.85, 0.0, noise_col=(srgb("#5a4a3c"), srgb("#7d6a57")), bump=0.3, nscale=1.5)
M_SAND = mat("sand", srgb("#a77a4c"), 0.92, 0.0, noise_col=(srgb("#8a6038"), srgb("#b98d5c")), bump=0.35, nscale=0.08)
M_DUNE = mat("dune", srgb("#6e4a3a"), 0.95, 0.0)
M_SEA = bpy.data.materials.new("sea"); M_SEA.use_nodes = True
_nt = M_SEA.node_tree; _b = _nt.nodes["Principled BSDF"]
_b.inputs["Roughness"].default_value = 0.2; _b.inputs["Specular IOR Level"].default_value = 0.6
_tc = _nt.nodes.new("ShaderNodeTexCoord"); _nz = _nt.nodes.new("ShaderNodeTexNoise"); _nz.noise_dimensions = "4D"
_nz.inputs["Scale"].default_value = 0.5; _nz.inputs["Detail"].default_value = 6; _nt.links.new(_tc.outputs["Object"], _nz.inputs["Vector"])
SEA_W = _nz.inputs["W"]
_bp = _nt.nodes.new("ShaderNodeBump"); _bp.inputs["Strength"].default_value = 0.4; _bp.inputs["Distance"].default_value = 0.25
_nt.links.new(_nz.outputs["Fac"], _bp.inputs["Height"]); _nt.links.new(_bp.outputs["Normal"], _b.inputs["Normal"])
_fr = _nt.nodes.new("ShaderNodeLayerWeight"); _fr.inputs["Blend"].default_value = 0.35
_cr = _nt.nodes.new("ShaderNodeValToRGB"); _cr.color_ramp.elements[0].color = srgb("#12333d"); _cr.color_ramp.elements[1].color = srgb("#5a8290")
_nt.links.new(_fr.outputs["Facing"], _cr.inputs["Fac"]); _nt.links.new(_cr.outputs["Color"], _b.inputs["Base Color"])
add_fog(M_SEA, 0.7)

# ---- world: dusk gradient + sun glow + clouds (as tools/pillars/ark.py) ---------------------------------------------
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
mx0 = wn.new("ShaderNodeMath"); mx0.operation = "MAXIMUM"; mx0.inputs[1].default_value = 0.0; wl.new(dot.outputs["Value"], mx0.inputs[0])
pw = wn.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 6.0; wl.new(mx0.outputs[0], pw.inputs[0])
glow = wn.new("ShaderNodeMix"); glow.data_type = "RGBA"; glow.blend_type = "ADD"
wl.new(pw.outputs[0], glow.inputs["Factor"]); wl.new(ramp.outputs["Color"], glow.inputs[6]); glow.inputs[7].default_value = srgb("#ffc77a")
cn = wn.new("ShaderNodeTexNoise"); cn.inputs["Scale"].default_value = 2.2; cn.inputs["Detail"].default_value = 6
cm = wn.new("ShaderNodeMapping"); cm.inputs["Scale"].default_value = (1.0, 1.0, 9.0)
wl.new(tc.outputs["Generated"], cm.inputs[0]); wl.new(cm.outputs[0], cn.inputs["Vector"]); CLOUD_OFF = cm.inputs["Location"]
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
wl.new(cloud.outputs[2], bg.inputs["Color"])


def look_rot(direction): return direction.to_track_quat("-Z", "Y").to_euler()


SUN_DIR = Vector((-0.55, -0.62, 0.62)).normalized()
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sc.collection.objects.link(sun)
sun.data.energy, sun.data.color, sun.data.angle = 3.6, (1.0, 0.78, 0.55), math.radians(2)
sun.rotation_euler = look_rot(-SUN_DIR); sun.data.shadow_cascade_max_distance = 300
rim = bpy.data.objects.new("rim", bpy.data.lights.new("rim", "SUN")); sc.collection.objects.link(rim)
rim.data.energy, rim.data.color = 1.2, (1.0, 0.72, 0.45); rim.rotation_euler = look_rot(-GLOW_DIR); rim.data.use_shadow = False
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "SUN")); sc.collection.objects.link(fill)
fill.data.energy, fill.data.color = 0.6, (0.55, 0.62, 1.0)
fill.rotation_euler = look_rot(-Vector((0.3, -1, 0.8)).normalized()); fill.data.use_shadow = False


def add(obj, m=None):
    sc.collection.objects.link(obj)
    if m: obj.data.materials.append(m)
    return obj


def box(name, sx, sy, sz, loc, m, bevel=0.0, segs=2):
    """A box with its origin at the middle of its bottom face (so scale.z grows it upward)."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * sx, v.co.y * sy, v.co.z * sz + sz / 2))
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = add(bpy.data.objects.new(name, me), m); o.location = loc
    if bevel:
        bv = o.modifiers.new("bevel", "BEVEL"); bv.width = bevel; bv.segments = segs; bv.limit_method = "ANGLE"
    return o


def grid(name, x0, x1, y0, y1, nx, ny, fz, m):
    xs = [x0 + (x1 - x0) * i / nx for i in range(nx + 1)]; ys = [y0 + (y1 - y0) * j / ny for j in range(ny + 1)]
    verts = [(x, y, fz(x, y) if fz else 0.0) for y in ys for x in xs]
    faces = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    return add(bpy.data.objects.new(name, me), m)


def dunes(x, y):
    r = math.hypot(x / 1.2, y - 20)
    lane = smooth(90, 300, r)
    n = noise.noise(Vector((x * 0.004, y * 0.005, 0.3))) * 0.6 + noise.noise(Vector((x * 0.012, y * 0.014, 1.7))) * 0.25
    ridge = 1 - abs(noise.noise(Vector((x * 0.003 + 3, y * 0.007, 5.1))))
    return lane * (8 + 20 * n + 22 * ridge ** 3) - 0.05


grid("ground", -900, 900, -600, 1100, 200, 190, dunes, M_SAND)
grid("mountains", -3000, 3000, 1000, 1400, 200, 10,
     lambda x, y: max(0, (y - 1050) / 300) ** 0.7 * (120 + 160 * noise.noise(Vector((x * 0.0015, 0.4, 0.2))) + 140 * (1 - abs(noise.noise(Vector((x * 0.0022 + 11, 1.3, 4.0))))) ** 2) - 5, M_DUNE)

# ---- towers ----------------------------------------------------------------------------------------------------
box("plinth_l", TW + 3, TW + 3, 0.8, (XL, 0, 0), M_STONE, bevel=0.15)
box("plinth_r", TW + 3, TW + 3, 0.8, (XR, 0, 0), M_STONE, bevel=0.15)
Z0 = 0.8
SEGS = []   # (object, rim, start_year, years)
for nm, m, y0, yrs in (("seg1", M_GOLD, 0, Y1), ("seg2", M_TEAL, Y1, Y2), ("seg3", M_BLUE, Y1 + Y2, Y3)):
    o = box(nm, TW, TW, yrs * S, (XL, 0, Z0 + y0 * S), m, bevel=0.12)
    rm = box(nm + "_rim", TW + 0.5, TW + 0.5, 0.25, (XL, 0, Z0 + (y0 + yrs) * S - 0.12), M_RIM, bevel=0.05)
    SEGS.append((o, rm, y0, yrs))
RT = box("life", TW, TW, HT, (XR, 0, Z0), M_GOLD, bevel=0.12)
RT_RIM = box("life_rim", TW + 0.5, TW + 0.5, 0.25, (XR, 0, Z0 + HT - 0.12), M_RIM, bevel=0.05)
LW = 2 * (XR - XL) + TW + 12
FLINES = [box("flood_line", LW, 0.35, 0.35, (0, yy, Z0 + HT - 0.17), M_LINE) for yy in (-TW / 2 - 0.6, TW / 2 + 0.6)]
SEA = grid("sea", -160, 160, -160, 160, 80, 80, None, M_SEA)
FAR = grid("farsea", -3000, 3000, -3000, 3000, 1, 1, None, M_SEA)
_SV = [(v.co.x, v.co.y) for v in SEA.data.vertices]

ANCH = {"seg1": (XL, -TW / 2, Z0 + Y1 * S), "seg2": (XL, -TW / 2, Z0 + (Y1 + Y2) * S), "seg3": (XL, -TW / 2, Z0 + HT),
        "life": (XR, -TW / 2, Z0 + HT), "line": (0, -TW / 2 - 0.6, Z0 + HT),
        "mid1": (XL, -TW / 2, Z0 + Y1 * S / 2), "mid2": (XL, -TW / 2, Z0 + (Y1 + Y2 / 2) * S),
        "mid3": (XL, -TW / 2, Z0 + (Y1 + Y2 + Y3 / 2) * S), "lifemid": (XR, -TW / 2, Z0 + HT / 2)}

cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24 * 1.25
cam.data.clip_start, cam.data.clip_end = 0.3, 7000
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


def grow(t):
    """Years shown on the left stack and on the right tower. The hook (t < hook_end) shows the right tower complete
    and the water rising beside it; the stack is built afterwards, one generation per narration beat."""
    left = Y1 * smooth(EV["g1"], EV["g1_end"], t) + Y2 * smooth(EV["g2"], EV["g2_end"], t) + Y3 * smooth(EV["g3"], EV["g3_end"], t)
    if t < EV["hook_end"]: return 0.0, TOTAL
    return left, TOTAL * smooth(EV["life"], EV["life_end"], t)


def water(t):
    if t < EV["hook_end"]: return Z0 + HT * (0.25 + 0.75 * smooth(EV["hook_w0"], EV["hook_w1"], t))
    return Z0 + HT * smooth(EV["flood0"], EV["flood1"], t) - 2.0 * (1 - smooth(EV["flood0"], EV["flood0"] + 0.4, t))


def apply(t, full=True):
    left, right = grow(t)
    for o, rm, y0, yrs in SEGS:
        k = max(0.0, min(1.0, (left - y0) / yrs))
        o.scale = (1, 1, max(k, 1e-3)); o.hide_render = k <= 0.002
        rm.location.z = Z0 + (y0 + yrs * k) * S - 0.12; rm.hide_render = k <= 0.002
    k = right / TOTAL
    RT.scale = (1, 1, max(k, 1e-3)); RT.hide_render = k <= 0.002
    RT_RIM.location.z = Z0 + HT * k - 0.12; RT_RIM.hide_render = k <= 0.002
    ln = smooth(0.0, 0.5, t) if t < EV["hook_end"] else smooth(EV["line"], EV["line"] + 0.6, t)
    for o in FLINES: o.scale = (max(ln, 1e-3), 1, 1); o.hide_render = ln <= 0.002
    wz = water(t)
    if full:
        co = []
        for x, y in _SV: co += (x, y, wz + 0.35 * (math.sin(0.11 * x + 0.05 * y - 1.4 * t) + 0.5 * math.sin(0.07 * x - 0.13 * y - 1.9 * t)))
        SEA.data.vertices.foreach_set("co", co); SEA.data.update()
    SEA.hide_render = FAR.hide_render = wz < 0.05
    FAR.location.z = wz; SEA_W.default_value = t * 0.3
    CLOUD_OFF.default_value = (0.004 * t, 0.002 * t, 0.0)
    pos, tgt, lens = cam_at(t)
    cam.location = pos; cam.rotation_euler = (tgt - pos).normalized().to_track_quat("-Z", "Y").to_euler(); cam.data.lens = lens


os.makedirs(OUT, exist_ok=True)
f0 = int(opt["--from"] or 1); f1 = int(opt["--to"] or NF); st = int(opt["--step"])
frames = [int(x) for x in opt["--frames"].split(",")] if opt["--frames"] else list(range(f0, f1 + 1, st))
apath = os.path.join(OUT, "anchors.json")
anchors = json.load(open(apath)) if os.path.exists(apath) else {}
for f in range(1, NF + 1):
    apply((f - 1) / FPS, full=False); bpy.context.view_layer.update()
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
    print(f"METH frame {f}/{NF} {time.time() - t_start:.1f}s", flush=True)
json.dump({"frames": NF, "fps": FPS, "duration": DUR, "render_s": round(time.time() - t_start, 1)},
          open(os.path.join(OUT, "render_info.json"), "w"), indent=1)
