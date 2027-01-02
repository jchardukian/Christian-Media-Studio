"""3D "why" Short renderer (Blender Eevee, headless, $0), 2027-01-02, for
  episodes/pillars/p012_satan_wait (data.json "scene": "whywait"): Why hasn't God destroyed Satan yet?
Look as p006/p010/p011 (dusk world, warm key vs cool fill, fog, moving camera; world/light code as tools/pillars/objmystery.py).
The 2D text (hook, verse pills, cards, captions, end card) is drawn later by tools/pillars/noahyear_finish.py.

Seven small sets, far apart on one ground, the camera cuts between them (data.json "shots"):
  sword  (x 0)    a gleaming sword set point-down in a rock, a dark serpent coiled at its foot, embers rising; the
                  "lake of fire" is only a far glow on the horizon behind it (Revelation 20:10), never shown close
  glass  (x 60)   an hourglass on a stone table; the sand runs down over the whole video (the set time, Matthew 8:29)
  field  (x 140)  wheat with darnel weeds among it at dusk, swaying; a serpent in the weeds; a sickle (Matthew 13:24-30)
  cross  (x 240)  a wooden cross on a hill at sunset (John 12:31; Hebrews 2:14; Colossians 2:15)
  heel   (x 330)  a marble heel on a serpent's head (Genesis 3:15; Romans 16:20): a sculpture, not gore
  door   (x 420)  a stone doorway, the door open, warm light inside ("there is still room for you")
All of it is illustration (symbols), not a depiction of any event.

usage: blender -b -P tools/pillars/whywait.py -- DATA.json OUTDIR [--from F] [--to F] [--step N] [--frames 1,90]
       [--scale 0.6] [--samples 6] [--extra_cuts]   (--extra_cuts: also render the frame before every cut, so a --step 2
       render never blends two shots)
"""
import bpy, bmesh, json, math, os, random, sys, time
from mathutils import Vector, noise

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ox_model import loft, bez, lerp_prof

argv = sys.argv[sys.argv.index("--") + 1:]
DATA, OUT = argv[0], argv[1]
opt = {"--frames": None, "--from": None, "--to": None, "--step": "1", "--scale": "1", "--samples": "6"}
for i, a in enumerate(argv):
    if a in opt: opt[a] = argv[i + 1]
EXTRA_CUTS = "--extra_cuts" in argv
D = json.load(open(DATA))
W, H, FPS, DUR = D.get("w", 1080), D.get("h", 1920), D.get("fps", 30), D["duration"]
NF = int(round(DUR * FPS))
SETS = {"sword": Vector((0, 0, 0)), "glass": Vector((60, 0, 0)), "field": Vector((140, 0, 0)), "cross": Vector((240, 0, 0)),
        "heel": Vector((330, 0, 0)), "door": Vector((420, 0, 0))}
rng = random.Random(12)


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
ee.use_bloom, ee.bloom_threshold, ee.bloom_intensity, ee.bloom_radius = True, 1.0, 0.06, 6.0
ee.use_ssr = True; ee.use_ssr_refraction = True; ee.use_soft_shadows = True
ee.shadow_cascade_size = "2048"; ee.shadow_cube_size = "512"
sc.view_settings.view_transform = "AgX"; sc.view_settings.look = "AgX - Punchy"
sc.view_settings.exposure = D.get("exposure", 0.3)

FOG_COL, FOG_D = srgb("#9a6a5e"), 0.0007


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


def mat(name, color, rough=0.5, metal=0.0, emit=None, estr=0.0, noise_col=None, bump=0.0, nscale=6.0, fog=True, coat=0.0,
        sss=0.0):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = color; b.inputs["Roughness"].default_value = rough
    b.inputs["Metallic"].default_value = metal
    if coat: b.inputs["Coat Weight"].default_value = coat
    if sss: b.inputs["Subsurface Weight"].default_value = sss; b.inputs["Subsurface Radius"].default_value = (0.2, 0.15, 0.1)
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


def scales_mat(name, c_edge, c_mid, rows=40.0, sheen="#5b6a4a"):
    """Serpent skin: Voronoi scales (object space) raised, darker at the edges, a faint olive sheen."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; b = nt.nodes["Principled BSDF"]
    b.inputs["Roughness"].default_value = 0.32; b.inputs["Coat Weight"].default_value = 0.6
    tc = nt.nodes.new("ShaderNodeTexCoord"); mp = nt.nodes.new("ShaderNodeMapping"); mp.inputs["Scale"].default_value = (1.0, 1.0, 1.6)
    vo = nt.nodes.new("ShaderNodeTexVoronoi"); vo.feature = "F1"; vo.inputs["Scale"].default_value = rows
    nt.links.new(tc.outputs["Object"], mp.inputs[0]); nt.links.new(mp.outputs[0], vo.inputs["Vector"])
    rp = nt.nodes.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].color = c_mid; rp.color_ramp.elements[1].color = c_edge
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = 0.2, 0.9
    e = rp.color_ramp.elements.new(0.45); e.color = srgb(sheen)
    nt.links.new(vo.outputs["Distance"], rp.inputs["Fac"]); nt.links.new(rp.outputs["Color"], b.inputs["Base Color"])
    inv = nt.nodes.new("ShaderNodeMath"); inv.operation = "SUBTRACT"; inv.inputs[0].default_value = 1.0
    nt.links.new(vo.outputs["Distance"], inv.inputs[1])
    bp = nt.nodes.new("ShaderNodeBump"); bp.inputs["Strength"].default_value = 0.6; bp.inputs["Distance"].default_value = 0.006
    nt.links.new(inv.outputs[0], bp.inputs["Height"]); nt.links.new(bp.outputs["Normal"], b.inputs["Normal"])
    add_fog(m); return m


def anim_emit(name, color, strength, scale=2.0, fog=False):
    """Emissive noise (4D, W driven per frame): fire glow, embers. Returns (material, W socket)."""
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    for n in list(nt.nodes):
        if n.type != "OUTPUT_MATERIAL": nt.nodes.remove(n)
    out = nt.nodes["Material Output"]; em = nt.nodes.new("ShaderNodeEmission")
    tc = nt.nodes.new("ShaderNodeTexCoord"); nz = nt.nodes.new("ShaderNodeTexNoise"); nz.noise_dimensions = "4D"
    nz.inputs["Scale"].default_value = scale; nz.inputs["Detail"].default_value = 5
    nt.links.new(tc.outputs["Object"], nz.inputs["Vector"])
    rp = nt.nodes.new("ShaderNodeValToRGB"); rp.color_ramp.elements[0].color = srgb("#3a0802"); rp.color_ramp.elements[1].color = color
    rp.color_ramp.elements[0].position, rp.color_ramp.elements[1].position = 0.35, 0.75
    nt.links.new(nz.outputs["Fac"], rp.inputs["Fac"]); nt.links.new(rp.outputs["Color"], em.inputs["Color"])
    em.inputs["Strength"].default_value = strength
    nt.links.new(em.outputs[0], out.inputs["Surface"])
    return m, nz.inputs["W"], em.inputs["Strength"]


M_STEEL = mat("steel", srgb("#5d636b"), 0.27, 1.0, noise_col=(srgb("#4e545c"), srgb("#767c85")), bump=0.03, nscale=30)
M_GOLD = mat("gold", srgb("#d4a13a"), 0.24, 1.0, noise_col=(srgb("#b8862a"), srgb("#e8bd55")), bump=0.05, nscale=14)
M_EDGE = mat("edge", srgb("#ffb35a"), 0.2, 0.0, emit=srgb("#ff9a3c"), estr=5.0, fog=False)
M_LEATHER = mat("leather", srgb("#4a2c18"), 0.7, 0.0, noise_col=(srgb("#3a2212"), srgb("#5e3a22")), bump=0.3, nscale=60)
M_ROCK = mat("rock", srgb("#4a4440"), 0.9, 0.0, noise_col=(srgb("#35302c"), srgb("#6a6058")), bump=0.6, nscale=3)
M_BASALT = mat("basalt", srgb("#2c2624"), 0.92, 0.0, noise_col=(srgb("#1e1a19"), srgb("#4a403a")), bump=0.5, nscale=0.6)
M_EARTH = mat("earth", srgb("#5a4030"), 0.95, 0.0, noise_col=(srgb("#463226"), srgb("#6e5240")), bump=0.35, nscale=0.15)
M_GRASSY = mat("grassy", srgb("#6e5a36"), 0.95, 0.0, noise_col=(srgb("#524228"), srgb("#8a7044")), bump=0.4, nscale=0.4)
M_DUNE = mat("dune", srgb("#4a3432"), 0.95, 0.0)
M_STONE = mat("stone", srgb("#8a7a66"), 0.85, 0.0, noise_col=(srgb("#6e6050"), srgb("#a39079")), bump=0.35, nscale=2.0)
M_WOOD = mat("wood", srgb("#5e412a"), 0.75, 0.0, noise_col=(srgb("#452e1c"), srgb("#7a573a")), bump=0.45, nscale=5)
M_WOOD_D = mat("wood_dark", srgb("#3e2a1c"), 0.8, 0.0, noise_col=(srgb("#2e1f14"), srgb("#553a26")), bump=0.5, nscale=7)
M_WHEAT = mat("wheat", srgb("#d9a94e"), 0.55, 0.0, noise_col=(srgb("#c08c38"), srgb("#e8c26a")), nscale=40, sss=0.2)
M_STALK = mat("stalk", srgb("#c39a52"), 0.6, 0.0, sss=0.15)
M_DARNEL = mat("darnel", srgb("#4f5a36"), 0.6, 0.0, noise_col=(srgb("#3c4628"), srgb("#66703f")), nscale=40)
M_DARNEL_S = mat("darnel_stalk", srgb("#5c6440"), 0.6, 0.0)
M_MARBLE = mat("marble", srgb("#cfc5b4"), 0.28, 0.0, noise_col=(srgb("#bdb3a2"), srgb("#ddd4c4")), bump=0.02, nscale=3, sss=0.3)
M_CLOTH = mat("cloth", srgb("#e6dccb"), 0.85, 0.0, noise_col=(srgb("#d4c8b2"), srgb("#efe6d6")), bump=0.1, nscale=25)
M_SNAKE = scales_mat("snake", srgb("#050606"), srgb("#191d1b"), rows=110.0, sheen="#2c3528")
M_EYE = mat("eye", srgb("#6a4a10"), 0.1, 0.0, emit=srgb("#a06a18"), estr=0.15, fog=False)
M_SAND = mat("sand", srgb("#d6b27a"), 0.9, 0.0, noise_col=(srgb("#c69e64"), srgb("#e6c890")), nscale=80)
M_IRON = mat("iron", srgb("#4a4b50"), 0.5, 1.0, noise_col=(srgb("#333438"), srgb("#5e5f64")), bump=0.2, nscale=20)
M_LIGHT = mat("doorlight", srgb("#ffd08a"), 0.5, 0.0, emit=srgb("#ffc978"), estr=9.0, fog=False)
M_FLAME = mat("flame", srgb("#ffd08a"), 0.5, 0.0, emit=srgb("#ffb347"), estr=30.0, fog=False)
M_GLASS = bpy.data.materials.new("glass"); M_GLASS.use_nodes = True
_g = M_GLASS.node_tree.nodes["Principled BSDF"]
_g.inputs["Base Color"].default_value = srgb("#f2efe6"); _g.inputs["Roughness"].default_value = 0.03
_g.inputs["Transmission Weight"].default_value = 1.0; _g.inputs["IOR"].default_value = 1.45
_g.inputs["Alpha"].default_value = 0.35; _g.inputs["Coat Weight"].default_value = 0.4
M_GLASS.blend_method = "BLEND"; M_GLASS.show_transparent_back = False; M_GLASS.use_screen_refraction = True
M_FIRE, FIRE_W, FIRE_S = anim_emit("fire", srgb("#ff7a1c"), 14.0, scale=0.05)
M_EMBER, EMBER_W, EMBER_S = anim_emit("ember", srgb("#ffb040"), 18.0, scale=8.0)

# ---- world: dusk gradient + sun glow + clouds (as tools/pillars/objmystery.py) --------------------------------------
GLOW_DIR = Vector(D.get("glow_dir", (0.25, 0.96, 0.08))).normalized()
world = bpy.data.worlds.new("dusk"); sc.world = world; world.use_nodes = True
wn = world.node_tree.nodes; wl = world.node_tree.links; bg = wn["Background"]
tc = wn.new("ShaderNodeTexCoord"); sep = wn.new("ShaderNodeSeparateXYZ"); wl.new(tc.outputs["Generated"], sep.inputs[0])
ramp = wn.new("ShaderNodeValToRGB"); cr = ramp.color_ramp
cr.elements[0].position, cr.elements[0].color = 0.0, srgb("#2a1e22")
cr.elements[1].position, cr.elements[1].color = 0.6, srgb("#0c1130")
for p, c in ((0.075, "#f09a4e"), (0.13, "#c05e44"), (0.22, "#6a3452"), (0.36, "#221e48")):
    e = cr.elements.new(p); e.color = srgb(c)
mr = wn.new("ShaderNodeMapRange"); mr.inputs["From Min"].default_value = -0.08; mr.inputs["From Max"].default_value = 1.0
wl.new(sep.outputs["Z"], mr.inputs["Value"]); wl.new(mr.outputs["Result"], ramp.inputs["Fac"])
dot = wn.new("ShaderNodeVectorMath"); dot.operation = "DOT_PRODUCT"; dot.inputs[1].default_value = GLOW_DIR
wl.new(tc.outputs["Generated"], dot.inputs[0])
mx0 = wn.new("ShaderNodeMath"); mx0.operation = "MAXIMUM"; mx0.inputs[1].default_value = 0.0; wl.new(dot.outputs["Value"], mx0.inputs[0])
pw = wn.new("ShaderNodeMath"); pw.operation = "POWER"; pw.inputs[1].default_value = 7.0; wl.new(mx0.outputs[0], pw.inputs[0])
glow = wn.new("ShaderNodeMix"); glow.data_type = "RGBA"; glow.blend_type = "ADD"
wl.new(pw.outputs[0], glow.inputs["Factor"]); wl.new(ramp.outputs["Color"], glow.inputs[6]); glow.inputs[7].default_value = srgb("#ffc070")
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


SUN_DIR = Vector(D.get("sun_dir", (-0.35, 0.8, 0.42))).normalized()      # low sun ahead (+y): the sets are backlit
sun = bpy.data.objects.new("sun", bpy.data.lights.new("sun", "SUN")); sc.collection.objects.link(sun)
sun.data.energy, sun.data.color, sun.data.angle = D.get("sun_energy", 3.2), (1.0, 0.74, 0.5), math.radians(2)
sun.rotation_euler = look_rot(-SUN_DIR); sun.data.shadow_cascade_max_distance = 60
key = bpy.data.objects.new("key", bpy.data.lights.new("key", "SUN")); sc.collection.objects.link(key)
key.data.energy, key.data.color = D.get("key_energy", 1.6), (1.0, 0.8, 0.6); key.data.use_shadow = False
key.rotation_euler = look_rot(-Vector((-0.6, -0.7, 0.5)).normalized())
fill = bpy.data.objects.new("fill", bpy.data.lights.new("fill", "SUN")); sc.collection.objects.link(fill)
fill.data.energy, fill.data.color = D.get("fill_energy", 0.7), (0.55, 0.62, 1.0)
fill.rotation_euler = look_rot(-Vector((0.5, -1, 0.7)).normalized()); fill.data.use_shadow = False


def add(obj, m=None):
    sc.collection.objects.link(obj)
    if m: obj.data.materials.append(m)
    return obj


def mesh_obj(name, bm, m, loc=(0, 0, 0), smooth_shade=True):
    me = bpy.data.meshes.new(name); bm.to_mesh(me); bm.free()
    if smooth_shade: me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    o = add(bpy.data.objects.new(name, me), m); o.location = loc; return o


def box(name, sx, sy, sz, loc, m, bevel=0.0, segs=2):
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


def lathe(name, prof, m, seg=64, loc=(0, 0, 0), close_bottom=True, close_top=False):
    bm = bmesh.new(); rings = []
    for r, z in prof:
        rings.append([bm.verts.new((r * math.cos(2 * math.pi * k / seg), r * math.sin(2 * math.pi * k / seg), z)) for k in range(seg)])
    for i in range(len(rings) - 1):
        for k in range(seg):
            bm.faces.new((rings[i][k], rings[i][(k + 1) % seg], rings[i + 1][(k + 1) % seg], rings[i + 1][k]))
    if close_bottom:
        c = bm.verts.new((0, 0, prof[0][1]))
        for k in range(seg): bm.faces.new((c, rings[0][(k + 1) % seg], rings[0][k]))
    if close_top:
        c = bm.verts.new((0, 0, prof[-1][1]))
        for k in range(seg): bm.faces.new((c, rings[-1][k], rings[-1][(k + 1) % seg]))
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    return mesh_obj(name, bm, m, loc)


def grid(name, x0, x1, y0, y1, nx, ny, fz, m):
    xs = [x0 + (x1 - x0) * i / nx for i in range(nx + 1)]; ys = [y0 + (y1 - y0) * j / ny for j in range(ny + 1)]
    verts = [(x, y, fz(x, y) if fz else 0.0) for y in ys for x in xs]
    faces = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); me.update()
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    return add(bpy.data.objects.new(name, me), m)


def empty(name, loc=(0, 0, 0)):
    e = bpy.data.objects.new(name, None); sc.collection.objects.link(e); e.location = loc; return e


def rock_blob(name, m, loc, s, seed, amp=0.25, sub=3):
    bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=sub, radius=1.0)
    off = Vector((seed * 3.1, seed * 1.7, seed * 0.9))
    for v in bm.verts:
        n = noise.noise(v.co * 1.3 + off) * amp + noise.noise(v.co * 3.7 + off) * amp * 0.35
        v.co = Vector((v.co.x * s[0], v.co.y * s[1], v.co.z * s[2])) * (1 + n)
    return mesh_obj(name, bm, m, loc)


def point_light(name, loc, energy, color, radius=0.1, shadow=True):
    L = bpy.data.objects.new(name, bpy.data.lights.new(name, "POINT")); sc.collection.objects.link(L)
    L.location = loc; L.data.energy = energy; L.data.color = color; L.data.shadow_soft_size = radius; L.data.use_shadow = shadow
    return L


# ---- the one ground: low hills everywhere, flattened under each set; far mountains ------------------------------------
def ground_z(x, y):
    n = noise.noise(Vector((x * 0.01, y * 0.012, 0.3))) * 1.6 + noise.noise(Vector((x * 0.04, y * 0.04, 1.7))) * 0.4
    return n - 0.3


grid("ground", -150, 600, -200, 700, 200, 200, ground_z, M_EARTH)
grid("mountains", -3000, 3600, 900, 1300, 240, 10,
     lambda x, y: max(0, (y - 950) / 300) ** 0.7 * (90 + 130 * noise.noise(Vector((x * 0.0015, 0.4, 0.2))) + 120 * (1 - abs(noise.noise(Vector((x * 0.0022 + 11, 1.3, 4.0))))) ** 2) - 5, M_DUNE)


def serpent_mesh(name, path, r_body=0.055, head=0.085, nseg=20, n_wave=0):
    """A serpent tube along path (Vectors, tail first, head last): tapering tail, thicker body, a wedge head that
    flattens to the snout. Returns the object; n_wave > 0 adds shape keys "wa"/"wb" (a lateral travelling wave)."""
    N = len(path)
    def prof(u):
        if u < 0.75: r = r_body * (0.12 + 0.88 * smooth(0.0, 0.45, u))
        elif u < 0.88: r = r_body * (1 - 0.18 * smooth(0.75, 0.86, u))               # neck
        else:
            k = (u - 0.88) / 0.12; r = head * (math.sin(min(1.0, k * 1.6 + 0.25) * math.pi / 2) * (1 - 0.75 * k ** 2.2)) + 0.004
        flat = 0.78 if u > 0.88 else 0.92
        return (r, r * flat, r * flat * 0.9, 0.0)
    bm = bmesh.new(); loft(bm, path, [prof(i / (N - 1)) for i in range(N)], nseg=nseg, n=2.0)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    o = mesh_obj(name, bm, M_SNAKE)
    o.modifiers.new("sub", "SUBSURF").levels = 1
    # eyes
    P, T = path[-1], (path[-1] - path[-3]).normalized(); S = Vector((0, 0, 1)).cross(T).normalized()
    for sy in (-1, 1):
        e = sph(name + "_eye", M_EYE, P - T * head * 0.55 + S * sy * head * 0.62 + Vector((0, 0, head * 0.35)), (0.007, 0.007, 0.006), seg=10, rings=6)
        e.parent = o
    if n_wave:
        o.shape_key_add(name="basis")
        L = sum((path[i + 1] - path[i]).length for i in range(N - 1))
        me = o.data; co = [v.co.copy() for v in me.vertices]
        for kname, ph in (("wa", 0.0), ("wb", math.pi / 2)):
            sk = o.shape_key_add(name=kname); sk.slider_min = -1.0
            for i, v in enumerate(me.vertices):
                # lateral offset by position along the body (projected on the path's main direction)
                s = (co[i] - path[0]).dot((path[-1] - path[0]).normalized())
                u = max(0.0, min(1.0, s / max(1e-3, (path[-1] - path[0]).length)))
                amp = 0.06 * (0.3 + 0.7 * u) * (1 - smooth(0.9, 1.0, u) * 0.6)
                side = Vector((0, 0, 1)).cross((path[-1] - path[0]).normalized()).normalized()
                sk.data[i].co = co[i] + side * amp * math.sin(2 * math.pi * n_wave * u + ph)
    return o


def wave(o, t, speed=1.6, gain=1.0):
    if not o.data.shape_keys: return
    kb = o.data.shape_keys.key_blocks
    kb["wa"].value = gain * math.cos(speed * t); kb["wb"].value = -gain * math.sin(speed * t)


ANIM = []          # per-frame callables f(t)
ANCH = {}

# ===================================== set 1: the sword in the rock (and the far glow) ================================
O = SETS["sword"]
for i, (dx, dy, sx, sy, sz) in enumerate(((0, 0, 0.75, 0.65, 0.42), (0.75, 0.35, 0.45, 0.4, 0.26), (-0.65, 0.45, 0.4, 0.35, 0.22),
                                          (0.3, -0.6, 0.32, 0.3, 0.16), (-2.4, 1.8, 1.2, 1.0, 0.7), (2.8, 2.4, 1.5, 1.2, 0.9),
                                          (-4.0, 5.0, 2.2, 1.6, 1.3), (4.5, 6.5, 2.6, 2.0, 1.6))):
    rock_blob(f"srock{i}", M_ROCK, O + Vector((dx, dy, -0.1)), (sx, sy, sz), i + 1, amp=0.22)
BLADE_L, BLADE_W, BLADE_T = 0.92, 0.055, 0.011
def blade_mesh():
    bm = bmesh.new(); prof = []
    n = 24
    for i in range(n + 1):
        u = i / n; z = -0.18 + BLADE_L * u                                     # 0.18 m buried in the rock
        w = BLADE_W * (1 - 0.18 * u) * (smooth(0.0, 0.14, u) ** 0.6 if u < 0.14 else 1.0)
        prof.append((z, max(w, 0.002)))
    rings = []
    for z, w in prof:   # diamond section: edges sharp, a ridge down the middle
        rings.append([bm.verts.new(p) for p in ((w, 0, z), (0, BLADE_T, z), (-w, 0, z), (0, -BLADE_T, z))])
    for i in range(len(rings) - 1):
        for k in range(4): bm.faces.new((rings[i][k], rings[i][(k + 1) % 4], rings[i + 1][(k + 1) % 4], rings[i + 1][k]))
    top = bm.verts.new((0, 0, prof[-1][0] + 0.002))
    for k in range(4): bm.faces.new((rings[-1][k], rings[-1][(k + 1) % 4], top))
    return bm
SWORD = empty("sword", O + Vector((0, 0, 0.3))); SWORD.rotation_euler = (math.radians(4), math.radians(-3), math.radians(20))
parts = [mesh_obj("blade", blade_mesh(), M_STEEL, smooth_shade=False)]
eb = bmesh.new()   # glowing edges: thin strips just outside the two edges (the "flame" on the blade)
for sx in (-1, 1):
    for i in range(20):
        u0, u1 = 0.16 + 0.8 * i / 20, 0.16 + 0.8 * (i + 1) / 20
        z0, z1 = -0.18 + BLADE_L * u0, -0.18 + BLADE_L * u1
        w0, w1 = BLADE_W * (1 - 0.18 * u0), BLADE_W * (1 - 0.18 * u1)
        vs = [eb.verts.new(p) for p in ((sx * w0, -0.002, z0), (sx * (w0 + 0.004), 0, z0), (sx * (w1 + 0.004), 0, z1), (sx * w1, -0.002, z1))]
        eb.faces.new(vs)
parts.append(mesh_obj("edges", eb, M_EDGE, smooth_shade=False))
G0 = -0.18 + BLADE_L
parts.append(box("guard", 0.30, 0.045, 0.035, (0, 0, G0), M_GOLD, bevel=0.01))
for sx in (-1, 1): parts.append(sph("guard_end", M_GOLD, (sx * 0.155, 0, G0 + 0.018), (0.026, 0.026, 0.026)))
parts.append(cyl("grip", M_LEATHER, (0, 0, G0 + 0.035), (0, 0, G0 + 0.21), 0.017, verts=14))
for k in range(7): parts.append(cyl("wrap", M_GOLD, (0, 0, G0 + 0.05 + k * 0.024), (0, 0, G0 + 0.056 + k * 0.024), 0.0185, verts=14))
parts.append(sph("pommel", M_GOLD, (0, 0, G0 + 0.245), (0.034, 0.034, 0.04)))
parts.append(sph("gem", mat("gem", srgb("#8a1020"), 0.05, 0.0, coat=1.0), (0, -0.03, G0 + 0.245), (0.012, 0.008, 0.012), seg=12, rings=8))
for p in parts: p.parent = SWORD
SWORD_GLOW = point_light("sword_glow", O + Vector((0.0, -0.25, 0.75)), 12.0, (1.0, 0.62, 0.32), radius=0.3)
# the serpent coiled at the foot of the rock, head raised toward the blade
coil = []
for i in range(70):
    u = i / 69; a = -1.2 + u * 2.6 * math.pi; r = 1.05 - 0.2 * u
    coil.append(Vector((r * math.cos(a), r * math.sin(a), 0.07 + 0.03 * math.sin(a * 2))))
hb = bez(coil[-1], coil[-1] + Vector((-0.25, 0.1, 0.05)), Vector((-0.45, -0.55, 0.45)), Vector((-0.3, -0.62, 0.6)), 14)
SNAKE1 = serpent_mesh("snake1", coil + hb[1:], r_body=0.06, head=0.085)
SNAKE1_ROOT = empty("snake1_root", O + Vector((0, 0, -0.02))); SNAKE1.parent = SNAKE1_ROOT
# the far glow (the "lake of fire": Revelation 20:10), only ever a distant band on the horizon
FAR = O + Vector((0, 330, 0))
glow_pl = grid("farglow", FAR.x - 260, FAR.x + 260, FAR.y - 40, FAR.y + 40, 60, 8, lambda x, y: 0.4 + 0.6 * noise.noise(Vector((x * 0.05, y * 0.05, 2))), M_FIRE)
point_light("farlight", FAR + Vector((0, -30, 20)), 250000.0, (1.0, 0.42, 0.15), radius=20, shadow=False)
for i in range(10):
    rock_blob(f"ridge{i}", M_BASALT, FAR + Vector((-220 + 48 * i + rng.uniform(-10, 10), -60 + rng.uniform(-10, 10), -2)),
              (rng.uniform(14, 28), rng.uniform(6, 12), rng.uniform(3, 8)), 20 + i, amp=0.3, sub=2)
EMBERS = []
for i in range(70):
    e = sph("ember", M_EMBER, (0, 0, 0), (0.008, 0.008, 0.008), seg=6, rings=4)
    EMBERS.append((e, rng.uniform(-1.6, 1.6), rng.uniform(-1.6, 1.2), rng.uniform(0, 3.0), rng.uniform(0.25, 0.6), rng.uniform(0, 6.28)))
def sword_anim(t):
    SNAKE1_ROOT.rotation_euler = (0, 0, 0.06 * math.sin(0.5 * t) + 0.012 * t)
    SWORD_GLOW.data.energy = 12.0 * (0.85 + 0.15 * math.sin(7.3 * t) * math.sin(2.1 * t + 1))
    FIRE_W.default_value = 0.15 * t; EMBER_W.default_value = t
    for e, x, y, z0, v, ph in EMBERS:
        h = (z0 + v * t) % 3.0
        e.location = O + Vector((x + 0.15 * math.sin(t * 0.9 + ph), y + 0.1 * math.cos(t * 0.7 + ph), 0.1 + h))
        s = 1.0 - smooth(2.2, 3.0, h); e.scale = (s, s, s)
ANIM.append(sword_anim)

# ===================================== set 2: the hourglass ===========================================================
O = SETS["glass"]
box("table", 1.6, 1.0, 0.9, O + Vector((0, 0, -0.1)), M_STONE, bevel=0.03)
rock_blob("glass_bg1", M_ROCK, O + Vector((-2.5, 3.5, 0)), (1.5, 1.2, 1.4), 31)
rock_blob("glass_bg2", M_ROCK, O + Vector((3.0, 4.5, 0)), (2.0, 1.5, 1.8), 32)
HG = O + Vector((0, 0, 0.8)); HH = 0.46                          # hourglass: bottom at HG, 0.46 m tall
def bulb_r(z):                                                    # z 0..HH -> inner radius
    u = abs(z - HH / 2) / (HH / 2)
    return 0.012 + 0.105 * math.sin(min(1.0, u * 1.08) * math.pi / 2) ** 1.2 * (1 - 0.35 * smooth(0.82, 1.0, u))
prof = [(bulb_r(HH * i / 40), HH * i / 40) for i in range(41)]
lathe("glass", [(r + 0.004, z) for r, z in prof], M_GLASS, seg=48, loc=HG, close_bottom=False)
for zz in (0.0, HH):
    cyl("hg_plate", M_WOOD_D, HG + Vector((0, 0, zz - 0.012 if zz else -0.03)), HG + Vector((0, 0, zz + 0.03 if zz else 0.012)), 0.15, verts=32)
    cyl("hg_ring", M_GOLD, HG + Vector((0, 0, zz - 0.016 if zz else -0.034)), HG + Vector((0, 0, zz - 0.010 if zz else -0.026)), 0.155, verts=32)
for k in range(3):
    a = 2 * math.pi * k / 3 + 0.3
    cyl("hg_post", M_WOOD_D, HG + Vector((0.13 * math.cos(a), 0.13 * math.sin(a), 0.0)), HG + Vector((0.13 * math.cos(a), 0.13 * math.sin(a), HH)), 0.011, verts=10)
    for zz in (0.08, HH - 0.08):
        sph("hg_knob", M_GOLD, HG + Vector((0.13 * math.cos(a), 0.13 * math.sin(a), zz)), (0.016, 0.016, 0.02), seg=12, rings=8)
# sand: the top body is a lathe of the upper bulb from the neck to level h; the bottom a cone mound; a thin stream
def sand_top_prof(level):
    zs = [HH / 2 + (level - HH / 2) * i / 14 for i in range(15)]
    return [(bulb_r(z) * 0.97, z) for z in zs]
TOP_ME = []
SAND_TOP = lathe("sand_top", sand_top_prof(HH * 0.9), M_SAND, seg=40, loc=HG, close_bottom=True, close_top=True)
SAND_BOT = lathe("sand_bot", [(bulb_r(0.02) * 0.97, 0.02), (0.06, 0.05), (0.003, 0.09)], M_SAND, seg=40, loc=HG, close_bottom=True)
STREAM = cyl("stream", M_SAND, (0, 0, 0.02), (0, 0, HH / 2), 0.0022, verts=8); STREAM.location = HG + Vector((0, 0, HH / 4 + 0.01))
TOP_FULL, TOP_EMPTY = HH * 0.93, HH / 2 + 0.01
def sand_frac(t):   # 1 = top full; runs down across the video, with most left at the start
    return 0.86 - 0.7 * (t / DUR)
CANDLE = point_light("candle", O + Vector((0.45, -0.25, 0.95)), 6.0, (1.0, 0.6, 0.3), radius=0.05)
cyl("candle_w", M_CLOTH, O + Vector((0.45, 0.1, 0.8)), O + Vector((0.45, 0.1, 0.92)), 0.022, verts=16)
FLAME = sph("flame", M_FLAME, O + Vector((0.45, 0.1, 0.94)), (0.006, 0.006, 0.016), seg=10, rings=6)
CANDLE.location = O + Vector((0.45, 0.1, 0.97))
def glass_anim(t):
    f = sand_frac(t); lv = TOP_EMPTY + (TOP_FULL - TOP_EMPTY) * f
    me = SAND_TOP.data; prof_ = sand_top_prof(lv); seg = 40
    vi = 0
    for r, z in prof_:
        for k in range(seg):
            me.vertices[vi].co = (r * math.cos(2 * math.pi * k / seg), r * math.sin(2 * math.pi * k / seg), z); vi += 1
    me.vertices[vi].co = (0, 0, prof_[0][1]); me.vertices[vi + 1].co = (0, 0, prof_[-1][1]); me.update()
    s = 0.55 + 0.9 * (1 - f); SAND_BOT.scale = (1, 1, s)
    FLAME.scale = (1, 1, 1 + 0.15 * math.sin(11 * t) * math.sin(3.7 * t)); CANDLE.data.energy = 6.0 * (0.9 + 0.1 * math.sin(9 * t))
ANIM.append(glass_anim)
ANCH["glass"] = lambda t: HG + Vector((0, 0, HH / 2))

# ===================================== set 3: the wheat field with darnel =============================================
O = SETS["field"]
def stalk(bm, base, h, lean, head_len, head_r, darnel):
    """A stalk (4-sided, 3 segments, curving by lean) and a seed head of stacked grains."""
    pts = [base + Vector((lean.x * (k / 3) ** 2, lean.y * (k / 3) ** 2, h * k / 3)) for k in range(4)]
    rs = 0.004 if not darnel else 0.0032
    rings = []
    for P in pts:
        rings.append([bm.verts.new(P + Vector((rs * math.cos(a), rs * math.sin(a), 0))) for a in (0, 1.57, 3.14, 4.71)])
    for i in range(3):
        for k in range(4): bm.faces.new((rings[i][k], rings[i][(k + 1) % 4], rings[i + 1][(k + 1) % 4], rings[i + 1][k]))
    top = pts[-1]; d = (pts[-1] - pts[-2]).normalized()
    ng = 7 if not darnel else 5
    grains = []
    for g in range(ng):
        c = top + d * (head_len * (g + 0.5) / ng)
        for sy in (-1, 1):
            off = Vector((0, 0, 1)).cross(d).normalized() * sy * head_r * (0.6 if not darnel else 1.1)
            if darnel and g % 2: continue
            grains.append((c + off, head_r * (1.0 if not darnel else 0.8)))
    return grains
def field_chunk(name, cx, cy, size, n, darnel_frac, seed):
    r = random.Random(seed); bm_s = bmesh.new(); bm_d = bmesh.new(); heads_w, heads_d = [], []
    for i in range(n):
        p = Vector((cx + r.uniform(-size, size), cy + r.uniform(-size, size), 0))
        p.z = ground_z(O.x + p.x, O.y + p.y) - ground_z(O.x, O.y)
        dar = r.random() < darnel_frac
        h = r.uniform(0.85, 1.15) if not dar else r.uniform(0.9, 1.2)
        lean = Vector((r.uniform(-0.08, 0.08), r.uniform(-0.05, 0.12), 0))
        g = stalk(bm_d if dar else bm_s, p, h, lean, 0.09 if not dar else 0.13, 0.0075, dar)
        (heads_d if dar else heads_w).extend(g)
    def heads(bm, hs):
        for c, rr in hs:
            s = bmesh.ops.create_icosphere(bm, subdivisions=0, radius=1.0)     # 12 verts a grain (render time)
            for v in s["verts"]: v.co = c + Vector((v.co.x * rr, v.co.y * rr, v.co.z * rr * 1.7))
    hw = bmesh.new(); heads(hw, heads_w); hd = bmesh.new(); heads(hd, heads_d)
    objs = [mesh_obj(name + "_s", bm_s, M_STALK, smooth_shade=False), mesh_obj(name + "_d", bm_d, M_DARNEL_S, smooth_shade=False),
            mesh_obj(name + "_hw", hw, M_WHEAT), mesh_obj(name + "_hd", hd, M_DARNEL)]
    root = empty(name, O + Vector((0, 0, ground_z(O.x, O.y))))
    for o in objs: o.parent = root
    for o in objs:   # sway: two shape keys bend every stalk by height^2 (x and y); animated per chunk
        if not len(o.data.vertices): continue
        o.shape_key_add(name="basis"); co = [v.co.copy() for v in o.data.vertices]
        for kn, ax in (("bx", Vector((1, 0, 0))), ("by", Vector((0, 1, 0)))):
            sk = o.shape_key_add(name=kn); sk.slider_min = -1.0
            for i, c in enumerate(co):
                hz = max(0.0, c.z - (ground_z(O.x + c.x, O.y + c.y) - ground_z(O.x, O.y)))
                sk.data[i].co = c + ax * 0.12 * hz ** 2
    return root, objs
CHUNKS = []
ci = 0
for gx in range(-3, 4):
    for gy in range(-2, 5):
        root, objs = field_chunk(f"field{ci}", gx * 2.0, gy * 2.0, 1.0, 150 if gy < 2 else 110, 0.12, 100 + ci)
        CHUNKS.append((objs, gx * 0.6 + gy * 0.4)); ci += 1
# a snake moving through the weeds; a sickle left on the ground at the edge
spath = [Vector((-1.8 + 0.06 * i, -2.2 + 0.03 * i, 0.03)) for i in range(40)]
SNAKE2 = serpent_mesh("snake2", spath, r_body=0.045, head=0.065, n_wave=1.5)
SNAKE2.location = O + Vector((0, 0, ground_z(O.x - 0.6, O.y - 1.6) - 0.0))
SNAKE2_0 = SNAKE2.location.copy()
skb = bmesh.new()
arc = [Vector((0.24 * math.cos(a), 0.24 * math.sin(a), 0)) for a in [math.radians(-10 + 190 * i / 30) for i in range(31)]]
loft(skb, arc, [(0.012 * (1 - 0.8 * (i / 30) ** 2), 0.003, 0.003, 0.0) for i in range(31)], nseg=8, n=2.0)
SICKLE = mesh_obj("sickle", skb, M_IRON)
SICKLE.location = O + Vector((1.2, -2.6, ground_z(O.x + 1.2, O.y - 2.6) - ground_z(O.x, O.y) + ground_z(O.x, O.y) + 0.03))
SICKLE.rotation_euler = (math.radians(7), math.radians(3), math.radians(30))   # lying in the stubble (upright it read as a hoop)
h_ = cyl("sickle_h", M_WOOD, (0.24, 0, 0), (0.24, -0.16, 0), 0.016, verts=10); h_.parent = SICKLE
def field_anim(t):
    for objs, ph in CHUNKS:
        bx = 0.55 * math.sin(1.1 * t + ph) + 0.2 * math.sin(2.7 * t + ph * 1.7)
        by = 0.35 * math.sin(0.8 * t + ph * 0.6 + 1.0)
        for o in objs:
            if o.data.shape_keys:
                o.data.shape_keys.key_blocks["bx"].value = bx; o.data.shape_keys.key_blocks["by"].value = by
    wave(SNAKE2, t, speed=3.0); SNAKE2.location = SNAKE2_0 + Vector((0.12 * t % 6.0 - 0.0, 0.05 * t % 2.5, 0))
ANIM.append(field_anim)

# ===================================== set 4: the cross on a hill =====================================================
O = SETS["cross"]
HILL_H = 9.0
def hill(x, y):
    d = math.hypot(x - O.x, (y - O.y) * 1.2)
    return ground_z(x, y) + HILL_H * math.exp(-(d / 22.0) ** 2) + 0.15 * noise.noise(Vector((x * 0.6, y * 0.6, 4.0)))
grid("hill", O.x - 60, O.x + 60, O.y - 60, O.y + 60, 160, 160, hill, M_GRASSY)
CTOP = O + Vector((0, 0, hill(O.x, O.y)))
cross = empty("cross", CTOP); cross.rotation_euler = (0, 0, math.radians(-8))
c_parts = [box("cross_v", 0.26, 0.24, 4.6, (0, 0, -0.5), M_WOOD, bevel=0.02), box("cross_h", 2.3, 0.22, 0.24, (0, -0.02, 2.75), M_WOOD, bevel=0.02),
           box("titulus", 0.5, 0.04, 0.26, (0, -0.14, 3.42), M_WOOD_D, bevel=0.01)]
for p in c_parts: p.parent = cross
for i in range(14):   # stones and dry tufts around the foot of the cross
    a = rng.uniform(0, 6.28); r = rng.uniform(0.5, 2.6)
    x, y = O.x + r * math.cos(a), O.y + r * math.sin(a)
    rock_blob(f"cstone{i}", M_STONE, Vector((x, y, hill(x, y) - 0.05)), (rng.uniform(0.1, 0.35),) * 2 + (rng.uniform(0.08, 0.2),), 50 + i, sub=2)
gb = bmesh.new()
for i in range(1400):
    a = rng.uniform(0, 6.28); r = 0.4 + 18 * rng.random() ** 1.6
    x, y = O.x + r * math.cos(a), O.y + r * math.sin(a); z = hill(x, y); hgt = rng.uniform(0.15, 0.45)
    lx, ly = rng.uniform(-0.08, 0.08), rng.uniform(-0.08, 0.08)
    v = [gb.verts.new((x - 0.008, y, z)), gb.verts.new((x + 0.008, y, z)), gb.verts.new((x + lx, y + ly, z + hgt))]
    gb.faces.new(v)
mesh_obj("tufts", gb, M_STALK, smooth_shade=False)
ANCH["cross"] = lambda t: CTOP + Vector((0, 0, 2.7))

# ===================================== set 5: the heel on the serpent (a marble sculpture) ============================
O = SETS["heel"]
box("heel_base", 2.4, 1.6, 0.25, O + Vector((0, 0, -0.05)), M_STONE, bevel=0.04)
HB_Z = O.z + 0.2
rock_blob("heel_rock", M_ROCK, O + Vector((1.9, 2.2, 0)), (1.4, 1.0, 1.2), 61)
# serpent lying in an S, its head under the heel; the tail lifts and twitches a little
sp = bez((-0.95, -0.45, 0.04), (-0.5, 0.45, 0.04), (0.15, -0.75, 0.04), (-0.03, 0.08, 0.03), 46)
SNAKE3 = serpent_mesh("snake3", [p + Vector((0, 0, HB_Z)) for p in sp], r_body=0.05, head=0.075, n_wave=1.0)
SNAKE3.location = O
FOOT = empty("foot", O + Vector((0.06, 0.02, HB_Z + 0.02))); FOOT.rotation_euler = (0, 0, math.radians(-35))
fb = bmesh.new()
# foot: sole from heel (x -0.12) to toes (x +0.14), lofted; ankle rises from the heel
fp = [Vector((-0.12 + 0.27 * i / 12, 0, 0.045 + 0.02 * math.sin(math.pi * i / 12) * (1 - i / 12) + (0.035 if i < 4 else 0) * (1 - i / 4))) for i in range(13)]
fprof = lerp_prof([(0.0, (0.042, 0.05, 0.045, 0.0)), (0.3, (0.046, 0.045, 0.04, 0.0)), (0.65, (0.052, 0.03, 0.035, 0.0)),
                   (1.0, (0.05, 0.016, 0.02, 0.0))], 13)
loft(fb, fp, fprof, nseg=20, n=2.6)
ank = [Vector((-0.085, 0, 0.06 + 0.2 * i / 8)) for i in range(9)]
loft(fb, ank, lerp_prof([(0.0, (0.045, 0.05, 0.05, 0.0)), (0.5, (0.036, 0.04, 0.04, 0.0)), (1.0, (0.04, 0.045, 0.045, 0.0))], 9), ref=(1, 0, 0), nseg=20, n=2.2)
# (no separate toes: beads read as a toy; the sculpted foot stays smooth)
FOOT_O = mesh_obj("foot_m", fb, M_MARBLE); FOOT_O.parent = FOOT
FOOT_O.modifiers.new("sub", "SUBSURF").levels = 1
hem = lathe("hem", [(0.13, 0.17), (0.118, 0.3), (0.11, 0.7), (0.125, 1.4)], M_CLOTH, seg=40, close_bottom=False)
hem.parent = FOOT; hem.location = (-0.085, 0, 0); hem.modifiers.new("solid", "SOLIDIFY").thickness = 0.01
for k in range(12):   # folds on the hem
    a = 2 * math.pi * k / 12
    f_ = cyl("fold", M_CLOTH, (0.125 * math.cos(a) - 0.085, 0.125 * math.sin(a), 0.17), (0.115 * math.cos(a) - 0.085, 0.115 * math.sin(a), 1.4), 0.012, verts=8)
    f_.parent = FOOT
HEEL_KEY = point_light("heel_key", O + Vector((-0.8, -1.0, 1.2)), 40.0, (1.0, 0.85, 0.7), radius=0.4)
def heel_anim(t):
    wave(SNAKE3, t, speed=2.2, gain=0.35 + 0.25 * math.sin(0.7 * t))
ANIM.append(heel_anim)
ANCH["heel"] = lambda t: FOOT.location + Vector((0, 0, 0.3))

# ===================================== set 6: the open door, warm light inside ========================================
O = SETS["door"]
WALL_Y = 0.0
box("wall_l", 2.4, 0.6, 3.4, O + Vector((-1.8, WALL_Y, -0.1)), M_STONE, bevel=0.03)
box("wall_r", 2.4, 0.6, 3.4, O + Vector((1.8, WALL_Y, -0.1)), M_STONE, bevel=0.03)
box("lintel", 1.3, 0.62, 0.45, O + Vector((0, WALL_Y, 2.35)), M_STONE, bevel=0.03)
box("wall_top", 6.0, 0.6, 0.7, O + Vector((0, WALL_Y, 2.8)), M_STONE, bevel=0.03)
box("step", 1.6, 0.7, 0.14, O + Vector((0, WALL_Y - 0.6, -0.05)), M_STONE, bevel=0.02)
box("room_back", 4.0, 0.2, 3.5, O + Vector((0, 3.0, -0.1)), M_LIGHT)
box("room_floor", 4.0, 3.2, 0.1, O + Vector((0, 1.5, -0.1)), M_WOOD)
for sx in (-1, 1): box("room_side", 0.2, 3.2, 3.5, O + Vector((sx * 2.0, 1.5, -0.1)), M_STONE)
box("room_roof", 4.2, 3.4, 0.2, O + Vector((0, 1.5, 3.2)), M_STONE)
DOOR = empty("door_hinge", O + Vector((0.6, WALL_Y + 0.28, 0.0)))
dp = box("door", 1.18, 0.07, 2.36, (-0.59, 0, 0), M_WOOD, bevel=0.01); dp.parent = DOOR
for zz in (0.5, 1.8): b_ = box("door_band", 1.1, 0.02, 0.06, (-0.59, -0.045, zz), M_IRON); b_.parent = DOOR
DOOR.rotation_euler = (0, 0, math.radians(95))
ROOM = point_light("room", O + Vector((0, 1.6, 1.6)), 900.0, (1.0, 0.72, 0.42), radius=0.6)
point_light("spill", O + Vector((0, 0.2, 1.2)), 250.0, (1.0, 0.75, 0.45), radius=0.5)
cyl("lamp_hook", M_IRON, O + Vector((-0.85, -0.32, 2.2)), O + Vector((-0.85, -0.55, 2.2)), 0.01, verts=8)
LAMP = sph("lamp", mat("lampglass", srgb("#ffd89a"), 0.2, 0.0, emit=srgb("#ffc070"), estr=12.0, fog=False), O + Vector((-0.85, -0.55, 2.02)), (0.06, 0.06, 0.09))
def door_anim(t):
    ROOM.data.energy = 900.0 * (0.94 + 0.06 * math.sin(3.1 * t) * math.sin(1.3 * t))
ANIM.append(door_anim)
ANCH["door"] = lambda t: O + Vector((0, 0, 1.2))

# ---- camera -----------------------------------------------------------------------------------------------------
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam
cam.data.sensor_fit = "VERTICAL"; cam.data.sensor_height = 24 * 1.25
cam.data.clip_start, cam.data.clip_end = 0.02, 7000
cam.data.dof.use_dof = True; cam.data.dof.aperture_fstop = 2.8
SHOT_BASE = {"field": SETS["field"] + Vector((0, 0, ground_z(SETS["field"].x, SETS["field"].y))), "cross": CTOP,
             "heel": SETS["heel"] + Vector((0, 0, HB_Z))}     # shot keys are relative to these points
SHOTS = []
for s in D["shots"]:
    base = SHOT_BASE.get(s["set"], SETS[s["set"]])
    SHOTS.append((s["t0"], [(k[0], base + Vector(k[1]), base + Vector(k[2]), k[3] if len(k) > 3 else 24) for k in s["keys"]], s.get("fstop", 4.0)))


def hermite(keys, t, idx):
    ts = [k[0] for k in keys]
    if len(keys) == 1 or t <= ts[0]: return keys[0][idx]
    if t >= ts[-1]: return keys[-1][idx]
    j = max(i for i in range(len(ts) - 1) if ts[i] <= t)
    u = (t - ts[j]) / (ts[j + 1] - ts[j]); u = u * u * (3 - 2 * u) * 0.5 + u * 0.5    # eased, never stops mid-shot
    return keys[j][idx] * (1 - u) + keys[j + 1][idx] * u


def cam_at(t):
    s0, keys, fs = [s for s in SHOTS if s[0] <= t + 1e-6][-1]
    return hermite(keys, t - s0, 1), hermite(keys, t - s0, 2), hermite(keys, t - s0, 3), fs


def apply(t):
    for fn in ANIM: fn(t)
    CLOUD_OFF.default_value = (0.004 * t, 0.002 * t, 0.0)
    pos, tgt, lens, fs = cam_at(t)
    cam.location = pos; cam.rotation_euler = (tgt - pos).normalized().to_track_quat("-Z", "Y").to_euler(); cam.data.lens = lens
    cam.data.dof.focus_distance = (tgt - pos).length; cam.data.dof.aperture_fstop = fs


os.makedirs(OUT, exist_ok=True)
f0 = int(opt["--from"] or 1); f1 = int(opt["--to"] or NF); st = int(opt["--step"])
frames = [int(x) for x in opt["--frames"].split(",")] if opt["--frames"] else list(range(f0, f1 + 1, st))
if EXTRA_CUTS and not opt["--frames"]:
    cut_f = [int(round(s[0] * FPS)) + 1 for s in SHOTS[1:]]            # first frame of each new shot
    extra = set()
    for cf in cut_f:
        for g in (cf - 1, cf):
            if f0 <= g <= f1: extra.add(g)
    frames = sorted(set(frames) | extra)
json.dump({}, open(os.path.join(OUT, "anchors.json"), "w"))
t_start = time.time()
for f in frames:
    if os.path.exists(os.path.join(OUT, f"f_{f:04d}.jpg")) and "--redo" not in argv: continue
    apply((f - 1) / FPS); sc.frame_set(f); apply((f - 1) / FPS)
    sc.render.filepath = os.path.join(OUT, f"f_{f:04d}.jpg")
    bpy.ops.render.render(write_still=True)
    print(f"WW frame {f}/{NF} {time.time() - t_start:.1f}s", flush=True)
json.dump({"frames": NF, "fps": FPS, "duration": DUR, "render_s": round(time.time() - t_start, 1)},
          open(os.path.join(OUT, f"render_info_{f0}.json"), "w"), indent=1)
