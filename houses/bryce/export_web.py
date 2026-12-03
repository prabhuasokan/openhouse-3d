"""Export the L2 great room (kitchen + dining + living, its walls, windows, stair and furniture) as a GLB for the
web moodboard (houses/bryce/web/).  Run inside Blender on a saved build:

  blender -b houses/bryce/output/v2_local/golden.blend --python-exit-code 1 --python houses/bryce/export_web.py -- \
      houses/bryce/web/room.glb

Everything is baked to world space with modifiers applied, sliced to the L2 band (the ceiling, the cans and the floors
above / below are left out: the page is a dollhouse), given world-scaled box UVs (1 UV unit = 1 m, so the page's
procedural textures keep real scale), and two staging pieces are added for the page: an accent-wall skin on the TV
wall and a living-room rug.  Materials keep their Blender names; the page maps them to its surface groups."""
import sys
import bmesh
import bpy
from mathutils import Vector
sys.path.insert(0, bpy.path.abspath("//../../../.."))
from houses.bryce.plan import Z2, Z_C2, X_GRM   # noqa: E402

OUT = sys.argv[sys.argv.index("--") + 1] if "--" in sys.argv else "room.glb"
ZLO, ZHI = Z2 - 0.32, Z_C2 + 0.02
BOX = (-0.35, 7.05, -0.6, 11.0)
SKIP = ("Ceiling", "Cans", "Roof", "Gutters", "Hills", "Ground", "Lane", "Row_", "Tree", "Paseo", "Lane_Clump",
        "Hardscape", "Patio", "Gate", "PatioWall", "Shell_U", "Shell_Left", "Windows_U", "Windows_Left", "RoomCards",
        "Doors_U", "Trim_U", "Balcony_U1", "Balcony_U3", "Balcony_Rail_U1", "Balcony_Rail_U3", "Fixtures_U1",
        "Fixtures_U3", "Fixtures_U4", "OutdoorFurniture", "Plant_Balcony", "BarrelPlanters", "Hedge", "Floor_L1",
        "Floor_L3", "Baseboards_L1", "Baseboards_L3", "Garage", "Daybed", "Bath1", "Bed_", "Nightstand", "Fan_",
        "AccentWall_", "Beadboard", "WireArt", "Dresser", "TV_Primary", "Drapes_", "Rug_Bed3", "CubeShelf", "Prints",
        "Bath", "Shower", "Towels", "Plant_PrimaryBath", "Pillows_Bed1", "Floor_Garage", "Ceiling_")


def world_bbox(ob):
    cs = [ob.matrix_world @ Vector(c) for c in ob.bound_box]
    return [min(c[i] for c in cs) for i in range(3)], [max(c[i] for c in cs) for i in range(3)]


def wanted(ob):
    if ob.type != 'MESH' or ob.name.startswith(SKIP) or ob.hide_render:
        return False
    lo, hi = world_bbox(ob)
    return lo[0] < BOX[1] and hi[0] > BOX[0] and lo[1] < BOX[3] and hi[1] > BOX[2] and lo[2] < ZHI and hi[2] > ZLO


def box_uv(bm):
    uv = bm.loops.layers.uv.verify()
    for f in bm.faces:
        n = f.normal
        ax = max(range(3), key=lambda i: abs(n[i]))
        a, b = [(1, 2), (0, 2), (0, 1)][ax]
        for lp in f.loops:
            co = lp.vert.co
            lp[uv].uv = (co[a], co[b])


coll = bpy.data.collections.new("WebExport")
bpy.context.scene.collection.children.link(coll)
dg = bpy.context.evaluated_depsgraph_get()
srcs = [ob for ob in bpy.data.objects if wanted(ob)]
for ob in srcs:
    ev = ob.evaluated_get(dg)
    me = bpy.data.meshes.new_from_object(ev, preserve_all_data_layers=False, depsgraph=dg)
    me.transform(ob.matrix_world)
    bm = bmesh.new()
    bm.from_mesh(me)
    nan = [v for v in bm.verts if any(c != c or abs(c) == float('inf') for c in v.co)]
    if nan:                       # the bevel on the sectional / chairs leaves NaN points (Cycles skips them, glTF zeros them)
        bmesh.ops.delete(bm, geom=nan, context='VERTS')
    for (z, keep_above) in ((ZLO, True), (ZHI, False)):
        geom = bm.verts[:] + bm.edges[:] + bm.faces[:]
        bmesh.ops.bisect_plane(bm, geom=geom, plane_co=(0, 0, z), plane_no=(0, 0, 1),
                               clear_inner=keep_above, clear_outer=not keep_above)
    loose = [v for v in bm.verts if not v.link_faces]
    if loose:
        bmesh.ops.delete(bm, geom=loose, context='VERTS')
    if not bm.faces:
        bm.free()
        continue
    bm.normal_update()
    box_uv(bm)
    bm.to_mesh(me)
    bm.free()
    for i, m in enumerate(ob.data.materials):
        if i < len(me.materials):
            me.materials[i] = m
    nob = bpy.data.objects.new("W_" + ob.name, me)
    coll.objects.link(nob)


def add_box(name, mat_name, color, x0, x1, y0, y1, z0, z1):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1.0)
    for v in bm.verts:
        v.co = Vector((x0 if v.co.x < 0 else x1, y0 if v.co.y < 0 else y1, z0 if v.co.z < 0 else z1))
    bm.normal_update()
    box_uv(bm)
    me = bpy.data.meshes.new(name)
    bm.to_mesh(me)
    bm.free()
    m = bpy.data.materials.get(mat_name) or bpy.data.materials.new(mat_name)
    m.diffuse_color = color
    me.materials.append(m)
    coll.objects.link(bpy.data.objects.new(name, me))


# page staging: the TV wall as its own surface, a rug under the coffee table
add_box("W_AccentWall", "AccentWallL2", (0.6, 0.58, 0.54, 1), X_GRM - 0.004, X_GRM - 0.001, 5.12, 9.33, Z2 + 0.12, Z_C2 - 0.01)
add_box("W_Rug", "RugL2", (0.7, 0.66, 0.58, 1), 1.30, 3.10, 7.70, 9.75, Z2 + 0.001, Z2 + 0.012)

for ob in bpy.context.scene.objects:
    ob.select_set(False)
for ob in coll.objects:
    ob.select_set(True)
bpy.context.view_layer.objects.active = coll.objects[0]
bpy.ops.export_scene.gltf(filepath=OUT, export_format='GLB', use_selection=True, export_apply=False, export_lights=False,
                          export_cameras=False, export_materials='EXPORT', export_yup=True, export_texcoords=True,
                          export_normals=True, export_image_format='NONE')
for o in coll.objects:
    o.data.calc_loop_triangles()
tris = sum(len(o.data.loop_triangles) for o in coll.objects)
print(f"[web] {len(coll.objects)} objects from {len(srcs)} sources, {tris} triangles -> {OUT}")
print("[web] materials:", sorted({m.name for o in coll.objects for m in o.data.materials if m}))
