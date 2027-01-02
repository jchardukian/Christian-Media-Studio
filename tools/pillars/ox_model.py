"""Cast-bronze ox for the p011 bronze Sea (1 Kings 7:25), 2027-01-02. Replaces the sphere-and-cylinder oxen.

One ox is built once as lofted parts (barrel with withers and hips, neck with dewlap, long head with forehead, jaw and
flared muzzle, jointed legs with knees/hocks), fused into one casting with a voxel remesh plus a smooth; then the fine
parts (curved horns, ears, eyes, nostrils, cloven hooves, tail with a switch) are added unsmoothed so they stay crisp.
All twelve objects share the mesh. The material is aged cast bronze: darker patina and a little verdigris in the
hollows (Eevee AO), rubbed brighter high points, fine casting pits, and a small per-ox tone shift (Object Info random)
so the twelve casts are not identical.
Local axes: +X forward (head), +Z up, hooves on z = 0; ~1.45 m to the withers, ~2.45 m nose to tail.
Illustration, not reconstruction: the text gives the number, directions and placement only.
"""
import math
import bmesh
import bpy
from mathutils import Vector


def _sgnpow(v, p):
    return math.copysign(abs(v) ** p, v)


def loft(bm, pts, prof, ref=(0, 0, 1), nseg=28, n=2.4, caps=(True, True)):
    """Tube through pts (Vectors); prof[i] = (half width, top, bottom, pinch): superellipse rings, the lower half
    narrowed by pinch (a dewlap or a keel). ref fixes the ring frame: S = ref x T (width), U = T x S (top)."""
    ref = Vector(ref); N = len(pts); rings = []
    for i, P in enumerate(pts):
        T = (pts[min(i + 1, N - 1)] - pts[max(i - 1, 0)]).normalized()
        S = ref.cross(T)
        if S.length < 1e-4: S = Vector((0, 1, 0)).cross(T)
        S.normalize(); U = T.cross(S).normalized()
        w, top, bot, pinch = prof[i]; ring = []
        for k in range(nseg):
            th = 2 * math.pi * k / nseg; c, s = math.cos(th), math.sin(th)
            ce, se = _sgnpow(c, 2 / n), _sgnpow(s, 2 / n)
            ww = w * (1 - pinch * max(0.0, -s)); rr = top if s > 0 else bot
            ring.append(bm.verts.new(P + S * (ww * ce) + U * (rr * se)))
        rings.append((ring, T, P, min(w, top, bot)))
    for i in range(N - 1):
        a, b = rings[i][0], rings[i + 1][0]
        for k in range(nseg):
            bm.faces.new((a[k], a[(k + 1) % nseg], b[(k + 1) % nseg], b[k]))
    for end, sign, do in ((0, -1, caps[0]), (N - 1, 1, caps[1])):
        if not do: continue
        ring, T, P, r = rings[end]
        c = bm.verts.new(P + T * (sign * r * 0.55))
        for k in range(nseg):
            q = (ring[k], ring[(k + 1) % nseg], c) if sign > 0 else (ring[(k + 1) % nseg], ring[k], c)
            bm.faces.new(q)


def bez(p0, p1, p2, p3, n):
    """Cubic Bezier sample, n points."""
    p0, p1, p2, p3 = map(Vector, (p0, p1, p2, p3)); out = []
    for i in range(n):
        t = i / (n - 1); u = 1 - t
        out.append(p0 * u ** 3 + p1 * 3 * u * u * t + p2 * 3 * u * t * t + p3 * t ** 3)
    return out


def lerp_prof(keys, n):
    """keys [(t, (w, top, bot, pinch)), ...] -> n profiles (smoothstep between keys)."""
    out = []
    for i in range(n):
        t = i / (n - 1)
        j = max(k for k in range(len(keys)) if keys[k][0] <= t + 1e-9); j = min(j, len(keys) - 2)
        t0, a = keys[j]; t1, b = keys[j + 1]
        u = min(1.0, max(0.0, (t - t0) / (t1 - t0))); u = u * u * (3 - 2 * u)
        out.append(tuple(x + (y - x) * u for x, y in zip(a, b)))
    return out


def build_parts(bm, bx):
    """bm: the parts fused and smoothed into one casting; bx: fine parts added afterwards."""
    V = Vector
    # ---- barrel: rump (x -1.0) to chest (x 0.83); hump over the withers, belly hangs lower behind the ribs --------
    body = [(-1.00, 1.07, (0.10, 0.08, 0.12, 0.0)), (-0.95, 1.08, (0.22, 0.20, 0.25, 0.0)),
            (-0.86, 1.09, (0.31, 0.27, 0.33, 0.05)), (-0.70, 1.09, (0.35, 0.29, 0.38, 0.1)),
            (-0.50, 1.06, (0.36, 0.30, 0.43, 0.12)), (-0.25, 1.03, (0.38, 0.32, 0.47, 0.12)),
            (0.05, 1.04, (0.38, 0.33, 0.46, 0.12)), (0.30, 1.08, (0.35, 0.37, 0.44, 0.15)),
            (0.50, 1.08, (0.31, 0.35, 0.44, 0.2)), (0.66, 1.05, (0.25, 0.30, 0.40, 0.25)),
            (0.78, 1.02, (0.15, 0.20, 0.26, 0.2)), (0.83, 1.02, (0.06, 0.08, 0.10, 0.0))]
    loft(bm, [V((x, 0, z)) for x, z, _ in body], [p for _, _, p in body], ref=(0, 0, 1), nseg=32, n=2.25)
    # hip bones (hook bones) and shoulder blades: soft swellings that give the statue its bone structure
    for sy in (-1, 1):
        loft(bm, bez((-0.82, sy * 0.17, 1.22), (-0.74, sy * 0.22, 1.27), (-0.64, sy * 0.22, 1.26), (-0.55, sy * 0.17, 1.22), 6),
             lerp_prof([(0, (0.05, 0.05, 0.08, 0)), (0.5, (0.08, 0.07, 0.1, 0)), (1, (0.05, 0.05, 0.08, 0))], 6), nseg=14)
        loft(bm, bez((0.26, sy * 0.18, 1.34), (0.34, sy * 0.24, 1.22), (0.44, sy * 0.25, 1.02), (0.52, sy * 0.22, 0.86), 7),
             lerp_prof([(0, (0.07, 0.08, 0.08, 0)), (0.5, (0.1, 0.09, 0.09, 0)), (1, (0.07, 0.07, 0.07, 0))], 7), nseg=14)
    # ---- neck with dewlap: from the chest forward and a little down to the back of the head ----------------------
    npts = bez((0.52, 0, 1.12), (0.72, 0, 1.16), (0.88, 0, 1.13), (1.0, 0, 1.08), 8)
    loft(bm, npts, lerp_prof([(0, (0.27, 0.32, 0.50, 0.75)), (0.45, (0.22, 0.25, 0.44, 0.8)),
                              (0.8, (0.17, 0.19, 0.30, 0.7)), (1, (0.145, 0.15, 0.17, 0.3))], 8), nseg=28)
    # ---- head: poll (0.97, 1.15) down-forward to the muzzle (1.40, 0.82) ------------------------------------------
    hpts = bez((0.97, 0, 1.15), (1.10, 0, 1.09), (1.26, 0, 0.95), (1.40, 0, 0.82), 12)
    loft(bm, hpts, lerp_prof([(0, (0.14, 0.11, 0.13, 0)), (0.2, (0.175, 0.12, 0.18, 0.2)),   # forehead + jaw
                              (0.5, (0.135, 0.105, 0.135, 0.2)), (0.75, (0.115, 0.095, 0.11, 0.1)),
                              (0.9, (0.13, 0.11, 0.11, 0.0)), (1, (0.10, 0.08, 0.08, 0.0))], 12), nseg=28, n=2.6)
    for sy in (-1, 1):
        # brow ridge over each eye
        loft(bm, bez((1.04, sy * 0.14, 1.15), (1.07, sy * 0.18, 1.15), (1.11, sy * 0.18, 1.12), (1.14, sy * 0.15, 1.09), 5),
             lerp_prof([(0, (0.02, 0.02, 0.02, 0)), (0.5, (0.035, 0.03, 0.03, 0)), (1, (0.02, 0.02, 0.02, 0))], 5), nseg=10)
        # eye and nostril
        e = bmesh.ops.create_uvsphere(bx, u_segments=12, v_segments=8, radius=0.028)
        for v in e["verts"]: v.co = V((v.co.x + 1.115, v.co.y * 0.8 + sy * 0.168, v.co.z + 1.075))
        e = bmesh.ops.create_uvsphere(bx, u_segments=10, v_segments=8, radius=0.035)
        for v in e["verts"]: v.co = V((v.co.x * 0.9 + 1.41, v.co.y * 0.8 + sy * 0.055, v.co.z * 0.8 + 0.865))
        # horns: out from the poll, sweeping sideways, then forward and up (a lyre shape)
        loft(bx, bez((1.00, sy * 0.08, 1.20), (1.00, sy * 0.36, 1.18), (1.03, sy * 0.46, 1.34), (1.16, sy * 0.40, 1.52), 14),
             lerp_prof([(0, (0.055, 0.055, 0.055, 0)), (0.25, (0.045, 0.045, 0.045, 0)), (0.7, (0.028, 0.028, 0.028, 0)),
                        (1, (0.006, 0.006, 0.006, 0))], 14), ref=(1, 0, 0), nseg=14, n=2.0)
        # ears: flat blades out to the side just under the horns, tilted down a little
        loft(bx, bez((1.02, sy * 0.13, 1.10), (1.00, sy * 0.22, 1.09), (0.98, sy * 0.30, 1.06), (0.97, sy * 0.36, 1.03), 7),
             lerp_prof([(0, (0.035, 0.03, 0.03, 0)), (0.5, (0.075, 0.025, 0.025, 0)), (1, (0.02, 0.012, 0.012, 0))], 7),
             ref=(0, 0, 1), nseg=14)
    # ---- legs: forelegs straight with a knee; hind legs with stifle and hock; fetlock and pastern -------------------
    for sy in (-1, 1):
        yy = sy * 0.2
        fl = [V((0.50, yy, 0.86)), V((0.51, yy, 0.72)), V((0.52, yy, 0.58)), V((0.52, yy, 0.42)), V((0.52, yy, 0.36)),
              V((0.52, yy, 0.27)), V((0.525, yy, 0.16)), V((0.535, yy, 0.115)), V((0.55, yy, 0.075))]
        loft(bm, fl, [(0.12, 0.15, 0.14, 0), (0.11, 0.135, 0.12, 0), (0.095, 0.115, 0.10, 0), (0.07, 0.075, 0.075, 0),
                      (0.075, 0.082, 0.078, 0), (0.053, 0.056, 0.055, 0), (0.05, 0.058, 0.055, 0), (0.046, 0.052, 0.05, 0),
                      (0.043, 0.048, 0.046, 0)], ref=(1, 0, 0), nseg=18)
        hl = [V((-0.62, yy, 1.00)), V((-0.58, yy, 0.80)), V((-0.56, yy * 1.02, 0.64)), V((-0.64, yy, 0.50)),
              V((-0.70, yy, 0.40)), V((-0.70, yy, 0.34)), V((-0.675, yy, 0.22)), V((-0.66, yy, 0.15)),
              V((-0.65, yy, 0.115)), V((-0.635, yy, 0.075))]
        loft(bm, hl, [(0.17, 0.27, 0.24, 0), (0.15, 0.23, 0.21, 0), (0.115, 0.16, 0.15, 0), (0.085, 0.11, 0.105, 0),
                      (0.065, 0.085, 0.07, 0), (0.06, 0.065, 0.065, 0), (0.05, 0.055, 0.055, 0), (0.05, 0.057, 0.055, 0),
                      (0.046, 0.052, 0.05, 0), (0.043, 0.048, 0.046, 0)], ref=(1, 0, 0), nseg=18)
        # cloven hooves: two toes per foot, wider at the ground, tipped forward, with a flat sole
        for hx in (0.56, -0.625):
            for ty in (-1, 1):
                cy = yy + ty * 0.022
                loft(bx, [V((hx - 0.005, cy, 0.085)), V((hx + 0.005, cy, 0.045)), V((hx + 0.012, cy, 0.0))],
                     [(0.022, 0.03, 0.03, 0), (0.026, 0.042, 0.036, 0), (0.028, 0.05, 0.038, 0)], ref=(1, 0, 0), nseg=14,
                     caps=(True, False))
                c = [bx.verts.new(V((hx + 0.012 + 0.05 * math.cos(a) * (1.0 if math.cos(a) > 0 else 0.76), cy + 0.028 * math.sin(a), 0.0)))
                     for a in [2 * math.pi * k / 14 for k in range(14)]]
                bx.faces.new(c[::-1])
    # ---- tail: from the top of the rump down the back of the thighs, ending in a switch ---------------------------
    tp = bez((-0.93, 0, 1.30), (-1.06, 0.0, 1.26), (-1.05, 0.04, 0.90), (-1.02, 0.05, 0.42), 14)
    loft(bx, tp, lerp_prof([(0, (0.05, 0.045, 0.045, 0)), (0.2, (0.03, 0.03, 0.03, 0)), (0.78, (0.022, 0.022, 0.022, 0)),
                            (0.88, (0.045, 0.045, 0.045, 0)), (1, (0.012, 0.012, 0.012, 0))], 14), ref=(1, 0, 0), nseg=12)


def build_ox_mesh(name="ox_cast", voxel=0.012, smooth_repeat=14, decimate=0.3):
    """Barrel, neck, head and legs are fused (voxel remesh + smooth, so the joins read as one casting); horns, ears,
    eyes, nostrils, hooves and tail are added afterwards so the smoothing doesn't blunt them."""
    bm = bmesh.new(); bx = bmesh.new(); build_parts(bm, bx)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces); bmesh.ops.recalc_face_normals(bx, faces=bx.faces)
    me = bpy.data.meshes.new(name + "_raw"); bm.to_mesh(me); bm.free()
    tmp = bpy.data.objects.new(name + "_tmp", me); bpy.context.scene.collection.objects.link(tmp)
    rm = tmp.modifiers.new("remesh", "REMESH"); rm.mode = "VOXEL"; rm.voxel_size = voxel; rm.adaptivity = 0.0
    sm = tmp.modifiers.new("smooth", "SMOOTH"); sm.factor = 0.6; sm.iterations = smooth_repeat
    dc = tmp.modifiers.new("decimate", "DECIMATE"); dc.ratio = decimate     # 12 oxen x shadow passes: keep it light
    dg = bpy.context.evaluated_depsgraph_get()
    core = bpy.data.meshes.new_from_object(tmp.evaluated_get(dg))
    bpy.data.objects.remove(tmp); bpy.data.meshes.remove(me)
    out = bmesh.new(); out.from_mesh(core); bpy.data.meshes.remove(core)
    tmpme = bpy.data.meshes.new("x"); bx.to_mesh(tmpme); bx.free(); out.from_mesh(tmpme); bpy.data.meshes.remove(tmpme)
    me2 = bpy.data.meshes.new(name); out.to_mesh(me2); out.free()
    me2.polygons.foreach_set("use_smooth", [True] * len(me2.polygons))
    print("ox mesh", len(me2.vertices), "verts")
    return me2


def cast_bronze(name, add_fog=None):
    """Aged cast bronze with wear: see the module docstring."""
    def srgb(h):
        h = h.lstrip("#"); c = [int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)]
        return tuple(x / 12.92 if x <= 0.04045 else ((x + 0.055) / 1.055) ** 2.4 for x in c) + (1.0,)
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree; L = nt.links
    b = nt.nodes["Principled BSDF"]
    tc = nt.nodes.new("ShaderNodeTexCoord"); oi = nt.nodes.new("ShaderNodeObjectInfo")
    # per-ox offset of the noise space, so each casting's mottling differs
    rnd3 = nt.nodes.new("ShaderNodeCombineXYZ")
    for i in range(3): L.new(oi.outputs["Random"], rnd3.inputs[i])
    sc = nt.nodes.new("ShaderNodeVectorMath"); sc.operation = "SCALE"; sc.inputs["Scale"].default_value = 17.0
    L.new(rnd3.outputs[0], sc.inputs[0])
    add = nt.nodes.new("ShaderNodeVectorMath"); add.operation = "ADD"
    L.new(tc.outputs["Object"], add.inputs[0]); L.new(sc.outputs[0], add.inputs[1])
    # large mottling of the metal tone
    nz = nt.nodes.new("ShaderNodeTexNoise"); nz.inputs["Scale"].default_value = 3.2; nz.inputs["Detail"].default_value = 6
    L.new(add.outputs[0], nz.inputs["Vector"])
    tone = nt.nodes.new("ShaderNodeValToRGB"); e = tone.color_ramp.elements
    e[0].position, e[0].color = 0.3, srgb("#7a4a24"); e[1].position, e[1].color = 0.72, srgb("#b57a42")
    L.new(nz.outputs["Fac"], tone.inputs["Fac"])
    # hollows: AO -> dark patina, with verdigris where a second noise allows it
    ao = nt.nodes.new("ShaderNodeAmbientOcclusion"); ao.inputs["Distance"].default_value = 0.12; ao.samples = 8
    cav = nt.nodes.new("ShaderNodeMapRange"); cav.inputs["From Min"].default_value = 0.35; cav.inputs["From Max"].default_value = 0.9
    cav.inputs["To Min"].default_value = 1.0; cav.inputs["To Max"].default_value = 0.0
    L.new(ao.outputs["AO"], cav.inputs["Value"])
    dark = nt.nodes.new("ShaderNodeMix"); dark.data_type = "RGBA"; dark.blend_type = "MIX"
    L.new(cav.outputs["Result"], dark.inputs["Factor"]); L.new(tone.outputs["Color"], dark.inputs[6])
    dark.inputs[7].default_value = srgb("#2e1e12")
    nz2 = nt.nodes.new("ShaderNodeTexNoise"); nz2.inputs["Scale"].default_value = 7.0; nz2.inputs["Detail"].default_value = 8
    L.new(add.outputs[0], nz2.inputs["Vector"])
    vm = nt.nodes.new("ShaderNodeMapRange"); vm.inputs["From Min"].default_value = 0.52; vm.inputs["From Max"].default_value = 0.7
    L.new(nz2.outputs["Fac"], vm.inputs["Value"])
    vg = nt.nodes.new("ShaderNodeMath"); vg.operation = "MULTIPLY"
    L.new(vm.outputs["Result"], vg.inputs[0]); L.new(cav.outputs["Result"], vg.inputs[1])
    vg2 = nt.nodes.new("ShaderNodeMath"); vg2.operation = "MULTIPLY"; vg2.inputs[1].default_value = 0.8; vg2.use_clamp = True
    L.new(vg.outputs[0], vg2.inputs[0])
    verd = nt.nodes.new("ShaderNodeMix"); verd.data_type = "RGBA"; verd.blend_type = "MIX"
    L.new(vg2.outputs[0], verd.inputs["Factor"]); L.new(dark.outputs[2], verd.inputs[6]); verd.inputs[7].default_value = srgb("#4f7262")
    # rubbed high points: where the AO is open, brighter and smoother
    hi = nt.nodes.new("ShaderNodeMapRange"); hi.inputs["From Min"].default_value = 0.93; hi.inputs["From Max"].default_value = 1.0
    L.new(ao.outputs["AO"], hi.inputs["Value"])
    hi2 = nt.nodes.new("ShaderNodeMath"); hi2.operation = "MULTIPLY"; hi2.inputs[1].default_value = 0.45
    L.new(hi.outputs["Result"], hi2.inputs[0])
    pol = nt.nodes.new("ShaderNodeMix"); pol.data_type = "RGBA"; pol.blend_type = "MIX"
    L.new(hi2.outputs[0], pol.inputs["Factor"]); L.new(verd.outputs[2], pol.inputs[6]); pol.inputs[7].default_value = srgb("#d9a066")
    # per-ox brightness -10 % .. +8 %
    bri = nt.nodes.new("ShaderNodeMapRange"); bri.inputs["To Min"].default_value = 0.9; bri.inputs["To Max"].default_value = 1.08
    L.new(oi.outputs["Random"], bri.inputs["Value"])
    mul = nt.nodes.new("ShaderNodeMix"); mul.data_type = "RGBA"; mul.blend_type = "MULTIPLY"; mul.inputs["Factor"].default_value = 1.0
    L.new(pol.outputs[2], mul.inputs[6])
    bc = nt.nodes.new("ShaderNodeCombineColor")
    for i in range(3): L.new(bri.outputs["Result"], bc.inputs[i])
    L.new(bc.outputs[0], mul.inputs[7])
    L.new(mul.outputs[2], b.inputs["Base Color"])
    # metallic drops in the verdigris; roughness high in the hollows, lower on the rubbed points
    met = nt.nodes.new("ShaderNodeMath"); met.operation = "MULTIPLY_ADD"; met.inputs[1].default_value = -0.75; met.inputs[2].default_value = 1.0
    L.new(vg2.outputs[0], met.inputs[0]); L.new(met.outputs[0], b.inputs["Metallic"])
    ro = nt.nodes.new("ShaderNodeMapRange"); ro.inputs["To Min"].default_value = 0.72; ro.inputs["To Max"].default_value = 0.4
    L.new(ao.outputs["AO"], ro.inputs["Value"]); ro.inputs["From Min"].default_value = 0.5; ro.inputs["From Max"].default_value = 1.0
    ron = nt.nodes.new("ShaderNodeMath"); ron.operation = "MULTIPLY_ADD"; ron.inputs[1].default_value = 0.25
    L.new(nz.outputs["Fac"], ron.inputs[0]); L.new(ro.outputs["Result"], ron.inputs[2])
    rsub = nt.nodes.new("ShaderNodeMath"); rsub.operation = "SUBTRACT"; rsub.inputs[1].default_value = 0.12
    L.new(ron.outputs[0], rsub.inputs[0]); L.new(rsub.outputs[0], b.inputs["Roughness"])
    # casting pits + soft hammer unevenness
    pits = nt.nodes.new("ShaderNodeTexNoise"); pits.inputs["Scale"].default_value = 70.0; pits.inputs["Detail"].default_value = 4
    L.new(add.outputs[0], pits.inputs["Vector"])
    bp1 = nt.nodes.new("ShaderNodeBump"); bp1.inputs["Strength"].default_value = 0.18; bp1.inputs["Distance"].default_value = 0.004
    L.new(pits.outputs["Fac"], bp1.inputs["Height"])
    bp2 = nt.nodes.new("ShaderNodeBump"); bp2.inputs["Strength"].default_value = 0.12; bp2.inputs["Distance"].default_value = 0.02
    L.new(nz2.outputs["Fac"], bp2.inputs["Height"]); L.new(bp1.outputs["Normal"], bp2.inputs["Normal"])
    L.new(bp2.outputs["Normal"], b.inputs["Normal"])
    if add_fog: add_fog(m)
    return m
