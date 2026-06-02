#!/usr/bin/env python3
"""
generate_map.py  –  Creates emp_firstlight.vmf
A minimal but fully functional Empires Mod classic map.

Layout (top-down, +Y = North):
  NF base  (north, y ≈ +5 000)
    Barracks @ (−1000, 5400)   Commander CV @ (0, 4600)   Refinery @ (900, 5000)
  NF cover wall  y = +4 000
  ──────────────────── open field ────────────────────
  Resource B  (1500,  0)      Resource A  (−1500, 0)
  ──────────────────────────────────────────────────
  IMP cover wall  y = −4 000
  IMP base (south, y ≈ −5 000)
    Barracks @ (1000, −5400)   Commander CV @ (0, −4600)   Refinery @ (−900, −5000)

Textures used:
  Ground top   : nature/grassfloor002a   (HL2 grass, always available)
  Cover walls  : concrete/concretewall001a
  Sky boundary : TOOLS/TOOLSSKYBOX
  Hidden faces : TOOLS/TOOLSNODRAW
"""

OUTPUT = r"E:\AI\ClaudeCode\EmpiresMapTest\emp_firstlight.vmf"

NODRAW  = "TOOLS/TOOLSNODRAW"
SKYBOX  = "TOOLS/TOOLSSKYBOX"
GRASS   = "nature/grassfloor002a"
CONC    = "concrete/concretewall001a"

# ---------------------------------------------------------------------------
# ID counters
# ---------------------------------------------------------------------------
_sid = 1; _fid = 100; _eid = 500

def _S(): global _sid; v = _sid; _sid += 1; return v
def _F(): global _fid; v = _fid; _fid += 1; return v
def _E(): global _eid; v = _eid; _eid += 1; return v

# ---------------------------------------------------------------------------
# VMF brush builder
# Plane winding matches the official emp_template.vmf convention.
# Face order: top, bottom, west(x1), east(x2), north(y1), south(y2)
# ---------------------------------------------------------------------------

def make_brush(x1, y1, z1, x2, y2, z2,
               top=NODRAW, bottom=NODRAW,
               west=NODRAW, east=NODRAW,
               north=NODRAW, south=NODRAW,
               color="0 100 105"):
    sid = _S()
    FACES = [
        (f"({x1} {y2} {z2}) ({x2} {y2} {z2}) ({x2} {y1} {z2})", "[1 0 0 0] 0.25", "[0 -1 0 0] 0.25", top),
        (f"({x1} {y1} {z1}) ({x2} {y1} {z1}) ({x2} {y2} {z1})", "[1 0 0 0] 0.25", "[0 -1 0 0] 0.25", bottom),
        (f"({x1} {y2} {z2}) ({x1} {y1} {z2}) ({x1} {y1} {z1})", "[0 1 0 0] 0.25", "[0 0 -1 0] 0.25", west),
        (f"({x2} {y2} {z1}) ({x2} {y1} {z1}) ({x2} {y1} {z2})", "[0 1 0 0] 0.25", "[0 0 -1 0] 0.25", east),
        (f"({x2} {y1} {z1}) ({x1} {y1} {z1}) ({x1} {y1} {z2})", "[1 0 0 0] 0.25", "[0 0 -1 0] 0.25", north),
        (f"({x2} {y2} {z2}) ({x1} {y2} {z2}) ({x1} {y2} {z1})", "[1 0 0 0] 0.25", "[0 0 -1 0] 0.25", south),
    ]
    L = ["\tsolid", "\t{", f'\t\t"id" "{sid}"']
    for plane, uaxis, vaxis, mat in FACES:
        fid = _F()
        L += ["\t\tside", "\t\t{",
              f'\t\t\t"id" "{fid}"', f'\t\t\t"plane" "{plane}"',
              f'\t\t\t"material" "{mat}"', f'\t\t\t"uaxis" "{uaxis}"',
              f'\t\t\t"vaxis" "{vaxis}"', '\t\t\t"rotation" "0"',
              '\t\t\t"lightmapscale" "16"', '\t\t\t"smoothing_groups" "0"',
              "\t\t}"]
    L += ["\t\teditor", "\t\t{", f'\t\t\t"color" "{color}"',
          '\t\t\t"visgroupshown" "1"', '\t\t\t"visgroupautoshown" "1"',
          "\t\t}", "\t}"]
    return "\n".join(L)


def make_wall(x1, y1, x2, y2, z_top=128, color="140 80 50"):
    """Convenience: full-texture solid cover wall on the ground."""
    return make_brush(x1, y1, 0, x2, y2, z_top,
                      top=CONC, bottom=NODRAW,
                      west=CONC, east=CONC, north=CONC, south=CONC,
                      color=color)


# ---------------------------------------------------------------------------
# VMF entity builder
# ---------------------------------------------------------------------------

def make_entity(classname, props=None, origin=None,
                color="220 30 220", connections=None):
    eid = _E()
    L = ["entity", "{", f'\t"id" "{eid}"', f'\t"classname" "{classname}"']
    for k, v in (props or {}).items():
        L.append(f'\t"{k}" "{v}"')
    if connections:
        L += ["\tconnections", "\t{"]
        for k, v in connections.items():
            L.append(f'\t\t"{k}" "{v}"')
        L.append("\t}")
    if origin:
        L.append(f'\t"origin" "{origin[0]} {origin[1]} {origin[2]}"')
    L += ["\teditor", "\t{", f'\t\t"color" "{color}"',
          '\t\t"visgroupshown" "1"', '\t\t"visgroupautoshown" "1"',
          "\t}", "}"]
    return "\n".join(L)


def smokestack(tag, ox, oy, oz=48):
    return make_entity("env_smokestack", {
        "angles": "0 0 0", "BaseSpread": "20", "EndSize": "30",
        "JetLength": "180", "Rate": "20", "renderamt": "150",
        "rendercolor": "232 232 0", "SmokeMaterial": "particle/SmokeStack.vmt",
        "Speed": "30", "SpreadSpeed": "15", "StartSize": "20",
        "targetname": f"{tag}_smoke",
    }, origin=(ox, oy, oz), color="173 254 0")

def resource_trio(tag, ox, oy):
    """resource_point + prop + smokestack + connections."""
    rp = make_entity("emp_resource_point", {
        "angles": "0 0 0", "Enabled": "1",
        "MaxResources": "-1", "ResourcesSecond": "1",
        "targetname": tag,
    }, origin=(ox, oy, 0),
        connections={
            "OnEnable":  f"{tag}_smoke,TurnOn,,0,-1",
            "OnDisable": f"{tag}_smoke,TurnOff,,0,-1",
        }, color="173 254 0")
    prop = make_entity("emp_resource_point_prop", {
        "angles": "0 0 0", "Enabled": "1", "fademindist": "-1",
        "model": "models/props_wasteland/rockgranite02b.mdl",
        "skin": "0", "targetname": f"{tag}_model",
    }, origin=(ox, oy, 0), color="173 254 0")
    smoke = smokestack(tag, ox, oy)
    return [rp, prop, smoke]


# ---------------------------------------------------------------------------
# Map geometry
# ---------------------------------------------------------------------------

MAP_HALF = 6144   # ±6144 → 12 288 × 12 288 units (> 10 000 required)
GND_D    = -64    # ground depth
SKY_Z    = 512    # sky ceiling
SKY_T    = 16
WALL_T   = 32     # sky-boundary wall thickness

X1, X2   = -MAP_HALF, MAP_HALF
Y1, Y2   = -MAP_HALF, MAP_HALF
WX1, WX2 = X1 - WALL_T, X2 + WALL_T
WY1, WY2 = Y1 - WALL_T, Y2 + WALL_T

# Ground (top = grass)
ground   = make_brush(X1, Y1, GND_D, X2, Y2, 0,
                       top=GRASS, color="0 160 0")

# Sky enclosure – each wall's inward face has TOOLSSKYBOX
sky_ceil  = make_brush(X1, Y1, SKY_Z, X2, Y2, SKY_Z+SKY_T, bottom=SKYBOX, color="0 100 200")
sky_north = make_brush(WX1, WY1, GND_D, WX2,  Y1, SKY_Z+SKY_T, south=SKYBOX, color="0 100 200")
sky_south = make_brush(WX1,  Y2, GND_D, WX2, WY2, SKY_Z+SKY_T, north=SKYBOX, color="0 100 200")
sky_west  = make_brush(WX1,  Y1, GND_D,  X1,  Y2, SKY_Z+SKY_T, east=SKYBOX,  color="0 100 200")
sky_east  = make_brush( X2,  Y1, GND_D, WX2,  Y2, SKY_Z+SKY_T, west=SKYBOX,  color="0 100 200")

# Cover walls (128 units tall, 16 units thick, 4096 wide)
# IMP wall at y=−4000: south face is toward the field, north face toward IMP base
imp_wall = make_wall(-2048, -4016, 2048, -4000, z_top=128)
# NF wall at y=+4000: north face is toward the field, south face toward NF base
nf_wall  = make_wall(-2048,  4000, 2048,  4016, z_top=128)

world_brushes = "\n".join([
    ground, sky_ceil, sky_north, sky_south, sky_west, sky_east,
    imp_wall, nf_wall,
])

# ---------------------------------------------------------------------------
# Entities
# ---------------------------------------------------------------------------

ents = []

# ── Lighting ─────────────────────────────────────────────────────────────
ents.append(make_entity("light_environment", {
    "_ambient": "122 140 169 60", "_ambientHDR": "-1 -1 -1 1",
    "_AmbientScaleHDR": "1", "_light": "237 232 209 200",
    "_lightHDR": "-1 -1 -1 1", "_lightscaleHDR": "1",
    "angles": "0 200 0", "pitch": "-30",
}, origin=(0, 0, 64), color="255 255 0"))

# ── Empires globals ───────────────────────────────────────────────────────
ents.append(make_entity("emp_info_params", {
    "ImpReinf": "256", "ImpRes": "200",
    "NFReinf":  "256", "NFRes":  "200",
}, origin=(0, 0, 72)))

ents.append(make_entity("emp_info_map_overview",
    {"angles": "89 0 0"},   origin=(0, 0, 450)))
ents.append(make_entity("emp_info_map_overview",
    {"angles": "89 180 0"}, origin=(64, 0, 450)))

# ═══════════════════════════════════════════════════════════════════════════
# IMP BASE  (south, y ≈ −5 000)
#
#   Layout (top-down):
#       cover wall           y = −4 000
#       commander CV         (    0, −4600)   – clear zone, flanked by nothing
#       barracks             ( 1000, −5400)   – back-right
#       refinery + resource  (−900,  −5000)   – back-left
# ═══════════════════════════════════════════════════════════════════════════
IMP_Y = -5000

ents.append(make_entity("emp_building_imp_barracks", {
    "angles": "0 90 0",   # faces north (+Y) – toward the battlefield
    "model":  "models/Imperial/Buildings/Barracks/imp_barracks.mdl",
    "startBuilt": "1",
}, origin=(1000, -5400, 0)))

ents.append(make_entity("emp_imp_commander", {
    "angles": "0 90 0",
}, origin=(0, -4600, 2)))

ents += resource_trio("ref_imp", -900, IMP_Y)

ents.append(make_entity("emp_building_imp_refinery", {
    "angles": "0 0 0",
    "model":  "models/Imperial/Buildings/Refinery/imp_refinery.mdl",
    "startBuilt": "1", "target": "ref_imp",
}, origin=(-900, IMP_Y, 0)))

# Extra IMP spawn points (team-specific, enabled by default)
for ox in (-256, 0, 256):
    ents.append(make_entity("emp_info_player_imp", {
        "angles": "0 90 0", "spawnEnabled": "1",
    }, origin=(ox, -5100, 2), color="0 100 220"))

# ═══════════════════════════════════════════════════════════════════════════
# NF BASE  (north, y ≈ +5 000)  – mirror of IMP
# ═══════════════════════════════════════════════════════════════════════════
NF_Y = 5000

ents.append(make_entity("emp_building_nf_barracks", {
    "angles": "0 270 0",  # faces south (−Y) – toward the battlefield
    "model":  "models/NF/Buildings/Barracks/nf_barracks.mdl",
    "startBuilt": "1",
}, origin=(-1000, 5400, 0)))

ents.append(make_entity("emp_nf_commander", {
    "angles": "0 270 0",
}, origin=(0, 4600, 2)))

ents += resource_trio("ref_nf", 900, NF_Y)

ents.append(make_entity("emp_building_nf_refinery", {
    "angles": "0 0 0",
    "model":  "models/NF/Buildings/Refinery/nf_refinery.mdl",
    "startBuilt": "1", "target": "ref_nf",
}, origin=(900, NF_Y, 0)))

for ox in (-256, 0, 256):
    ents.append(make_entity("emp_info_player_nf", {
        "angles": "0 270 0", "spawnEnabled": "1",
    }, origin=(ox, 5100, 2), color="220 100 0"))

# ═══════════════════════════════════════════════════════════════════════════
# CONTESTED RESOURCE POINTS  (centre field)
# ═══════════════════════════════════════════════════════════════════════════
for tag, ox, oy in [("ref_ca", -1500, 0), ("ref_cb", 1500, 0)]:
    ents += resource_trio(tag, ox, oy)

# Fallback generic spawns (HL2 standard, near each base)
ents.append(make_entity("info_player_start",
    {"angles": "0 90 0"},  origin=(0, -5200, 2), color="0 255 0"))
ents.append(make_entity("info_player_start",
    {"angles": "0 270 0"}, origin=(0,  5200, 2), color="0 255 0"))

# ---------------------------------------------------------------------------
# Assemble and write VMF
# ---------------------------------------------------------------------------

vmf = f"""versioninfo
{{
\t"editorversion" "400"
\t"editorbuild" "6157"
\t"mapversion" "2"
\t"formatversion" "100"
\t"prefab" "0"
}}
visgroups
{{
}}
viewsettings
{{
\t"bSnapToGrid" "1"
\t"bShowGrid" "1"
\t"bShowLogicalGrid" "0"
\t"nGridSpacing" "16"
\t"bShow3DGrid" "0"
}}
world
{{
\t"id" "1"
\t"mapversion" "2"
\t"classname" "worldspawn"
\t"detailmaterial" "detail/detailsprites"
\t"detailvbsp" "detail.vbsp"
\t"maxpropscreenwidth" "-1"
\t"skyname" "sky_day01_01"
{world_brushes}
}}
{chr(10).join(ents)}
cameras
{{
\t"activecamera" "-1"
}}
cordon
{{
\t"mins" "(-1024 -1024 -1024)"
\t"maxs" "(1024 1024 1024)"
\t"active" "0"
}}
"""

with open(OUTPUT, "w", newline="\n") as f:
    f.write(vmf)

print(f"Written: {OUTPUT}")
print(f"  Brushes  : {_sid - 1}")
print(f"  Faces    : {_fid - 100}")
print(f"  Entities : {_eid - 500}")
