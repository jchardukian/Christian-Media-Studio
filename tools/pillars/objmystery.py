"""3D "object mystery" Short renderer (Blender Eevee, headless, $0), 2027-01-01, for
  episodes/pillars/p010_goliath_armor  (data.json "scene": "goliath"): How heavy was Goliath's armor? (1 Samuel 17:5-7)
  episodes/pillars/p011_bronze_sea     (data.json "scene": "sea"):     Solomon's bronze Sea (1 Kings 7:23-26; 2 Chr 4:6)
Modelled on p006 (the Ark of the Covenant, 77.5% stayed to watch) and p008 (Methuselah, 25.8 s): world, lights, fog and
camera keys as tools/pillars/methuselah.py; the 2D text is drawn later by tools/pillars/noahyear_finish.py at the screen
points written to anchors.json.

1 Blender unit = 1 m.
  goliath: a balance scale. Left pan: the spear head (600 shekels ~ 6.8 kg ~ 15 lb), then the coat of mail on a stand
           (5,000 shekels ~ 57 kg ~ 125 lb, at ~11.4 g a shekel). Right pan: 15-lb bowling balls (1, then 8). The beam's
           tilt follows the weights (8 balls = 120 lb < 125 lb, so it stays a little down on the coat side). The helmet and
           shin armor (weights not given) sit on a block beside it, off the scale. Then five smooth stones and a sling.
  sea:     the Sea at 18 in a cubit: 10 cubits brim to brim (4.57 m), 5 high (2.29 m), a hand width thick (~7.5 cm),
           two rows of buds under the brim, on 12 oxen (3 facing each way, hindquarters inward); a 6-ft man for scale.
The shapes (coat, helmet, spear head, oxen, the bowl's curve, the temple behind) are illustration, not reconstruction.

usage: blender -b -P tools/pillars/objmystery.py -- DATA.json OUTDIR [--from F] [--to F] [--step N] [--frames 1,90]
       [--scale 0.6] [--samples 6]
"""
import bpy, bmesh, json, math, os, sys, time
from mathutils import Vector, noise
from bpy_extras.object_utils import world_to_camera_view

argv = sys.argv[sys.argv.index("--") + 1:]
DATA, OUT = argv[0], argv[1]
opt = {"--frames": None, "--from": None, "--to": None, "--step": "1", "--scale": "1", "--samples": "6"}
for i, a in enumerate(argv):
    if a in opt: opt[a] = argv[i + 1]
D = json.load(open(DATA))
W, H, FPS, DUR = D.get("w", 1080), D.get("h", 1920), D.get("fps", 30), D["duration"]
NF = int(round(DUR * FPS))
EV = D["events"]; SCENE = D["scene"]
FT, IN = 0.3048, 0.0254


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
ee.use_gtao, ee.gtao_distance, ee.gtao_factor = True, 1.0, 1.0
ee.use_bloom, ee.bloom_threshold, ee.bloom_intensity, ee.bloom_radius = True, 1.0, 0.05, 6.0
ee.use_ssr = True; ee.use_soft_shadows = True
ee.shadow_cascade_size = "2048"; ee.shadow_cube_size = "512"
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"
sc.view_settings.exposure = D.get("exposure", 0.3)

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


def mat(name, color, rough=0.5, metal=0.0, emit=None, estr=0.0, noise_col=None, bump=0.0, nscale=6.0, fog=True, coat=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = color; b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if coat: b.inputs["Coat Weight"].default_value = coat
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


def scale_mail(name, c0, c1, rows=60.0):
    """Bronze scale mail: small Voronoi cells (object space) as raised scales, darker at the edges."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Metallic"].default_value = 1.0; b.inputs["Roughness"].default_value = 0.36
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.0, 1.6, 0.7)
    vo = nt.nodes.new("ShaderNodeTexVoronoi"); vo.feature = "F1"; vo.inputs["Scale"].default_value = rows
    nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], vo.inputs["Vector"])
    rp = nt.nodes.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].color = c1; rp.color_ramp.elements[1].color = srgb("#4a2c12")
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = 0.25, 0.95
    nt.links.new(vo.outputs["Distance"], rp.inputs["Fac"]); nt.links.new(rp.outputs["Color"], b.inputs["Base Color"])
    inv = nt.nodes.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
    nt.links.new(vo.outputs["Distance"], inv.inputs[1])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.7; bp.inputs["Distance"].default_value = 0.01
    nt.links.new(inv.outputs[0], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    add_fog(m); return m


M_BRONZE = mat("bronze", srgb("#b8793f"), 0.3, 1.0, noise_col=(srgb("#a5672f"), srgb("#d29a5a")), bump=0.05, nscale=9)
M_BRONZE_D = mat("bronze_dark", srgb("#8c5a2c"), 0.42, 1.0, noise_col=(srgb("#7a4c24"), srgb("#a8703c")), bump=0.08, nscale=7)
M_IRON = mat("iron", srgb("#55575c"), 0.42, 1.0, noise_col=(srgb("#3d3e42"), srgb("#6c6e73")), bump=0.15, nscale=20)
M_WOOD = mat("wood", srgb("#6b4a2f"), 0.7, 0.0, noise_col=(srgb("#553822"), srgb("#80593a")), bump=0.2, nscale=4)
M_STONE = mat("plinth", srgb("#8a7a66"), 0.85, 0.0, noise_col=(srgb("#76665a"), srgb("#a39079")), bump=0.3, nscale=1.5)
M_SAND = mat("sand", srgb("#a77a4c"), 0.92, 0.0, noise_col=(srgb("#8a6038"), srgb("#b98d5c")), bump=0.35, nscale=0.08)
M_DUNE = mat("dune", srgb("#6e4a3a"), 0.95, 0.0)
M_FIG = mat("fig", srgb("#b9c4d6"), 0.55, 0.0)
M_ROBE = mat("robe", srgb("#ece4d2"), 0.8, 0.0)
M_LINE = mat("line", srgb("#ffd36b"), 0.3, 0.0, emit=srgb("#ffd36b"), estr=7.0, fog=False)
M_PEBBLE = mat("pebble", srgb("#9a968e"), 0.45, 0.0, noise_col=(srgb("#85817a"), srgb("#b5b1a8")), nscale=12)
M_LEATHER = mat("leather", srgb("#5a3a22"), 0.75, 0.0, noise_col=(srgb("#4a2e1a"), srgb("#6e4a2e")), bump=0.2, nscale=30)
M_HOLE = mat("hole", srgb("#050505"), 0.9, 0.0, fog=False)
M_BALLS = [mat(f"ball{i}", srgb(c), 0.12, 0.0, coat=1.0, noise_col=(srgb(c), srgb(c2)), nscale=3)
           for i, (c, c2) in enumerate((("#7a1620", "#b8323a"), ("#1c3f8a", "#3b6fd0"), ("#5a1f73", "#8e44b0"), ("#0f5a52", "#1f9a8a"),
                                        ("#8a4a12", "#c97a28"), ("#25262b", "#4a4c55"), ("#7a1620", "#c2455a"), ("#1c3f8a", "#2aa0c8"),
                                        ("#5a1f73", "#c05a9a")))]
M_SEA = bpy.data.materials.new("sea"); M_SEA.use_nodes = True
_nt = M_SEA.node_tree; _b = _nt.nodes["Principled BSDF"]
_b.inputs["Roughness"].default_value = 0.08; _b.inputs["Specular IOR Level"].default_value = 0.7
_tc = _nt.nodes.new("ShaderNodeTexCoord"); _nz = _nt.nodes.new("ShaderNodeTexNoise"); _nz.noise_dimensions = "4D"
_nz.inputs["Scale"].default_value = 3.0; _nz.inputs["Detail"].default_value = 6; _nt.links.new(_tc.outputs["Object"], _nz.inputs["Vector"])
SEA_W = _nz.inputs["W"]
_bp = _nt.nodes.new("ShaderNodeBump"); _bp.inputs["Strength"].default_value = 0.25; _bp.inputs["Distance"].default_value = 0.05
_nt.links.new(_nz.outputs["Fac"], _bp.inputs["Height"]); _nt.links.new(_bp.outputs["Normal"], _b.inputs["Normal"])
_fr = _nt.nodes.new("ShaderNodeLayerWeight"); _fr.inputs["Blend"].default_value = 0.35
_cr = _nt.nodes.new("ShaderNodeValToRGB"); _cr.color_ramp.elements[0].color = srgb("#1d4a52"); _cr.color_ramp.elements[1].color = srgb("#7fb2bb")
_nt.links.new(_fr.outputs["Facing"], _cr.inputs["Fac"]); _nt.links.new(_cr.outputs["Color"], _b.inputs["Base Color"])
add_fog(M_SEA, 0.7)

# ---- world: dusk gradient + sun glow + clouds (as tools/pillars/methuselah.py) --------------------------------------
GLOW_DIR = Vector(D.get("glow_dir", (0.35, 0.93, 0.07))).normalized()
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


SUN_DIR = Vector(D.get("sun_dir", (-0.55, -0.62, 0.62))).normalized()
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sc.collection.objects.link(sun)
sun.data.energy, sun.data.color, sun.data.angle = D.get("sun_energy", 3.6), (1.0, 0.8, 0.58), math.radians(2)
sun.rotation_euler = look_rot(-SUN_DIR); sun.data.shadow_cascade_max_distance = 80
rim = bpy.data.objects.new("rim", bpy.data.lights.new("rim", "SUN")); sc.collection.objects.link(rim)
rim.data.energy, rim.data.color = 1.4, (1.0, 0.72, 0.45); rim.rotation_euler = look_rot(-GLOW_DIR); rim.data.use_shadow = False
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "SUN")); sc.collection.objects.link(fill)
fill.data.energy, fill.data.color = D.get("fill_energy", 0.9), (0.6, 0.66, 1.0)
fill.rotation_euler = look_rot(-Vector((0.3, -1, 0.8)).normalized()); fill.data.use_shadow = False


def add(obj, m=None):
    sc.collection.objects.link(obj)
    if m: obj.data.materials.append(m)
    return obj


def mesh_obj(name, bm, m, loc=(0, 0, 0), smooth_shade=True):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth_shade: me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    o = add(bpy.data.objects.new(name, me), m); o.location = loc; return o


def box(name, sx, sy, sz, loc, m, bevel=0.0, segs=2):
    """A box with its origin at the middle of its bottom face."""
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * sx, v.co.y * sy, v.co.z * sz + sz / 2))
    o = mesh_obj(name, bm, m, loc, smooth_shade=False)
    if bevel:
        bv = o.modifiers.new("bevel", "BEVEL"); bv.width = bevel; bv.segments = segs; bv.limit_method = "ANGLE"
    return o


def sph(name, m, loc, s, seg=24, rings=16):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=rings, radius=1.0)
    for v in bm.verts: v.co = Vector((v.co.x * s[0], v.co.y * s[1], v.co.z * s[2]))
    return mesh_obj(name, bm, m, loc)


def cyl(name, m, a, b, r, verts=16, r2=None):
    a, b = Vector(a), Vector(b); d = b - a
    bm = bmesh.new(); bmesh.ops.create_cone(bm, cap_ends=True, segments=verts, radius1=r, radius2=r if r2 is None else r2, depth=d.length)
    o = mesh_obj(name, bm, m, (a + b) / 2, smooth_shade=True)
    o.rotation_euler = d.to_track_quat("Z", "Y").to_euler(); return o


def lathe(name, prof, m, seg=64, loc=(0, 0, 0), close_bottom=True):
    """Surface of revolution of prof [(r, z), ...] (bottom to top) around Z."""
    bm = bmesh.new(); rings = []
    for r, z in prof:
        rings.append([bm.verts.new((r * math.cos(2 * math.pi * k / seg), r * math.sin(2 * math.pi * k / seg), z)) for k in range(seg)])
    for i in range(len(rings) - 1):
        for k in range(seg):
            bm.faces.new((rings[i][k], rings[i][(k + 1) % seg], rings[i + 1][(k + 1) % seg], rings[i + 1][k]))
    if close_bottom:
        c = bm.verts.new((0, 0, prof[0][1]))
        for k in range(seg): bm.faces.new((c, rings[0][(k + 1) % seg], rings[0][k]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(name, bm, m, loc)


def grid(name, x0, x1, y0, y1, nx, ny, fz, m):
    xs = [x0 + (x1 - x0) * i / nx for i in range(nx + 1)]; ys = [y0 + (y1 - y0) * j / ny for j in range(ny + 1)]
    verts = [(x, y, fz(x, y) if fz else 0.0) for y in ys for x in xs]
    faces = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    return add(bpy.data.objects.new(name, me), m)


def dunes(x, y):
    r = math.hypot(x / 1.2, y - 20)
    lane = smooth(60, 260, r)
    n = noise.noise(Vector((x * 0.004, y * 0.005, 0.3))) * 0.6 + noise.noise(Vector((x * 0.012, y * 0.014, 1.7))) * 0.25
    ridge = 1 - abs(noise.noise(Vector((x * 0.003 + 3, y * 0.007, 5.1))))
    return lane * (8 + 20 * n + 22 * ridge ** 3) - 0.05


grid("ground", -700, 700, -500, 900, 160, 160, dunes, M_SAND)
grid("mountains", -3000, 3000, 1000, 1400, 200, 10,
     lambda x, y: max(0, (y - 1050) / 300) ** 0.7 * (120 + 160 * noise.noise(Vector((x * 0.0015, 0.4, 0.2))) + 140 * (1 - abs(noise.noise(Vector((x * 0.0022 + 11, 1.3, 4.0))))) ** 2) - 5, M_DUNE)


def group(objs, parent):
    for o in objs: o.parent = parent
    return objs


def empty(name, loc=(0, 0, 0)):
    e = bpy.data.objects.new(name, None); sc.collection.objects.link(e); e.location = loc; return e


def standing(name, s, m, at, robe=None):
    """A faceless 6-ft mannequin (as tools/pillars/covenant.py); robe: a long tunic over it."""
    root = empty(name, at); parts = []
    def E(cz, hx, hy, hz, y=0.0):
        parts.append(sph(name + "_p", m, (y, 0, s - cz * s), (hy * s, hz * s, hx * s), seg=16, rings=10))
    E(0.062, 0.062, 0.05, 0.055); E(0.13, 0.03, 0.03, 0.03); E(0.25, 0.11, 0.105, 0.06)
    E(0.38, 0.08, 0.085, 0.052); E(0.48, 0.06, 0.095, 0.055)
    for sy in (-1, 1):
        E(0.63, 0.13, 0.042, 0.042, y=sy * 0.055 * s); E(0.85, 0.12, 0.032, 0.032, y=sy * 0.055 * s)
        E(0.975, 0.025, 0.028, 0.06, y=sy * 0.055 * s)
        E(0.30, 0.12, 0.028, 0.028, y=sy * 0.135 * s); E(0.50, 0.10, 0.024, 0.024, y=sy * 0.14 * s)
    if robe:
        parts.append(lathe(name + "_robe", [(0.24 * s / 1.83, 0.02), (0.2 * s / 1.83, 0.5 * s), (0.17 * s / 1.83, 0.8 * s), (0.08, 0.84 * s)], robe, seg=24))
    group(parts, root); return root


ANCH = {}          # name -> callable returning a world point (evaluated every frame)
HIDE = []          # (object list, visible(t) function)


def show(objs, vis):
    for o in objs:
        o.hide_render = not vis
        for c in o.children: c.hide_render = not vis


# =====================================================================================================================
if SCENE == "goliath":
    SHEKEL_G = D.get("shekel_g", 11.4)
    LB = 0.45359237
    COAT_LB = 5000 * SHEKEL_G / 1000 / LB          # ~125.7 lb
    SPEAR_LB = 600 * SHEKEL_G / 1000 / LB          # ~15.1 lb
    BALL_LB = 15.0
    assert round(5000 * SHEKEL_G / 1000) == 57 and round(600 * SHEKEL_G / 100) / 10 == 6.8
    assert 8 * BALL_LB < COAT_LB < 9 * BALL_LB and abs(SPEAR_LB - BALL_LB) < 0.5
    Z0 = 0.45
    box("platform", 7.5, 6.0, Z0, (0, 0, 0), M_STONE, bevel=0.06)
    box("step", 3.0, 0.8, Z0 * 0.5, (0, -3.3, 0), M_STONE, bevel=0.04)
    P = Vector((0, 0, Z0 + 2.45)); L = 1.6; HANG = 1.25; PAN_R = 0.62
    box("scale_base", 0.7, 0.7, 0.16, (0, 0, Z0), M_BRONZE_D, bevel=0.03)
    cyl("post", M_BRONZE_D, (0, 0, Z0 + 0.1), (0, 0, P.z + 0.05), 0.065, verts=20)
    sph("post_knob", M_BRONZE, (0, 0, P.z + 0.13), (0.09, 0.09, 0.09))
    beam = box("beam", 2 * L + 0.16, 0.09, 0.11, (0, 0, 0), M_BRONZE, bevel=0.02)
    for v in beam.data.vertices: v.co.z -= 0.055
    beam.location = P
    sph("pivot", M_BRONZE_D, tuple(P), (0.08, 0.13, 0.08))

    def pan(nm):
        root = empty(nm); parts = []
        parts.append(lathe(nm + "_dish", [(PAN_R, 0.06), (PAN_R * 0.93, 0.0), (PAN_R * 0.5, -0.04), (0.0, -0.045)], M_BRONZE, seg=48, close_bottom=False))
        parts[-1].modifiers.new("solid", "SOLIDIFY").thickness = 0.02
        parts.append(lathe(nm + "_rim", [(PAN_R + 0.02, 0.05), (PAN_R + 0.02, 0.075), (PAN_R - 0.02, 0.075), (PAN_R - 0.02, 0.05)], M_BRONZE_D, seg=48, close_bottom=False))
        for k in range(3):
            a = 2 * math.pi * k / 3 + math.pi / 2
            parts.append(cyl(nm + "_chain", M_BRONZE_D, (PAN_R * 0.95 * math.cos(a), PAN_R * 0.95 * math.sin(a), 0.07), (0, 0, HANG), 0.009, verts=6))
        parts.append(sph(nm + "_hook", M_BRONZE_D, (0, 0, HANG), (0.04, 0.04, 0.05)))
        for o in parts: o.location.z -= HANG
        group(parts, root); return root

    PAN_L, PAN_R_ = pan("panL"), pan("panR")

    # spear head (iron, leaf-shaped, lying on the left pan) and the coat of mail on its stand
    SPEAR = empty("spear")
    _sp = [sph("blade", M_IRON, (0.06, 0, 0.025), (0.3, 0.1, 0.022)),
           cyl("socket", M_IRON, (-0.42, 0, 0.035), (-0.2, 0, 0.03), 0.036, verts=16, r2=0.026),
           cyl("midrib", M_IRON, (-0.24, 0, 0.03), (0.32, 0, 0.03), 0.016, verts=8, r2=0.003)]
    group(_sp, SPEAR); SPEAR.parent = PAN_L; SPEAR.location = (0.05, 0, -HANG - 0.045); SPEAR.rotation_euler = (0, 0, math.radians(18))
    COAT = empty("coat")
    M_MAIL = scale_mail("mail", srgb("#a96d35"), srgb("#c98d4d"), rows=D.get("mail_rows", 26.0))
    _c = [cyl("stand_post", M_WOOD, (0, 0, 0.0), (0, 0, 1.62), 0.03, verts=10),
          cyl("stand_bar", M_WOOD, (-0.36, 0, 1.42), (0.36, 0, 1.42), 0.025, verts=10),
          box("stand_foot", 0.5, 0.5, 0.04, (0, 0, 0), M_WOOD)]
    # tunic: an elliptical lathe from hem to shoulders, with short sleeves
    tun = lathe("tunic", [(0.33, 0.45), (0.32, 0.6), (0.29, 0.85), (0.31, 1.1), (0.34, 1.3), (0.3, 1.42), (0.12, 1.47)], M_MAIL, seg=40, close_bottom=False)
    tun.scale = (1.0, 0.62, 1.0); tun.modifiers.new("solid", "SOLIDIFY").thickness = 0.02; _c.append(tun)
    for sx in (-1, 1):
        sl = cyl("sleeve", M_MAIL, (sx * 0.26, 0, 1.33), (sx * 0.47, 0, 1.15), 0.1, verts=16, r2=0.085); _c.append(sl)
    _c.append(cyl("belt", M_BRONZE_D, (0, 0, 0.86), (0, 0, 0.93), 0.295, verts=40)); _c[-1].scale = (1, 0.64, 1)
    group(_c, COAT); COAT.parent = PAN_L; COAT.location = (0, 0, -HANG - 0.04)
    # helmet and shin armor on a block beside the scale (their weights are not given: not on the scale)
    HX, HY = -2.55, -1.2
    box("block", 1.1, 0.8, 0.55, (HX, HY, Z0), M_STONE, bevel=0.03)
    hb = Z0 + 0.55
    helm = lathe("helmet", [(0.17, 0.0), (0.175, 0.05), (0.168, 0.14), (0.14, 0.23), (0.08, 0.29), (0.0, 0.31)], M_BRONZE, seg=40, close_bottom=False)
    helm.location = (HX + 0.22, HY, hb); helm.modifiers.new("solid", "SOLIDIFY").thickness = 0.01
    lathe("helmet_brim", [(0.2, 0.0), (0.2, 0.02), (0.16, 0.02), (0.16, 0.0)], M_BRONZE_D, seg=40, loc=(HX + 0.22, HY, hb))
    cyl("helmet_crest", M_BRONZE_D, (HX + 0.22, HY - 0.15, hb + 0.24), (HX + 0.22, HY + 0.15, hb + 0.24), 0.02, verts=8)
    for gx in (-0.22, -0.02):
        g = lathe("greave", [(0.075, 0.0), (0.085, 0.12), (0.105, 0.3), (0.09, 0.42), (0.1, 0.46)], M_BRONZE, seg=28, close_bottom=False)
        g.location = (HX + gx - 0.12, HY + 0.12, hb); g.scale = (0.85, 1.0, 1.0); g.modifiers.new("solid", "SOLIDIFY").thickness = 0.008
    # stone shekel weights (dome-shaped, as the inscribed weights found in Judah; illustration) on a small block in front
    WX, WY = HX + 1.05, HY - 0.75
    box("wblock", 0.62, 0.5, 0.5, (WX, WY, Z0), M_STONE, bevel=0.03)
    M_LIME = mat("limestone", srgb("#cfc3a8"), 0.7, 0.0, noise_col=(srgb("#bfb193"), srgb("#ddd3bb")), bump=0.25, nscale=60)
    wb = Z0 + 0.5
    for k, (r, dx) in enumerate(((0.034, -0.14), (0.027, 0.0), (0.022, 0.12))):
        lathe(f"weight{k}", [(r, 0.0), (r * 1.02, r * 0.35), (r * 0.85, r * 0.8), (r * 0.45, r * 1.05), (0.0, r * 1.12)], M_LIME, seg=32, loc=(WX + dx, WY, wb))
    # bowling balls (8.5 in = 0.216 m across, 15 lb): ball 0 for the spear head, balls 1-8 for the coat
    BR = 0.108
    def ball(i):
        root = empty(f"bb{i}"); parts = [sph(f"bb{i}_s", M_BALLS[i], (0, 0, 0), (BR, BR, BR), seg=32, rings=20)]
        for hx, hy in ((-0.028, 0.0), (0.028, 0.0), (0.0, -0.05)):
            dv = Vector((hx, -0.6 + hy, 0.75)).normalized() * BR
            h = sph(f"bb{i}_h", M_HOLE, tuple(dv * 0.99), (0.014, 0.014, 0.014), seg=10, rings=6); parts.append(h)
        group(parts, root); return root
    BALLS = [ball(i) for i in range(9)]
    RING = [(0.0, 0.0)] + [(0.33 * math.cos(2 * math.pi * k / 7 + 0.3), 0.33 * math.sin(2 * math.pi * k / 7 + 0.3)) for k in range(7)]
    B_SLOT = [(0.0, 0.0)] + RING                                      # ball 0 centre; balls 1-8 ring + centre
    B_LAND = [EV["ball0"]] + EV["balls"]
    # five smooth stones and a sling on the sand in front (1 Samuel 17:40)
    SX, SY = D.get("stones_xy", (0.35, -2.35))
    STONES = [sph(f"stone{i}", M_PEBBLE, (SX - 0.26 + 0.13 * i + 0.02 * math.sin(i * 2.3), SY + 0.03 * math.cos(i * 1.7), Z0 + 0.022),
                  (0.042, 0.034, 0.024)) for i in range(5)]
    for i, s_ in enumerate(STONES): s_.rotation_euler = (0, 0, i * 0.9)
    SLING = [sph("sling_pouch", M_LEATHER, (SX + 0.12, SY - 0.2, Z0 + 0.01), (0.045, 0.032, 0.01))]
    for sgn in (-1, 1):
        cu = bpy.data.curves.new("cord", "CURVE"); cu.dimensions = "3D"; cu.bevel_depth = 0.004; cu.bevel_resolution = 2
        spl = cu.splines.new("BEZIER"); spl.bezier_points.add(2)
        pts = [(SX + 0.12 + 0.045 * sgn, SY - 0.2, Z0 + 0.01), (SX + 0.3 + 0.1 * sgn, SY - 0.33 + 0.05 * sgn, Z0 + 0.005), (SX + 0.48 + 0.02 * sgn, SY - 0.28 + 0.1 * sgn, Z0 + 0.005)]
        for bp_, p in zip(spl.bezier_points, pts): bp_.co = p; bp_.handle_left_type = bp_.handle_right_type = "AUTO"
        SLING.append(add(bpy.data.objects.new("cord", cu), M_LEATHER))

    # beam angle: a damped spring toward the weight balance (left heavy = left end down)
    TH_MAX = math.radians(13)
    def weights(t):
        left = COAT_LB if (t < EV["hook_end"] or t >= EV["coat"]) else SPEAR_LB
        if t < EV["coat"]: right = BALL_LB if (EV["hook_end"] <= t and t >= B_LAND[0]) else 0.0
        else: right = BALL_LB * sum(1 for b in B_LAND[1:] if t >= b)
        return left, right
    def target(t):
        l, r = weights(t); d = (l - r) / max(l, r, 1e-6); return TH_MAX * math.copysign(abs(d) ** 0.6, d)
    THETA = []; th, om = target(0.0), -0.5; W0, ZETA = 5.5, 0.28
    for f in range(NF + 2):
        t = f / FPS; tp = (f - 1) / FPS
        if any(tp < c <= t for c in (EV["hook_end"], EV["coat"])): th, om = target(t), 0.0    # camera cuts: reset
        for _ in range(8):
            dt = 1 / FPS / 8; acc = -W0 * W0 * (th - target(t)) - 2 * ZETA * W0 * om; om += acc * dt; th += om * dt
        THETA.append(th)

    def theta_at(t): return THETA[min(len(THETA) - 1, int(round(t * FPS)))]
    def ends(t):
        th = theta_at(t)
        return P + Vector((-L * math.cos(th), 0, -L * math.sin(th))), P + Vector((L * math.cos(th), 0, L * math.sin(th)))
    def pan_floor(which, t):
        e = ends(t)[0 if which == "L" else 1]; return e + Vector((0, 0, -HANG))

    def apply_scene(t):
        th = theta_at(t); el, er = ends(t)
        beam.rotation_euler = (0, -th, 0)
        PAN_L.location = el; PAN_R_.location = er
        spear_on = EV["hook_end"] <= t < EV["coat"]
        show([SPEAR], spear_on); show([COAT], not spear_on)
        for i, b in enumerate(BALLS):
            land = B_LAND[i]
            if i == 0: vis = EV["hook_end"] <= t < EV["coat"] and t >= land - 0.5
            else: vis = t >= EV["coat"] and t >= land - 0.5
            show([b], vis)
            if not vis: continue
            ox, oy = B_SLOT[i]
            k = min(1.0, max(0.0, (t - (land - 0.5)) / 0.5)); drop = 2.2 * (1 - k * k)       # falls from 2.2 m above
            bounce = 0.025 * math.exp(-8 * max(0.0, t - land)) * abs(math.sin(14 * max(0.0, t - land))) if t >= land else 0.0
            zc = BR - 0.033
            b.location = er + Vector((ox, oy, -HANG + zc + drop + bounce))
        si = EV.get("stones", [])
        for i, s_ in enumerate(STONES):
            k = smooth(si[i] - 0.25, si[i], t) if si else 1.0
            s_.hide_render = k <= 0.001; s_.scale = (max(k, 1e-3),) * 3
        for s_ in SLING: s_.hide_render = t < EV.get("sling", 0)

    ANCH.update({
        "spear": lambda t: pan_floor("L", t) + Vector((0.05, 0, 0.06)),
        "coat": lambda t: pan_floor("L", t) + Vector((0, -0.2, 1.3)),
        "coat_low": lambda t: pan_floor("L", t) + Vector((0, -0.2, 0.9)),
        "ball0": lambda t: pan_floor("R", t) + Vector((0, 0, 0.24)),
        "pan_r": lambda t: pan_floor("R", t) + Vector((0, 0, 0.28)),
        "helmet": lambda t: Vector((HX + 0.22, HY, hb + 0.32)),
        "greaves": lambda t: Vector((HX - 0.24, HY + 0.12, hb + 0.46)),
        "stones": lambda t: Vector((SX, SY, Z0 + 0.06)),
        "weights": lambda t: Vector((WX, WY, wb + 0.06)),
        "beam": lambda t: P + Vector((0, 0, 0.2)),
    })

# =====================================================================================================================
elif SCENE == "sea":
    CUB = D.get("cubit_in", 18) * IN                    # 0.4572 m
    R = 5 * CUB; HB = 5 * CUB; THICK = D.get("handbreadth_m", 0.075)
    assert abs(10 * CUB / FT - 15.0) < 0.01 and abs(HB / FT - 7.5) < 0.01
    Z0 = 0.3
    box("court", 60, 60, Z0, (0, 0, 0), M_STONE, bevel=0.05)
    # paving joints: thin dark strips
    M_JOINT = mat("joint", srgb("#5a4d40"), 0.9)
    for k in range(-14, 15):
        box("jx", 60, 0.03, 0.004, (0, k * 2.0, Z0), M_JOINT); box("jy", 0.03, 60, 0.004, (k * 2.0, 0, Z0), M_JOINT)
    # the temple behind (illustration): house, porch and the two bronze pillars
    TX, TY = D.get("temple_xy", (-7.0, 16.0))
    box("house", 9.2, 27.4, 13.7, (TX, TY + 18.0, Z0), M_STONE, bevel=0.1)
    box("porch", 9.2, 4.6, 10.0, (TX, TY + 2.3, Z0), M_STONE, bevel=0.1)
    box("porch_door", 3.2, 0.2, 6.0, (TX, TY - 0.02, Z0), mat("shade", srgb("#2a1e16"), 0.9))
    for px in (-3.0, 3.0):
        cyl("pillar", M_BRONZE, (TX + px, TY - 1.6, Z0), (TX + px, TY - 1.6, Z0 + 8.2), 0.86, verts=32)
        lathe("capital", [(0.86, 0.0), (1.1, 0.5), (1.25, 1.2), (1.05, 2.1), (0.0, 2.2)], M_BRONZE, seg=32, loc=(TX + px, TY - 1.6, Z0 + 8.2))
    for k in range(4):
        box("stair", 9.0 + 0.0 * k, 0.5, 0.18 * (4 - k), (TX, TY - 2.4 - 0.5 * k, Z0), M_STONE)
    # oxen: 3 facing each direction, hindquarters inward
    def ox(nm, at, ang):
        root = empty(nm, at); root.rotation_euler = (0, 0, ang); parts = []
        M1, M2 = M_BRONZE_D, M_BRONZE
        parts.append(sph(nm + "_body", M1, (0.0, 0, 1.0), (0.85, 0.36, 0.38), seg=24))
        parts.append(sph(nm + "_chest", M1, (0.5, 0, 1.06), (0.45, 0.39, 0.43), seg=20))
        parts.append(sph(nm + "_rump", M1, (-0.55, 0, 1.04), (0.38, 0.35, 0.37), seg=20))
        parts.append(sph(nm + "_neck", M1, (0.95, 0, 1.05), (0.32, 0.25, 0.28), seg=16))
        parts.append(sph(nm + "_dewlap", M1, (0.88, 0, 0.78), (0.22, 0.1, 0.2), seg=12))
        parts.append(sph(nm + "_head", M1, (1.25, 0, 0.92), (0.27, 0.17, 0.2), seg=16))
        parts.append(sph(nm + "_muzzle", M2, (1.46, 0, 0.82), (0.12, 0.14, 0.12), seg=12))
        for sy in (-1, 1):
            parts.append(cyl(nm + "_horn", M2, (1.2, sy * 0.12, 1.1), (1.24, sy * 0.36, 1.2), 0.05, verts=8, r2=0.03))
            parts.append(cyl(nm + "_hornt", M2, (1.24, sy * 0.36, 1.2), (1.34, sy * 0.42, 1.36), 0.03, verts=8, r2=0.006))
            parts.append(sph(nm + "_ear", M1, (1.14, sy * 0.22, 1.02), (0.06, 0.1, 0.035), seg=8))
            for lx in (0.55, -0.6):
                parts.append(cyl(nm + "_leg", M1, (lx, sy * 0.19, 0.9), (lx + 0.02, sy * 0.2, 0.1), 0.11, verts=12, r2=0.075))
                parts.append(cyl(nm + "_hoof", M2, (lx + 0.02, sy * 0.2, 0.12), (lx + 0.02, sy * 0.2, 0.0), 0.085, verts=10))
        parts.append(cyl(nm + "_tail", M1, (-0.9, 0, 1.15), (-0.98, 0, 0.5), 0.03, verts=6))
        group(parts, root); return root
    if D.get("ox_model") == "cast":                    # 2027-01-02: modelled cast-bronze ox (tools/pillars/ox_model.py)
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        import ox_model
        OX_ME = ox_model.build_ox_mesh(); OX_ME.materials.append(ox_model.cast_bronze("ox_bronze", add_fog))
        def ox(nm, at, ang):
            o = add(bpy.data.objects.new(nm, OX_ME)); o.location = at; o.rotation_euler = (0, 0, ang); return o
    OXEN = []; GR = D.get("ox_r", 1.95); SPC = D.get("ox_spc", 0.66)
    for gi, ang in enumerate((math.pi / 2, 0.0, -math.pi / 2, math.pi)):       # north, east, south, west
        dvec = Vector((math.cos(ang), math.sin(ang), 0)); side = Vector((-dvec.y, dvec.x, 0))
        for j in (-1, 0, 1):
            p = dvec * GR + side * (j * SPC); OXEN.append(ox(f"ox{gi}{j}", (p.x, p.y, Z0), ang))
    ZB = Z0 + D.get("bowl_base", 1.4)                    # bowl bottom rests on the oxen's backs
    def r_at(u):                                         # u = 0 bottom .. 1 brim; outer radius
        body = R * (0.56 + 0.40 * math.sin(min(u, 0.9) / 0.9 * math.pi / 2) ** 0.9)
        return body + 0.04 * R * smooth(0.9, 1.0, u)
    NPROF = 26
    prof = [(r_at(i / NPROF), ZB + HB * i / NPROF) for i in range(NPROF + 1)]
    prof[0] = (prof[0][0] * 0.98, ZB)
    BOWL = lathe("sea_bowl", prof, M_BRONZE, seg=96)
    sol = BOWL.modifiers.new("solid", "SOLIDIFY"); sol.thickness = THICK; sol.offset = 1.0
    lip = lathe("sea_lip", [(R - 0.005, ZB + HB - 0.02), (R + 0.03, ZB + HB + 0.02), (R - THICK, ZB + HB + 0.02)], M_BRONZE, seg=96, close_bottom=False)
    # two rows of buds under the brim (1 Kings 7:24: ten to a cubit)
    bm = bmesh.new()
    for row, u in enumerate((0.78, 0.84)):
        rr = r_at(u) + 0.02; zz = ZB + HB * u; n = 300
        for k in range(n):
            a = 2 * math.pi * (k + 0.5 * row) / n
            g = bmesh.ops.create_icosphere(bm, subdivisions=1, radius=0.026)
            for v in g["verts"]: v.co = Vector((v.co.x + rr * math.cos(a), v.co.y + rr * math.sin(a), v.co.z + zz))
    mesh_obj("buds", bm, M_BRONZE)
    _bm = bmesh.new(); bmesh.ops.create_circle(_bm, cap_ends=True, segments=96, radius=1.0)
    WATER = mesh_obj("water", _bm, M_SEA)                # unit disc, scaled per frame
    # a 6-ft man for scale, and two robed priests for the reveal
    MAN = standing("man", 6 * FT, M_FIG, tuple(D.get("man_xy", (3.4, -1.6, Z0))))
    MAN.rotation_euler = (0, 0, math.radians(D.get("man_rot", 60)))
    PRIESTS = [standing("priest", 5.8 * FT, M_FIG, tuple(p), robe=M_ROBE) for p in D.get("priests_xy", [(-3.3, -2.0, Z0), (-3.9, -1.2, Z0)])]
    for pr, rot in zip(PRIESTS, (-30, -60)): pr.rotation_euler = (0, 0, math.radians(rot))
    # gold dimension lines: across the brim (10 cubits), and the height (5 cubits) beside the bowl
    DIM_W = cyl("dim_w", M_LINE, (-R, 0, 0), (R, 0, 0), 0.02, verts=8); DIM_W.location = (0, -0.0, ZB + HB + 0.18)
    DIM_H = cyl("dim_h", M_LINE, (0, 0, 0), (0, 0, HB), 0.02, verts=8)
    DHX, DHY = D.get("dimh_xy", (0.0, -R - 0.45))
    DIM_H.location = (DHX, DHY, ZB + HB / 2)
    TICKS = [cyl("tick", M_LINE, (0, 0, -0.12), (0, 0, 0.12), 0.018, verts=6) for _ in range(2)] + \
            [cyl("tick", M_LINE, (-0.12, 0, 0), (0.12, 0, 0), 0.018, verts=6) for _ in range(2)]

    def water_z(t):
        full = ZB + HB * 0.9
        if t < EV["hook_end"]: return full
        if t < EV["fill0"]: return ZB + 0.08
        return ZB + 0.08 + (full - ZB - 0.08) * smooth(EV["fill0"], EV["fill1"], t)

    def apply_scene(t):
        wz = water_z(t); u = (wz - ZB) / HB
        WATER.location = (0, 0, wz); rr = r_at(u) - 0.02; WATER.scale = (rr, rr, 1)
        WATER.hide_render = EV["hook_end"] <= t < EV["fill0"]          # empty bowl until the fill
        kw = smooth(EV["dimw0"], EV["dimw0"] + 0.9, t) * (1 - smooth(EV["dimw1"] - 0.3, EV["dimw1"], t))
        DIM_W.scale = (1, 1, max(kw, 1e-3)); DIM_W.hide_render = kw <= 0.002
        for s_, xx in zip(TICKS[:2], (-R * kw, R * kw)):
            s_.location = (xx, 0, ZB + HB + 0.18); s_.hide_render = kw <= 0.002
        kh = smooth(EV["dimh0"], EV["dimh0"] + 0.9, t) * (1 - smooth(EV["dimh1"] - 0.3, EV["dimh1"], t))
        DIM_H.scale = (1, 1, max(kh, 1e-3)); DIM_H.location = (DHX, DHY, ZB + HB / 2); DIM_H.hide_render = kh <= 0.002
        for s_, zz in zip(TICKS[2:], (ZB + HB / 2 - HB / 2 * kh, ZB + HB / 2 + HB / 2 * kh)):
            s_.location = (DHX, DHY, zz); s_.hide_render = kh <= 0.002
        for pr in PRIESTS: show([pr] + [c for c in pr.children], t >= EV["priests"])
        SEA_W.default_value = t * 0.35

    ANCH.update({
        "brim_l": lambda t: Vector((-R, 0, ZB + HB + 0.18)), "brim_r": lambda t: Vector((R, 0, ZB + HB + 0.18)),
        "brim_mid": lambda t: Vector((0, 0, ZB + HB + 0.18)),
        "brim_front": lambda t: Vector((0, -R, ZB + HB)),
        "dim_h": lambda t: Vector((DHX, DHY, ZB + HB * 0.5)),
        "dim_h_top": lambda t: Vector((DHX, DHY, ZB + HB)),
        "man": lambda t: MAN.location + Vector((0, 0, 6 * FT + 0.1)),
        "ox_s": lambda t: Vector((0, -GR - 1.3, Z0 + 1.2)), "ox_e": lambda t: Vector((GR + 1.3, 0, Z0 + 1.2)),
        "ox_w": lambda t: Vector((-GR - 1.3, 0, Z0 + 1.2)),
        "water": lambda t: Vector((0, 0, water_z(t))),
        "priests": lambda t: Vector(D.get("priests_xy", [(-3.3, -2.0, Z0)])[0]) + Vector((0, 0, 1.9)),
        "top": lambda t: Vector((0, 0, ZB + HB + 0.1)),
    })
else:
    raise SystemExit("unknown scene " + SCENE)

# ---- camera -----------------------------------------------------------------------------------------------------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24 * 1.25
cam.data.clip_start, cam.data.clip_end = 0.05, 7000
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


def apply(t):
    apply_scene(t)
    CLOUD_OFF.default_value = (0.004 * t, 0.002 * t, 0.0)
    pos, tgt, lens = cam_at(t)
    cam.location = pos; cam.rotation_euler = (tgt - pos).normalized().to_track_quat("-Z", "Y").to_euler(); cam.data.lens = lens


os.makedirs(OUT, exist_ok=True)
f0 = int(opt["--from"] or 1); f1 = int(opt["--to"] or NF); st = int(opt["--step"])
frames = [int(x) for x in opt["--frames"].split(",")] if opt["--frames"] else list(range(f0, f1 + 1, st))
apath = os.path.join(OUT, "anchors.json")
anchors = {}
for f in range(1, NF + 1):
    t = (f - 1) / FPS; apply(t); bpy.context.view_layer.update()
    row = {}
    for k, fn in ANCH.items():
        v = world_to_camera_view(sc, cam, fn(t)); row[k] = [round(v.x * W, 1), round((1 - v.y) * H, 1), round(v.z, 2)]
    anchors[str(f)] = row
json.dump(anchors, open(apath, "w"))
t_start = time.time()
for f in frames:
    apply((f - 1) / FPS); sc.frame_set(f); apply((f - 1) / FPS)
    sc.render.filepath = os.path.join(OUT, f"f_{f:04d}.jpg")
    bpy.ops.render.render(write_still=True)
    print(f"OBJM frame {f}/{NF} {time.time() - t_start:.1f}s", flush=True)
json.dump({"frames": NF, "fps": FPS, "duration": DUR, "render_s": round(time.time() - t_start, 1)},
          open(os.path.join(OUT, "render_info.json"), "w"), indent=1)
