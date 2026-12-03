"""11052 Bryce Way, San Diego — configuration read by run.py and the tools (bpy-free at import).

Orientation (inferred, REFERENCES.md): the lane face (-Y) looks south-east, the paseo face (+Y) north-west; +X is
north-east.  The listing's daylight photos are afternoon: the paseo face is sunlit (tree shadows in photo 30) and the
lane face is in shade (photo 39).  Photo 01 is dusk, the afterglow to the south-west (left of the frame)."""
from .plan import *
from .shots import SHOTS, BY_NAME, TITLES      # noqa: F401

NAME = "bryce"
TITLE = "11052 Bryce Way"
BLEND = "bryce.blend"
MODULES = ["exterior", "site", "interior_l1", "interior_l2", "interior_l3", "stairs", "landscape"]


def materials():
    """The default library plus this house's palette (colours read from photos 30, 37, 38, 39 in daylight)."""
    from archviz import materials as _m
    M = _m.build_materials()
    M['stucco'] = _m.stucco("Stucco", base=(0.46, 0.34, 0.215, 1))                 # warm sand-tan integral colour
    M['stucco_trim'] = _m.stucco("StuccoTrim", base=(0.48, 0.36, 0.235, 1), mottle=0.05, sand=0.2)
    M['stucco_far'] = _m.stucco("StuccoFar", base=(0.50, 0.41, 0.31, 1), scale=3.0)
    M['stucco_far2'] = _m.stucco("StuccoFar2", base=(0.56, 0.47, 0.36, 1), scale=3.0)
    M['roof_tile'] = _m.roof_tile("RoofTile", c1=(0.19, 0.075, 0.042, 1), c2=(0.24, 0.10, 0.055, 1),
                                  c3=(0.14, 0.055, 0.035, 1), flash=0.18, dirt=0.3)   # red-brown blend (photos 01, 38)
    M['drywall'] = _m.new_mat("Drywall", (0.62, 0.60, 0.56, 1), rough=0.85)         # greige walls (photos 02-12)
    M['structure'] = _m.new_mat("Structure", (0.35, 0.33, 0.30, 1), rough=0.9)
    M['win_frame'] = _m.new_mat("VinylWhite", (0.86, 0.86, 0.84, 1), rough=0.35)
    M['garage_door'] = _m.new_mat("GarageDoor", (0.30, 0.20, 0.11, 1), rough=0.45, spec=0.4)   # tan-brown steel (photos 01, 39)
    M['entry_door'] = _m.new_mat("EntryDoor", (0.26, 0.30, 0.35, 1), rough=0.4)               # grey-blue (photo 30)
    M['entry_groove'] = _m.new_mat("EntryGroove", (0.10, 0.12, 0.14, 1), rough=0.6)
    M['satin_nickel'] = _m.new_mat("SatinNickel", (0.55, 0.55, 0.53, 1), rough=0.3, metal=1.0)
    M['rail'] = _m.new_mat("RailBlack", (0.018, 0.017, 0.016, 1), rough=0.45, metal=0.3)
    M['gutter'] = _m.new_mat("Gutter", (0.40, 0.31, 0.22, 1), rough=0.45)                    # painted to the stucco
    M['concrete_deck'] = _m.noise_mat("ConcreteDeck", (0.42, 0.40, 0.37, 1), (0.36, 0.34, 0.31, 1), scale=12.0, rough=0.85, bump=0.1)
    M['lamp_glass'] = _m.new_mat("LampGlass", (1.0, 0.85, 0.6, 1), rough=0.3, transmission=0.6)
    M['vent'] = _m.new_mat("Vent", (0.08, 0.07, 0.06, 1), rough=0.8)
    M['dry_lawn'] = _m.noise_mat("DryLawn", (0.11, 0.13, 0.05, 1), (0.22, 0.20, 0.09, 1), scale=3.0, rough=0.95, bump=0.3)
    M['grill_cover'] = _m.new_mat("GrillCover", (0.03, 0.03, 0.035, 1), rough=0.6)
    M['room_card'] = _m.new_mat("RoomCard", (0.09, 0.08, 0.07, 1), rough=0.9)
    M['accent_brown'] = _m.new_mat("AccentBrown", (0.10, 0.075, 0.06, 1), rough=0.8)                 # photos 13, 14
    M['accent_yellow'] = _m.new_mat("AccentYellow", (0.66, 0.46, 0.08, 1), rough=0.85)               # photos 18, 19
    M['asphalt'] = _m.noise_mat("AsphaltLane", (0.10, 0.10, 0.105, 1), (0.16, 0.16, 0.165, 1), scale=40.0, rough=0.9, bump=0.2)
    return M


# sky: afternoon sun from the paseo side (the default for the listing-photo matches); run.py builds it, setup_scene
# swaps in the physical daylight sky.
SKY = dict(sun_dir=(-0.45, 0.78, 0.42), sun_energy=3.4, sun_color=(1.0, 0.93, 0.84), strength=0.8, sun_elevation=25.0)
DUSK = dict(sun_dir=(-0.80, 0.58, 0.02), sun_energy=0.0, strength=0.55, sun_elevation=-2.0)


GOLDEN = dict(sun_dir=(-0.62, 0.74, 0.16), sun_energy=3.0, sun_color=(1.0, 0.72, 0.46))   # the film: low sun over the paseo


def setup_scene(scene):
    import os
    from archviz import sky as _sky
    if os.environ.get('BRYCE_DUSK'):
        _dusk(scene)
        return
    if os.environ.get('BRYCE_GOLDEN'):
        _sky.setup_day(scene, sun_dir=GOLDEN['sun_dir'], sun_energy=GOLDEN['sun_energy'], sun_color=GOLDEN['sun_color'],
                       strength=0.7, deepen=0.6, clouds=0.3, shade_warm=1.0)
    else:
        _sky.setup_day(scene, sun_dir=SKY['sun_dir'], sun_energy=SKY['sun_energy'], strength=0.9, deepen=0.8, clouds=0.2,
                       shade_warm=0.6)


def _dusk(scene):
    """Photo 01's blue hour: no sun, a sunset afterglow to the south-west, every window lit (neighbours' room cards
    glow warm), the coach lamps brighter."""
    import bpy
    W = bpy.data.worlds.new("WorldDusk")
    scene.world = W
    W.use_nodes = True
    nt = W.node_tree
    for n in list(nt.nodes):
        nt.nodes.remove(n)
    out = nt.nodes.new("ShaderNodeOutputWorld")
    bg = nt.nodes.new("ShaderNodeBackground")
    bg.inputs["Strength"].default_value = 1.0
    tc = nt.nodes.new("ShaderNodeTexCoord")
    nrm = nt.nodes.new("ShaderNodeVectorMath"); nrm.operation = 'NORMALIZE'
    nt.links.new(nrm.inputs[0], tc.outputs["Generated"])
    sep = nt.nodes.new("ShaderNodeSeparateXYZ"); nt.links.new(sep.inputs[0], nrm.outputs[0])
    # elevation ramp: horizon glow -> deep blue zenith
    el = nt.nodes.new("ShaderNodeValToRGB")
    nt.links.new(el.inputs[0], sep.outputs["Z"])
    cr = el.color_ramp
    cr.elements[0].position, cr.elements[0].color = 0.0, (0.55, 0.36, 0.30, 1)
    cr.elements[1].position, cr.elements[1].color = 0.55, (0.05, 0.08, 0.22, 1)
    e = cr.elements.new(0.12); e.color = (0.34, 0.30, 0.42, 1)
    # the afterglow toward the set sun (DUSK['sun_dir'], south-west, left of photo 01)
    sd = DUSK['sun_dir']
    dot = nt.nodes.new("ShaderNodeVectorMath"); dot.operation = 'DOT_PRODUCT'
    nt.links.new(dot.inputs[0], nrm.outputs[0]); dot.inputs[1].default_value = (sd[0], sd[1], 0.0)
    glow = nt.nodes.new("ShaderNodeMath"); glow.operation = 'POWER'
    clamp = nt.nodes.new("ShaderNodeClamp")
    nt.links.new(clamp.inputs[0], dot.outputs["Value"])
    nt.links.new(glow.inputs[0], clamp.outputs[0]); glow.inputs[1].default_value = 4.0
    low = nt.nodes.new("ShaderNodeMapRange"); low.inputs["From Min"].default_value = 0.35; low.inputs["From Max"].default_value = 0.0
    nt.links.new(low.inputs["Value"], sep.outputs["Z"])
    fac = nt.nodes.new("ShaderNodeMath"); fac.operation = 'MULTIPLY'
    nt.links.new(fac.inputs[0], glow.outputs[0]); nt.links.new(fac.inputs[1], low.outputs["Result"])
    mix = nt.nodes.new("ShaderNodeMix"); mix.data_type = 'RGBA'
    nt.links.new(mix.inputs["Factor"], fac.outputs[0])
    nt.links.new(mix.inputs["A"], el.outputs["Color"])
    mix.inputs["B"].default_value = (1.6, 0.62, 0.22, 1)
    nt.links.new(bg.inputs["Color"], mix.outputs["Result"])
    nt.links.new(out.inputs["Surface"], bg.outputs["Background"])
    sun = bpy.data.objects.get("Sun")
    if sun:
        sun.data.energy = 0.0
    m = bpy.data.materials.get("RoomCard")
    if m:
        b = m.node_tree.nodes["Principled BSDF"]
        b.inputs["Emission Color"].default_value = (1.0, 0.72, 0.42, 1)
        b.inputs["Emission Strength"].default_value = 2.2
    for ob in bpy.data.objects:
        if ob.type == 'LIGHT' and ob.name.startswith(("L_Coach", "L_Bal")):
            ob.data.energy *= 3.0


def before_render(scene, name):
    """Per-photo state: every light restarts from its build-time energy, then each module may adjust."""
    import importlib
    import bpy
    for ob in bpy.data.objects:
        if ob.type == 'LIGHT':
            if '_e0' not in ob:
                ob['_e0'] = ob.data.energy
            ob.data.energy = ob['_e0']
    for mod in MODULES:
        m = importlib.import_module(f"{__package__}.{mod}")
        if hasattr(m, "before_render"):
            m.before_render(scene, name)


# cameras: name -> (location, look-at target, lens mm).  Initial estimates; photo-solved values replace them.
CAMS = {
    'p01': ((14.278, -15.366, 1.355), (11.632, -5.722, 1.355), 18.26),   # cams/p01.json (rms 5.8 px on 57 points)
    'p39': ((-1.2, -3.6, 1.55), (4.0, 1.2, 1.9), 18),            # garage + balcony
    'p30': ((4.6, 13.6, 1.45), (4.3, 9.0, 1.45), 18),            # entry from the paseo
    'p37': ((0.8, 12.4, 1.5), (9.0, 11.2, 3.0), 16),             # paseo walk
    'aerial': ((-20.0, -35.0, 38.0), (6.0, 4.0, 3.0), 30),
    'p04': ((4.55, 9.9, Z2 + 1.30), (2.2, 1.0, Z2 + 1.15), 15),
    'p05': ((1.3, 6.4, Z2 + 1.25), (3.8, 10.6, Z2 + 1.10), 15),
    'p08': ((3.3, 4.7, Z2 + 1.35), (3.0, 0.0, Z2 + 1.25), 15),
    'p09': ((1.05, 2.75, Z2 + 1.35), (2.9, 10.0, Z2 + 1.15), 15),
    'p12': ((1.25, 0.85, Z2 + 1.40), (3.1, 10.0, Z2 + 1.10), 15),
    'p14': ((4.0, 10.0, Z3 + 1.35), (0.1, 8.0, Z3 + 1.20), 15),
    'p15': ((2.6, 6.9, Z3 + 1.40), (2.4, 10.6, Z3 + 1.20), 15),
    'p18': ((3.4, 3.9, Z3 + 1.35), (5.6, 1.2, Z3 + 1.20), 15),
    'p22': ((1.6, 10.3, Z1 + 1.30), (2.4, 7.0, Z1 + 1.10), 15),
    'p23': ((3.3, 8.4, Z1 + 1.30), (1.8, 10.6, Z1 + 1.20), 15),
}
CAM_SHIFT = {'p01': (0.0, 0.1209), 'p30': (0.0, 0.05)}
CAM_RES = {'p01': (1280, 853)}
EXT = ['p01', 'p39', 'p30', 'p37', 'aerial']
EXPOSURE = {}
EXPOSURE_DEFAULT = {'ext': 0.0, 'int': 0.3}
DOF = {}
PHOTO_PAIRS = [('p01', 1), ('p39', 39), ('p30', 30), ('p37', 37)]

GRASS = []
DOORS = dict(static=[], entry=("Entry_Door", (4.08, D - 0.2275), -100))      # hinged at -X, swings in
PROBE_WALLS = []
