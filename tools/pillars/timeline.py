"""3D lifespan timeline Short renderer (Blender Eevee, headless, $0), for episodes/pillars/p007_adam_to_abraham.
Same tooling as tools/pillars/covenant.py (Hermite camera shots, anchors.json for the 2D labels drawn later by
tools/pillars/long_finish.py). A wall of glowing bars, one row per man, years along x (1 m = 100 years, year 0 =
Adam's creation), on a dark glossy floor. Each bar grows from birth to death at its event time.

Years (data.json "people"): the Hebrew (Masoretic) ages of Genesis 5 and 11 as read in the WEB, summed as a
continuous chain; see episodes/pillars/p007_adam_to_abraham/sources.md for the arithmetic.

usage: blender -b -P tools/pillars/timeline.py -- DATA.json OUTDIR [--from F] [--to F] [--step N] [--frames 1,90]
       [--scale 0.5] [--samples 8] [--anchors]
"""
import bpy, bmesh, json, math, os, sys, time
from mathutils import Vector
from bpy_extras.object_utils import world_to_camera_view

argv = sys.argv[sys.argv.index("--") + 1:]
DATA, OUT = argv[0], argv[1]
opt = {"--frames": None, "--from": None, "--to": None, "--step": "1", "--scale": "1", "--samples": "8"}
for i, a in enumerate(argv):
    if a in opt: opt[a] = argv[i + 1]
D = json.load(open(DATA))
W, H, FPS, DUR = D.get("w", 1080), D.get("h", 1920), D.get("fps", 30), D["duration"]
NF = int(round(DUR * FPS))
YS = 0.01                       # metres per year
ROW0, ROWD = 11.0, 0.55         # z of the first row, row spacing
BH, BD = 0.34, 0.26             # bar height, depth


def srgb(h):
    h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
    return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)


def smooth(a, b, x):
    t = min(1.0, max(0.0, (x - a) / (b - a))); return t * t * (3 - 2 * t)


def keyed(t, keys, dur=0.9, v0=0.0):
    """keys: [[t_i, v_i], ...]; from t_i the value eases to v_i over `dur` seconds."""
    v = v0
    for k in keys:
        if t < k[0]: break
        v = v + (k[1] - v) * smooth(k[0], k[0] + (k[2] if len(k) > 2 else dur), t)
    return v


bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
sc.render.engine = "BLENDER_EEVEE"
sc.render.resolution_x, sc.render.resolution_y = W, H
sc.render.resolution_percentage = int(float(opt["--scale"]) * 100)
sc.render.fps = FPS
sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 92
ee = sc.eevee
ee.taa_render_samples = int(opt["--samples"])
ee.use_gtao = False
ee.use_bloom, ee.bloom_threshold, ee.bloom_intensity, ee.bloom_radius = True, 0.8, 0.08, 6.0
ee.use_ssr = True; ee.use_soft_shadows = False
ee.use_motion_blur = False
sc.view_settings.view_transform = D.get("view", "Standard"); sc.view_settings.look = "None"
sc.view_settings.exposure = D.get("exposure", 0.0)


def emat(name, color, strength, base=None, rough=0.4, alpha=None):
    m = bpy.data.materials.new(name); m.use_nodes = True; b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = base or color; b.inputs["Roughness"].default_value = rough
    b.inputs["Emission Color"].default_value = color; b.inputs["Emission Strength"].default_value = strength
    if alpha is not None:
        b.inputs["Alpha"].default_value = alpha; m.blend_method = "BLEND"; m.shadow_method = "NONE"; m.show_transparent_back = False
    return m, b


# world: navy, a little lighter near the horizon (data.json "sky"; brighter from 2026-12-17)
world = bpy.data.worlds.new("w"); sc.world = world; world.use_nodes = True
wn = world.node_tree.nodes; wl = world.node_tree.links
tc = wn.new("ShaderNodeTexCoord"); sep = wn.new("ShaderNodeSeparateXYZ"); wl.new(tc.outputs["Generated"], sep.inputs[0])
ramp = wn.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
SKY = D.get("sky", ["#0d1430", "#03050d"])        # [near the horizon, overhead]
cr.elements[0].position, cr.elements[0].color = 0.0, srgb(SKY[0])
cr.elements[1].position, cr.elements[1].color = 0.55, srgb(SKY[1])
wl.new(sep.outputs["Z"], ramp.inputs["Fac"]); wl.new(ramp.outputs["Color"], wn["Background"].inputs["Color"])

# glossy dark floor
mf = bpy.data.materials.new("floor"); mf.use_nodes = True; fb = mf.node_tree.nodes["Principled BSDF"]
fb.inputs["Base Color"].default_value = srgb(D.get("floor", "#0a0d18")); fb.inputs["Roughness"].default_value = 0.22; fb.inputs["Metallic"].default_value = 0.3


def add(obj, m=None):
    sc.collection.objects.link(obj)
    if m: obj.data.materials.append(m)
    return obj


def box(name, sx, sy, sz, loc, m, bevel=0.0):
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * sx + sx / 2, v.co.y * sy, v.co.z * sz))   # origin at the left end
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    o = add(bpy.data.objects.new(name, me), m); o.location = loc
    if bevel:
        bv = o.modifiers.new("bevel", "BEVEL"); bv.width = bevel; bv.segments = 3; bv.limit_method = "ANGLE"
    return o


P = D["people"]
NROW = max(p["row"] for p in P) + 1
ZBOT = ROW0 - ROWD * (NROW - 1) - 0.8
add(bpy.data.objects.new("floor", bpy.data.meshes.new("floor")), mf)
box("floor", 80, 80, 0.1, (-30, 20, ZBOT - 0.05), mf)

# century grid lines behind the bars, and a dim rail per row
mg, gb = emat("grid", srgb("#6f7fb0"), 0.5, base=srgb("#20283f"))
GRID = []
for y in range(0, 2300, 100):
    o = box("grid", 0.012, 0.012, (ROW0 - ZBOT) + 0.6, (y * YS - 0.006, 0.25, (ROW0 + ZBOT) / 2 + 0.3), mg)
    GRID.append((o, y))
BARS = []
for p in P:
    z = ROW0 - ROWD * p["row"]
    m, b = emat("bar_" + p["name"], srgb(p.get("color", "#f2c14e")), 2.0, base=srgb(p.get("color", "#f2c14e")), rough=0.35)
    o = box("bar_" + p["name"], (p["death"] - p["birth"]) * YS, BD, BH, (p["birth"] * YS, 0, z), m, bevel=0.03)
    cap = box("cap_" + p["name"], 0.03, BD + 0.06, BH + 0.12, (p["birth"] * YS - 0.015, 0, z), m)
    BARS.append((p, o, cap, b, z))

# vertical year markers (full height), overlap boxes, flood sheet
MARK = []
for mk in D["markers"]:
    m, b = emat("mk", srgb(mk.get("color", "#fff1c8")), mk.get("strength", 2.5))
    z0 = ROW0 - ROWD * mk.get("row1", NROW - 1) - 0.35; z1 = ROW0 - ROWD * mk.get("row0", 0) + 0.35
    o = box("mk", mk.get("w", 0.03), 0.05, z1 - z0, (mk["year"] * YS - mk.get("w", 0.03) / 2, -0.2, (z0 + z1) / 2), m)
    MARK.append((mk, o, b))
OVL = []
for ov in D["overlaps"]:
    m, b = emat("ov", srgb(ov.get("color", "#ffd36b")), 1.0, alpha=0.35)
    z0 = ROW0 - ROWD * ov["row1"] - 0.3; z1 = ROW0 - ROWD * ov["row0"] + 0.3
    o = box("ov", (ov["y1"] - ov["y0"]) * YS, BD + 0.2, z1 - z0, (ov["y0"] * YS, 0, (z0 + z1) / 2), m)
    OVL.append((ov, o, b))

ANCH = {}
for p, o, cap, b, z in BARS:
    ANCH[p["name"] + "_s"] = (p["birth"] * YS, -0.15, z + BH / 2 + 0.05)
    ANCH[p["name"] + "_e"] = (p["death"] * YS, -0.15, z + BH / 2 + 0.05)
    ANCH[p["name"] + "_m"] = ((p["birth"] + p["death"]) / 2 * YS, -0.15, z + BH / 2 + 0.05)
for i, mk in enumerate(D["markers"]):
    ANCH["mk%d" % i] = (mk["year"] * YS, -0.2, ROW0 - ROWD * mk.get("row0", 0) + 0.4)
    ANCH["mkb%d" % i] = (mk["year"] * YS, -0.2, ROW0 - ROWD * mk.get("row1", NROW - 1) - 0.4)
for i, ov in enumerate(D["overlaps"]):
    ANCH["ov%d" % i] = ((ov["y0"] + ov["y1"]) / 2 * YS, -0.2, ROW0 - ROWD * ov["row0"] + 0.45)
for y in range(0, 2300, 500):
    ANCH["yr%d" % y] = (y * YS, 0.2, ZBOT + 0.2)

cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24 * 1.25
cam.data.clip_start, cam.data.clip_end = 0.05, 400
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


def win(t, spans, fi=0.5, fo=0.5):
    v = 0.0
    for a, b in spans: v = max(v, smooth(a, a + fi, t) * (1 - smooth(b - fo, b, t)))
    return v


def apply(t):
    pos, tgt, lens = cam_at(t)
    cam.location = pos; cam.rotation_euler = (tgt - pos).normalized().to_track_quat("-Z", "Y").to_euler(); cam.data.lens = lens
    for p, o, cap, b, z in BARS:
        g = keyed(t, p["grow"], dur=p.get("grow_dur", 1.2))
        o.scale = (max(g, 1e-3), 1, 1); o.hide_render = g < 0.003
        cap.hide_render = keyed(t, p["grow"], dur=0.2) < 0.003
        b.inputs["Emission Strength"].default_value = keyed(t, p.get("glow", []), dur=0.6, v0=p.get("glow0", 1.6))
    for y_o, y in GRID:
        o, yr = y_o, y
        o.hide_render = not (win(t, D["grid_on"]) > 0.5 or False)
    for mk, o, b in MARK:
        k = win(t, mk["on"], 0.4, 0.4); o.hide_render = k < 0.01
        o.scale = (1, 1, max(k, 1e-3))
    for ov, o, b in OVL:
        k = win(t, ov["on"], 0.5, 0.5); o.hide_render = k < 0.01
        b.inputs["Alpha"].default_value = 0.35 * k; b.inputs["Emission Strength"].default_value = 1.0 * k


os.makedirs(OUT, exist_ok=True)
f0 = int(opt["--from"] or 1); f1 = int(opt["--to"] or NF); stp = int(opt["--step"])
frames = [int(x) for x in opt["--frames"].split(",")] if opt["--frames"] else list(range(f0, f1 + 1, stp))
if not os.path.exists(os.path.join(OUT, "anchors.json")) or "--anchors" in argv:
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
    print(f"TL frame {f}/{NF} {time.time() - t_start:.1f}s", flush=True)
