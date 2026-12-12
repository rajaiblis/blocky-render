"""Writes story.json for 'The Bells Ring Before Trouble' (bells-trouble).
usage: .venv/bin/python projects/bells-trouble/make_story.py (from studio folder)"""
import json, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
shots = []

BLUE_SKY = {"top": "#4f86d8", "horizon": "#b4d2f4", "gradientHeight": 0.5, "haze": "#e2edf9", "hazeHeight": 0.06,
            "cloudLight": "#ffffff", "cloudDark": "#aebcd8", "cloudCover": 0.35, "cloudScale": 1.3, "cloudSeed": 5}
DAY_POST = {"toneMapping": "none", "exposure": 0.94, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.95},
            "grade": {"saturation": 1.04, "contrast": 1, "lift": [0, 0, 0], "gain": [1.04, 1, 0.94], "gamma": 1, "vignette": 0}}
DAY_OV = {"sky": BLUE_SKY, "fog": {"color": "#cfdcf2", "density": 0.0028},
          "lights": {"hemi": {"sky": "#dfe6ff", "ground": "#9a948c", "intensity": 0.95},
                     "key": {"color": "#fff0d8", "intensity": 3.2, "from": [0.55, 0.62, 0.6], "shadow": True}},
          "post": DAY_POST}
TENSE_OV = {"sky": {**BLUE_SKY, "top": "#5a7fb8", "cloudCover": 0.55, "cloudDark": "#8a97b4"},
            "fog": {"color": "#b8c2d4", "density": 0.0034},
            "lights": {"hemi": {"sky": "#ccd4e8", "ground": "#8a8478", "intensity": 0.85},
                       "key": {"color": "#ffe8cc", "intensity": 2.7, "from": [0.55, 0.62, 0.6], "shadow": True}},
            "post": {**DAY_POST, "exposure": 0.86, "grade": {"saturation": 0.94, "contrast": 1.03, "lift": [0, 0, 0],
                     "gain": [1.02, 0.99, 0.96], "gamma": 1, "vignette": 0}}}
LATE_SKY = {"top": "#6f7fc0", "horizon": "#f2b98a", "gradientHeight": 0.5, "haze": "#f6d3ae", "hazeHeight": 0.06,
            "cloudLight": "#ffe8d2", "cloudDark": "#b08a96", "cloudCover": 0.34, "cloudScale": 1.2, "cloudSeed": 7}
LATE_OV = {"sky": LATE_SKY, "fog": {"color": "#e8c8ac", "density": 0.0026},
           "lights": {"hemi": {"sky": "#e0c2b2", "ground": "#7a5c4c", "intensity": 0.78},
                      "key": {"color": "#ffdcb4", "intensity": 2.2, "from": [0.5, 0.4, 0.7], "shadow": True}},
           "post": {"toneMapping": "none", "exposure": 0.8, "bloom": {"strength": 0.28, "radius": 0.6, "threshold": 0.95},
                    "ao": {"radius": 1.2, "intensity": 1.0},
                    "grade": {"saturation": 1.07, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.1, 1.0, 0.88], "gamma": 1, "vignette": 0}}}
DUSK_OV = {"sky": {"top": "#6f5a9c", "horizon": "#eda27e", "gradientHeight": 0.55, "haze": "#eab0a0", "hazeHeight": 0.06,
                   "cloudLight": "#f6c8b8", "cloudDark": "#86648c", "cloudCover": 0.42, "cloudScale": 1.2, "cloudSeed": 4},
           "fog": {"color": "#c9a0ac", "density": 0.003},
           "lights": {"hemi": {"sky": "#c09ab2", "ground": "#4c342e", "intensity": 0.9},
                      "key": {"color": "#ffc09a", "intensity": 2.0, "from": [0.4, 0.45, 0.8], "shadow": True}},
           "post": {"toneMapping": "none", "exposure": 0.78, "bloom": {"strength": 0.3, "radius": 0.7, "threshold": 0.93},
                    "grade": {"saturation": 1.08, "contrast": 1, "lift": [0, 0, 0], "gain": [1.12, 1.0, 0.86], "gamma": 1, "vignette": 0}}}
KITCH_OV = {"lights": {"hemi": {"sky": "#e6ddd2", "ground": "#8a7a6a", "intensity": 1.55},
                       "key": {"color": "#ffe6c0", "intensity": 2.5, "from": [-0.55, 0.6, 0.6], "shadow": True}}}

def sc(set_, ov, look="DAY_SUN", params=None, extent=46, focus=(0, 0, -8)):
    d = dict(set=set_, look=look, lookOverrides=ov, shadow={"focus": list(focus), "extent": extent})
    if params: d["setParams"] = params
    return d
SCENES = {
    "aerial": sc("aerialKingdoms", {**DAY_OV, "fog": {"color": "#cfdcf2", "density": 0.0007}}, extent=700, focus=(0, 0, -600)),
    "street": sc("fireStreet", DAY_OV, params={"flames": False, "houses": {"lit": 0}}),
    "streetT": sc("fireStreet", TENSE_OV, params={"flames": False, "houses": {"lit": 0}}),
    "streetLate": sc("fireStreet", LATE_OV, params={"flames": False, "houses": {"lit": 0.25}}),
    "streetDusk": sc("fireStreet", DUSK_OV, "DUSK_MAGENTA", {"houses": {"lit": 0.45}}),
    "water": sc("waterStreet", DAY_OV, params={"houses": {"lit": 0}}),
    "waterT": sc("waterStreet", TENSE_OV, params={"houses": {"lit": 0}}),
    "waterLate": sc("waterStreet", LATE_OV, params={"houses": {"lit": 0.25}}),
    "waterDusk": sc("waterStreet", DUSK_OV, "DUSK_MAGENTA", {"houses": {"lit": 0.45}}),
    "plaza": sc("tabletPlaza", DAY_OV, "DAY_COOL", extent=34, focus=(0, 0, -4)),
    "plazaLate": sc("tabletPlaza", LATE_OV, extent=34, focus=(0, 0, -4)),
    "court": sc("fireCourtyard", DAY_OV, extent=50),
    "courtLate": sc("fireCourtyard", LATE_OV, extent=50),
    "kitchen": sc("kitchen", KITCH_OV, "INTERIOR_NEUTRAL", {"chairs": []}, 26, (-4, 3, -3)),
}

def A(ch, x, z, yaw=0, face="neutralTalk", faces=(), clips=(), talk=False, look=None, **kw):
    a = {"character": ch, "pos": [x, z], "faces": [{"f": 0, "v": face}] + [{"word": w, "v": v} for w, v in faces]}
    if yaw is not None: a["yaw"] = yaw
    if clips: a["clips"] = list(clips)
    if talk: a["talk"] = True
    if look: a["look"] = look
    a.update(kw); return a
def CW(clip, word): return {"clip": clip, "word": word}
def CA(clip, at): return {"clip": clip, "at": at}

def cam(target, frm, push=0.2, whip=None, shake=None, fov=47, to=None, drift=1.4):
    t = list(target); p0 = list(frm)
    near = math.dist(p0, t) < 9.5
    if to: p1 = list(to)
    else:
        f = min(push, 0.06) if near else push
        p1 = [p0[i] + (t[i] - p0[i]) * f for i in range(3)]
        p1[0] += drift * (1 if len(shots) % 2 == 0 else -1)
    keys = []
    if whip: keys += [{"f": -1, "pos": p0, "target": [t[0] + whip, t[1], t[2]]},
                      {"f": 4, "pos": p0, "target": t, "ease": "easeOutCubic"}]
    else: keys += [{"u": 0, "pos": p0, "target": t}]
    keys += [{"u": 1, "pos": p1, "target": t, "ease": "linear"}]
    c = {"fov": fov, "keys": keys}
    if shake: c["shake"] = shake
    return c
def med(x, z, side=3.0, dist=12.0, h=4.4, ty=4.0, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def close(x, z, side=1.6, dist=8.0, h=4.8, ty=4.7, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def wide(x, z, side=7, dist=27, h=8.5, ty=5, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def track(target, frm, delta, shake=None):
    t1 = [target[i] + delta[i] for i in range(3)]; p1 = [frm[i] + delta[i] for i in range(3)]
    c = {"fov": 47, "keys": [{"u": 0, "pos": list(frm), "target": list(target)},
                             {"u": 1, "pos": p1, "target": t1, "ease": "linear"}]}
    if shake: c["shake"] = shake
    return c
IMPACT = lambda f=0: [{"f0": f, "f1": f + 10, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75}]
RUMBLE = lambda f=0, n=50: [{"f0": f, "f1": f + n, "ampDeg": [0.04, 0.5], "mode": "alt", "bursts": 2}]

def crowd(area, n, pal="water", facing=0, mood="calm", walk=0.0, seed=1, cheer=0.0, **kw):
    c = {"palette": pal, "count": n, "area": list(area), "facing": facing, "mood": mood, "seed": seed, "cheer": cheer, **kw}
    if walk: c.update({"walk": walk, "walkDir": 0, "bothWays": True})
    return c
def TOWN(seed=1, mood="calm", walk=0.5, cheer=0.0):
    return [crowd([-8, -64, -3.5, -14], 18, "water", 55, mood, walk, seed, cheer),
            crowd([6.5, -64, 12, -18], 14, "fire", -55, mood, walk, seed + 4, cheer),
            crowd([-8, -110, 12, -70], 20, "water", 0, mood, walk, seed + 3, cheer)]
def SIDES(seed=1, mood="calm", walk=0.5, cheer=0.0):
    return [crowd([-8, -60, -4.5, -6], 16, "water", 60, mood, walk, seed, cheer),
            crowd([6, -60, 12, -6], 16, "fire", -60, mood, walk, seed + 4, cheer)]

def props(*items): return {"type": "props", "items": [dict(i) for i in items]}
def stall(x, z, col):
    return [dict(shape="box", pos=[x, 1.3, z], size=[4.2, 2.6, 2.2], color="#7a5a3c"),
            dict(shape="box", pos=[x, 2.75, z], size=[4.4, 0.3, 2.4], color="#c9a878"),
            dict(shape="box", pos=[x, 7.0, z - 0.2], size=[5.2, 0.35, 3.4], color=col, rotX=14),
            dict(shape="box", pos=[x - 1, 3.2, z], size=[0.9, 0.7, 0.9], color="#d8a03a"),
            dict(shape="box", pos=[x + 0.6, 3.2, z], size=[1.1, 0.6, 0.9], color="#e8e0cc"),
            dict(shape="box", pos=[x - 2.1, 3.4, z], size=[0.35, 6.8, 0.35], color="#6a4a30"),
            dict(shape="box", pos=[x + 2.1, 3.4, z], size=[0.35, 6.8, 0.35], color="#6a4a30")]
def barrel(x, z): return [dict(shape="cyl", pos=[x, 0.9, z], size=[0.75, 1.8], color="#6a4a30")]
def crate(x, z, col="#a87a4a"): return [dict(shape="box", pos=[x, 0.8, z], size=[1.6, 1.6, 1.6], color=col)]
def cart(x, z, col="#c8382c"):
    return [dict(shape="box", pos=[x, 1.6, z], size=[3.6, 1.4, 2.2], color="#8a6a42"),
            dict(shape="cyl", pos=[x - 1.2, 0.8, z + 1.15], size=[0.8, 0.25], color="#4a3626", rotX=90),
            dict(shape="cyl", pos=[x + 1.2, 0.8, z + 1.15], size=[0.8, 0.25], color="#4a3626", rotX=90),
            dict(shape="box", pos=[x, 2.6, z], size=[3.2, 0.7, 1.8], color=col)]
def fountain(x, z):
    return [dict(shape="cyl", pos=[x, 0.7, z], size=[4.6, 1.4], color="#b8b0a0"),
            dict(shape="cyl", pos=[x, 2.2, z], size=[0.7, 3.2], color="#a89f8e"),
            dict(shape="cyl", pos=[x, 3.9, z], size=[1.7, 0.5], color="#b8b0a0")]
FOUNTAIN_WATER = lambda x, z: {"type": "water", "pos": [x, 1.45, z], "size": [7.4, 7.4], "deep": "#2a7a9e",
                               "light": "#7ac4de", "line": "#dff4fc", "lineAmount": 0.4, "glint": 0.6}
STEAM = lambda pos, n=12, size=6, color="#e6e2de", op=0.32, rise=8: {"type": "steam", "pos": list(pos), "count": n,
        "spread": 7, "rise": rise, "size": size, "color": color, "opacity": op}
EMBERS = lambda c=(0, 9, -16), n=140: {"type": "embers", "count": n, "box": [50, 22, 50], "centre": list(c), "size": 0.13, "gain": 0.9}
STREET_PROPS = lambda: props(*(stall(-6.4, -22, "#c8382c") + stall(8.2, -32, "#2f8f83") + barrel(-8.2, -5) +
                               crate(6.8, -9) + cart(-5.5, -36)))
MARKET_PROPS = lambda: props(*(stall(-7, -18, "#c8382c") + stall(7.5, -24, "#e8a03a") + stall(-7.5, -34, "#2f8f83") +
                               barrel(5.5, -8) + crate(-4.5, -10) + cart(6, -38, "#31556e")))

# ---- hero bell tower at end of street, front face +Z. Bell swing = rotZ alternation.
TX, TZ = 10.5, -32.0
def tower(swing=0, door_open=False):
    items = [
        dict(shape="box", pos=[TX, 11, TZ], size=[11, 22, 10], color="#8a7f78"),
        dict(shape="box", pos=[TX, 22.6, TZ], size=[12.4, 1.3, 11.4], color="#6e625c"),
        dict(shape="box", pos=[TX - 3.1, 25.4, TZ], size=[8.2, 0.7, 11.6], color="#4a3a44", rotZ=30),
        dict(shape="box", pos=[TX + 3.1, 25.4, TZ], size=[8.2, 0.7, 11.6], color="#54424e", rotZ=-30),
        dict(shape="box", pos=[TX, 28.6, TZ], size=[0.5, 2.6, 0.5], color="#d8a83a", glow=0.3),
        # belfry opening + arch trim
        dict(shape="box", pos=[TX, 19.2, TZ + 5.06], size=[5.6, 5.4, 0.25], color="#241e26"),
        dict(shape="box", pos=[TX, 22.1, TZ + 5.12], size=[6.4, 0.7, 0.3], color="#c9bda8"),
        dict(shape="box", pos=[TX - 3.0, 19.2, TZ + 5.12], size=[0.7, 5.6, 0.3], color="#c9bda8"),
        dict(shape="box", pos=[TX + 3.0, 19.2, TZ + 5.12], size=[0.7, 5.6, 0.3], color="#c9bda8"),
        # bell (swings by rotZ + x offset), capped glow
        dict(shape="box", pos=[TX, 21.3, TZ + 5.3], size=[4.6, 0.55, 0.55], color="#5a4230", rotZ=swing * 0.5),
        dict(shape="cyl", pos=[TX + swing * 0.14, 19.6, TZ + 5.35], size=[1.85, 2.9], color="#d8a83a", rotZ=swing, glow=0.32),
        dict(shape="cyl", pos=[TX + swing * 0.14, 18.05, TZ + 5.35], size=[2.15, 0.5], color="#b8862e", rotZ=swing, glow=0.25),
        dict(shape="cyl", pos=[TX + swing * 0.3, 17.45, TZ + 5.35], size=[0.42, 0.8], color="#6e5426"),
        # slit windows with mullions
        dict(shape="box", pos=[TX, 14.6, TZ + 5.06], size=[1.5, 3.2, 0.2], color="#2c3444"),
        dict(shape="box", pos=[TX, 14.6, TZ + 5.18], size=[0.22, 3.2, 0.1], color="#c9bda8"),
        dict(shape="box", pos=[TX, 9.8, TZ + 5.06], size=[1.5, 3.2, 0.2], color="#2c3444"),
        dict(shape="box", pos=[TX, 9.8, TZ + 5.18], size=[1.5, 0.22, 0.1], color="#c9bda8"),
        # stone bands + corner quoins (detail)
        dict(shape="box", pos=[TX, 6.4, TZ + 5.04], size=[11.2, 0.55, 0.18], color="#a2988c"),
        dict(shape="box", pos=[TX, 12.2, TZ + 5.04], size=[11.2, 0.55, 0.18], color="#a2988c"),
        dict(shape="box", pos=[TX, 16.9, TZ + 5.04], size=[11.2, 0.55, 0.18], color="#a2988c"),
        # locked door + lock + steps
        dict(shape="box", pos=[TX, 3.1, TZ + 5.08], size=[3.4, 6.2, 0.3], color="#3a2a30" if not door_open else "#17121a"),
        dict(shape="box", pos=[TX, 3.1, TZ + 5.26], size=[0.28, 6.2, 0.12], color="#5a4230"),
        dict(shape="box", pos=[TX + 0.75, 3.2, TZ + 5.34], size=[0.75, 0.95, 0.3], color="#d8a83a", glow=0.3),
        dict(shape="box", pos=[TX, 0.3, TZ + 6.6], size=[5.2, 0.6, 3.2], color="#9a8f84"),
        dict(shape="box", pos=[TX, 0.12, TZ + 9.5], size=[7.5, 0.24, 3.4], color="#857a70"),
    ]
    return props(*items)
TOWER_CAM = lambda push=0.16: cam([2.5, 8.6, -24], [-7.5, 5.6, 10], push=push)   # Bram fg, whole tower
TOWER_WIDE = lambda push=0.13: cam([3, 9.2, -26], [-10, 8.5, 17], push=push)
TOWER_LOW = lambda push=0.12: cam([7.5, 13.5, -27], [-4.5, 1.9, 2], push=push)  # looming low angle

# ---- bridge over river (deck along -Z at x=0, top y~0.1), crack, collapse
def bridge(state="whole"):  # whole | crack | drop
    items = []
    segs = [(-11, 0), (-19, 0), (-27, 0)]  # z centres, length 8 each
    for i, (zc, _) in enumerate(segs):
        if state == "drop" and i == 1:
            items.append(dict(shape="box", pos=[0, -1.7, zc - 0.6], size=[7, 0.8, 8.4], color="#9a8a76", rotX=17))
        else:
            items.append(dict(shape="box", pos=[0, -0.3, zc], size=[7, 0.8, 8.4], color="#a8947c"))
    for side in (-3.35, 3.35):
        for zc in range(-8, -32, -4):
            if state == "drop" and -23 < zc < -15: continue
            items.append(dict(shape="box", pos=[side, 1.15, zc], size=[0.4, 2.3, 0.4], color="#7a6248"))
        if state == "drop":
            items.append(dict(shape="box", pos=[side, 2.35, -11.5], size=[0.45, 0.4, 9], color="#8a6e50"))
            items.append(dict(shape="box", pos=[side, 2.35, -27.5], size=[0.45, 0.4, 9], color="#8a6e50"))
            items.append(dict(shape="box", pos=[side, 0.4, -19.5], size=[0.45, 0.4, 8], color="#8a6e50", rotX=17))
        else:
            items.append(dict(shape="box", pos=[side, 2.35, -19], size=[0.45, 0.4, 24.5], color="#8a6e50"))
            items.append(dict(shape="box", pos=[side, 1.35, -19], size=[0.35, 0.3, 24.5], color="#7a6248"))
    # stone piers + banks
    items += [dict(shape="box", pos=[0, -2.2, -14.5], size=[6, 4, 2.2], color="#8a7f78"),
              dict(shape="box", pos=[0, -2.2, -24], size=[6, 4, 2.2], color="#8a7f78"),
              dict(shape="box", pos=[-9, -0.4, -19], size=[11, 0.8, 26], color="#7d8a5e"),
              dict(shape="box", pos=[9, -0.4, -19], size=[11, 0.8, 26], color="#7d8a5e")]
    if state in ("crack", "drop"):
        for j, (cx, cz, rz) in enumerate([(0.4, -15.5, 24), (-0.5, -17.5, -30), (0.5, -19.5, 38), (-0.4, -21.5, -22)]):
            y = 0.16 if state == "crack" else -0.9 - j * 0.35
            items.append(dict(shape="box", pos=[cx, y, cz], size=[0.55, 0.14, 3.4], color="#241e1a", rotY=rz))
        for (rx, rz2) in [(-1.8, -16.5), (2.0, -20.5), (-2.4, -22)]:
            items.append(dict(shape="box", pos=[rx, 0.35, rz2], size=[0.9, 0.6, 0.9], color="#8a7a64", rotY=20))
    return props(*items)
RIVER = lambda deep="#2a7a9e": {"type": "water", "pos": [0, -0.55, -19], "size": [46, 30], "deep": deep,
                                "light": "#7ac4de", "line": "#dff4fc", "lineAmount": 0.42, "glint": 0.65}
def roof_slide(x, z):
    return props(dict(shape="box", pos=[x, 6.8, z], size=[8.5, 0.6, 6.5], color="#a03a30", rotZ=24, rotX=8),
                 dict(shape="box", pos=[x + 2.5, 0.5, z + 3.5], size=[3.2, 0.9, 2.6], color="#8a332a", rotY=18),
                 dict(shape="box", pos=[x - 2, 0.4, z + 4.5], size=[2.4, 0.8, 2.0], color="#b04434", rotY=-24))
def boat(x, z, col="#31556e"):
    return [dict(shape="box", pos=[x, 0.5, z], size=[2.6, 1.1, 6.5], color=col),
            dict(shape="cyl", pos=[x, 3.4, z], size=[0.22, 5.6], color="#6a4a30"),
            dict(shape="box", pos=[x + 0.9, 3.8, z], size=[0.18, 3.4, 2.6], color="#f2ead8")]
def sandwich(x, y, z):
    return [dict(shape="box", pos=[x, y, z], size=[1.5, 0.35, 1.1], color="#e8c898"),
            dict(shape="box", pos=[x, y + 0.3, z], size=[1.5, 0.22, 1.1], color="#7ac46a"),
            dict(shape="box", pos=[x, y + 0.55, z], size=[1.5, 0.35, 1.1], color="#e8c898")]
def chimney_fall(x, z):
    return props(dict(shape="box", pos=[x, 5.2, z], size=[1.7, 6.5, 1.7], color="#9a5a48", rotZ=21),
                 dict(shape="box", pos=[x + 3.4, 0.6, z + 2], size=[1.5, 1.1, 1.5], color="#8a4e3e", rotY=30),
                 dict(shape="box", pos=[x + 1.8, 0.4, z + 3.6], size=[1.1, 0.8, 1.1], color="#a86652", rotY=-18))

def S(id_, cue, scene, actors=(), camera=None, crowds=(), vfx=(), **kw):
    s = {"id": id_, "cue": cue, **SCENES[scene], "actors": list(actors), "camera": camera}
    if crowds: s["crowds"] = list(crowds)
    if vfx: s["vfx"] = list(vfx)
    s.update(kw); shots.append(s); return s

UP = [0.05, -0.05]
# ---------------------------------------------------------------- premise (bright morning)
S("01_aerial", 0, "aerial", camera=cam([0, 0, -260], [38, 148, 128], push=0.14, fov=50),
  sfx=[{"type": "transition", "at": 0}])
S("02_bells_before_trouble", 6, "street",
  actors=[A("bram", -3.5, -6, yaw=55, face="neutralTalk", talk=True, look=UP)],
  crowds=TOWN(1), camera=TOWER_CAM(), vfx=[tower(6), STREET_PROPS()],
  sfx=[{"type": "bell_pop", "word": 7}])
S("03_nobody_rings", 11, "street",
  actors=[A("bram", -2.5, -5, yaw=35, face="neutralTalk", faces=[(13, "blank")], talk=True, look=UP),
          A("kid", -6, -9, yaw=45, face="blank", look=UP)],
  crowds=TOWN(3), camera=med(-2.5, -5, side=4.4, dist=12.5, ty=4.4),
  vfx=[tower(-5), STREET_PROPS()], sfx=[{"type": "pop_soft", "word": 13}])
S("04_locked_door", 17, "street",
  actors=[A("bram", -1, -14, yaw=48, face="deadpan", talk=True, look=[0.04, 0.01]),
          A("guard", -5.5, -10, yaw=40, face="blank", prop="spear")],
  camera=cam([6.5, 4.2, -22], [-4.5, 4.4, -2], push=0.16),
  vfx=[tower(0), props(*(barrel(-7.5, -16) + crate(2, -12)))],
  sfx=[{"type": "click", "word": 21}])
S("05_ten_minutes", 22, "street",
  actors=[A("bram", -3.5, -6, yaw=50, face="neutralTalk", talk=True, look=UP),
          A("mother", -7, -9, yaw=40, face="worried", look=UP)],
  crowds=TOWN(5), camera=TOWER_WIDE(), vfx=[tower(7), STREET_PROPS(), EMBERS()],
  sfx=[{"type": "clock_tick", "at": 0, "gain": -5}])
S("06_bells_start", 28, "street",
  actors=[A("bram", -2, -5.5, yaw=32, face="blank", faces=[(30, "hollowShock")], talk=True, look=UP)],
  crowds=TOWN(7, "stunned", 0.15), camera=close(-2, -5.5, side=-2.4, dist=8.4),
  vfx=[tower(-8), STREET_PROPS()], sfx=[{"type": "riser", "at": 0, "lead": 1.84}])
S("07_ding_one", 30, "street",
  actors=[A("bram", -3.5, -6, yaw=55, face="hollowShock", talk=True, look=UP)],
  crowds=TOWN(9, "stunned", 0.1), camera=TOWER_CAM(0.1), vfx=[tower(11), STREET_PROPS()],
  sfx=[{"type": "bell_pop", "word": 30}])
S("08_ding_two", 31, "street",
  actors=[A("sister", -1.5, -5.5, yaw=30, face="blank", look=UP),
          A("bram", -5.5, -8, yaw=45, face="blank", look=UP)],
  camera=med(-1.5, -5.5, side=4.2, dist=12, ty=4.4), vfx=[tower(-11), STREET_PROPS()],
  sfx=[{"type": "bell_pop", "word": 31}])
S("09_ding_three", 32, "street",
  actors=[A("bram", -3.5, -6, yaw=55, face="blank", talk=True, look=UP)],
  crowds=TOWN(11, "stunned", 0.1), camera=TOWER_LOW(), vfx=[tower(10), STREET_PROPS()],
  sfx=[{"type": "bell_pop", "word": 32}])
S("10_slow_clear", 33, "street",
  actors=[A("bram", -1.5, -5.5, yaw=25, face="neutralTalk", talk=True, look=UP)],
  camera=close(-1.5, -5.5, side=2.4, dist=8.2), vfx=[tower(-6), STREET_PROPS()],
  sfx=[{"type": "pop_soft_in", "word": 35}])
S("11_everyone_moves", 36, "street",
  actors=[A("bram", -3, -6, yaw=40, face="neutralTalk", talk=True, look=UP),
          A("mother", 3.5, -8, yaw=None, face="worried", clips=[CA("walk", -10)], to=[3.5, -18]),
          A("kid", 6.5, -6, yaw=None, face="worried", clips=[CA("runLeaning", -10)], to=[6.5, -16])],
  crowds=TOWN(13, "worried", 0.65), camera=wide(0, -8, dist=25, h=8, ty=5.5),
  vfx=[tower(8), STREET_PROPS()], sfx=[{"type": "whoosh_quick", "word": 41}])
S("11b_looks_up", 39, "street",
  actors=[A("mother", -2, -6, yaw=38, face="hollowShock", look=UP),
          A("kid", 1.5, -7.5, yaw=-28, face="blank", look=UP)],
  crowds=TOWN(14, "stunned", 0.2), camera=med(-0.5, -6.5, side=-4.4, dist=11.5, ty=4.6),
  vfx=[tower(-9), STREET_PROPS()], sfx=[{"type": "pop_soft", "word": 40}])
S("12_bakers_carts", 42, "street",
  actors=[A("baker", -4.5, -10, yaw=None, face="worried", clips=[CA("walk", -10)], to=[-4.5, -20]),
          A("bram", 1.5, -5.5, yaw=-15, face="neutralTalk", talk=True)],
  crowds=SIDES(15, "worried", 0.55), camera=track([-1, 4.4, -8], [5.5, 5, 4], [0, 0, -9]),
  vfx=[tower(-7), props(*(cart(-4.5, -13.5) + stall(8.2, -30, "#2f8f83") + barrel(-8, -6)))],
  sfx=[{"type": "pop_soft", "word": 44}])
S("13_mothers_kids", 47, "street",
  actors=[A("mother", -3, -7, yaw=30, face="worried", clips=[CW("castUpBoth", 49)]),
          A("kid", 2.5, -4, yaw=None, face="worried", clips=[CA("runLeaning", -10)], to=[-0.5, -9])],
  crowds=SIDES(17, "worried", 0.5), camera=med(-1, -7, side=-4.4, dist=12.5, ty=4.2),
  vfx=[tower(6), STREET_PROPS()], sfx=[{"type": "pop_b", "word": 49}])
S("14_guard_helmet", 51, "street",
  actors=[A("guard", -2.5, -7, yaw=38, face="blank", faces=[(55, "dotSmile")],
           clips=[CW("handUpQuick", 55)], prop="spear"),
          A("bram", -6, -4.5, yaw=28, face="neutralTalk", talk=True)],
  crowds=TOWN(19, "worried", 0.45), camera=med(-3.5, -6.5, side=4.6, dist=12.5, ty=4.3),
  vfx=[tower(-6), STREET_PROPS()], sfx=[{"type": "click", "word": 55}])
S("15_last_spring", 57, "street",
  actors=[A("baker", -4, -12, yaw=35, face="hollowShock", look=UP),
          A("bram", 1, -5.5, yaw=-20, face="neutralTalk", talk=True)],
  crowds=SIDES(21, "panic", 0.5), camera=cam([-1, 6.5, -16], [6, 5.2, 2], push=0.16),
  vfx=[tower(9), roof_slide(-8, -24), STEAM([-6, 3, -20], n=7, size=3.5, color="#c9b8a8", op=0.28)],
  sfx=[{"type": "transition", "at": 0}, {"type": "riser_burst", "at": 0, "lead": 2.31}])
S("16_roof_slid", 61, "street",
  actors=[A("bram", -1.5, -5.5, yaw=22, face="blank", talk=True, look=[-0.04, -0.03])],
  camera=close(-1.5, -5.5, side=-2.4, dist=8.4),
  vfx=[tower(-8), roof_slide(-8, -24), STREET_PROPS()],
  sfx=[{"type": "pop_soft", "word": 62}])
S("17_nobody_under", 65, "street",
  actors=[A("bram", -3.5, -6, yaw=48, face="neutralTalk", talk=True, look=UP),
          A("baker", -7, -11, yaw=45, face="dotSmile")],
  crowds=TOWN(23, "calm", 0.4), camera=TOWER_CAM(), vfx=[tower(5), roof_slide(-9, -26), STREET_PROPS()],
  sfx=[{"type": "pop_soft_in", "word": 69}])
S("18_river_jumped", 74, "water",
  actors=[A("bram", -3, -6, yaw=40, face="neutralTalk", talk=True, look=[0.04, 0.02]),
          A("guard", 4.5, -9, yaw=-30, face="worried", prop="spear")],
  crowds=SIDES(25, "worried", 0.5), camera=wide(0, -10, dist=25, h=8.5, ty=5),
  vfx=[bridge(), RIVER(), props(*(boat(-8.5, -22) + boat(8.5, -16, "#a03a30")))],
  sfx=[{"type": "transition", "at": 0}, {"type": "splash", "word": 78}])
S("19_boats_tied", 81, "water",
  actors=[A("bram", -2, -5.5, yaw=28, face="neutralTalk", talk=True)],
  camera=med(-2, -5.5, side=4.4, dist=12, ty=4.2),
  vfx=[bridge(), RIVER(), props(*(boat(-8.5, -20) + barrel(5.5, -8) + crate(-6.5, -11)))],
  sfx=[{"type": "pop_soft", "word": 83}])
S("20_never_wrong", 90, "street",
  actors=[A("bram", -3.5, -6, yaw=55, face="smug", talk=True, look=UP)],
  crowds=TOWN(27), camera=TOWER_LOW(0.14), vfx=[tower(8), STREET_PROPS()],
  sfx=[{"type": "bell_pop", "word": 91}])
S("21_my_name_bram", 100, "street",
  actors=[A("bram", -1, -5.5, yaw=12, face="neutralTalk", talk=True, clips=[CW("handUpQuick", 103)])],
  crowds=TOWN(29), camera=med(-1, -5.5, side=3.8, dist=12),
  vfx=[tower(-5), STREET_PROPS()], sfx=[{"type": "pop_soft_in", "word": 103}])
S("22_not_listen", 105, "street",
  actors=[A("bram", -1, -5.5, yaw=8, face="smug", faces=[(108, "deadpan")], talk=True, look=[-0.04, 0])],
  camera=close(-1, -5.5, side=-2.2, dist=8.2), vfx=[tower(6), STREET_PROPS()],
  sfx=[{"type": "pop_b", "word": 108}])
S("23_ten_minutes_bram", 111, "plaza",
  actors=[A("bram", 0, -5, yaw=0, face="smug", talk=True, clips=[CW("shrugOut", 114)])],
  crowds=[crowd([-18, -18, -8, -5], 16, "fire", 40, "cheer", 0.2, 31, 0.25),
          crowd([8, -18, 18, -5], 16, "water", -40, "cheer", 0.2, 35, 0.25)],
  camera=wide(0, -5, dist=22, h=7.5, ty=4.8), vfx=[MARKET_PROPS()],
  sfx=[{"type": "transition", "at": 0}, {"type": "crowd_cheer", "dur": "shot", "gain": -14}])
S("24_always_say", 118, "plaza",
  actors=[A("bram", 0, -5, yaw=0, face="neutralTalk", talk=True),
          A("kid", -4.5, -7, yaw=35, face="happyArcs"), A("sister", 4.5, -7, yaw=-35, face="happyArcs")],
  camera=med(0, -5, side=-3.8, dist=12), vfx=[MARKET_PROPS()],
  sfx=[{"type": "clock_tick", "at": 0, "gain": -6}])
S("25_plenty", 124, "plaza",
  actors=[A("bram", 0, -5, yaw=0, face="smug", faces=[(127, "bigHappy")], talk=True,
           clips=[CW("castUpBoth", 127)])],
  crowds=[crowd([-16, -16, -8, -6], 12, "fire", 40, "cheer", 0.15, 37, 0.3),
          crowd([8, -16, 16, -6], 12, "water", -40, "cheer", 0.15, 39, 0.3)],
  camera=close(0, -5, side=2.0, dist=8.2), vfx=[MARKET_PROPS()],
  sfx=[{"type": "bell_pop", "word": 127}])
S("26_sandwich_chimney", 128, "street",
  actors=[A("bram", -2, -6, yaw=30, face="happyArcs", talk=True, look=[0.02, 0.03])],
  crowds=SIDES(41, "panic", 0.55), camera=med(-2, -6, side=4.4, dist=12.5, ty=4.3),
  vfx=[tower(-9), chimney_fall(-7.5, -18), props(*sandwich(-0.6, 3.6, -5.2)),
       STEAM([-5, 2.5, -15], n=9, size=5, color="#c9b8a8", op=0.4)],
  sfx=[{"type": "transition", "at": 0}, {"type": "pop_soft", "word": 132}])
S("27_race_flooded", 136, "water",
  actors=[A("bram", 1.5, -3, yaw=None, face="bigHappy", talk=True, clips=[CA("runLeaning", -10)], to=[1.5, -16]),
          A("kid", -3.5, -4, yaw=None, face="worried", clips=[CA("runLeaning", -10)], to=[-3.5, -13])],
  crowds=[crowd([-8, -50, -5, -14], 12, "water", 55, "worried", 0.45, 43)],
  camera=track([0, 4.4, -5], [6, 5, 6.5], [0, 0, -11]),
  vfx=[bridge(), RIVER(), props(*(boat(8.5, -20) + barrel(-6.5, -10)))],
  sfx=[{"type": "whoosh_air", "at": 0}, {"type": "splash", "word": 142}])
S("28_grandma_gift", 144, "kitchen",
  actors=[A("grandma", -5, -4, yaw=38, face="dotSmile", talk=True, clips=[CW("pointUp", 148)]),
          A("bram", -1.2, -6.5, yaw=-42, face="neutralTalk")],
  camera=cam([-3.4, 4.2, -5], [7.5, 4.6, 3.5], push=0.18, fov=40),
  setParams={"chairs": [], "table": {"x": -3.2, "z": -8.8, "length": 5.5, "width": 2.2, "height": 1.5}},
  vfx=[props(dict(shape="cyl", pos=[-2.4, 1.85, -7.6], size=[0.8, 0.45], color="#31556e"),
             dict(shape="box", pos=[2.5, 3.2, -10.4], size=[4.5, 6.4, 0.8], color="#6a4a30"),
             dict(shape="box", pos=[-8.5, 5.5, -10.5], size=[3.4, 4.2, 0.3], color="#bcd6f2", glow=0.5))],
  sfx=[{"type": "transition", "at": 0}, {"type": "bell_pop", "word": 150}])
S("29_gifts_wait", 153, "kitchen",
  actors=[A("bram", -1.5, -5.5, yaw=-25, face="smug", talk=True),
          A("grandma", -5.5, -4.5, yaw=42, face="laugh")],
  camera=close(-2.5, -5.5, side=2.6, dist=8.6),
  setParams={"chairs": [], "table": {"x": -3.2, "z": -8.8, "length": 5.5, "width": 2.2, "height": 1.5}},
  sfx=[{"type": "pop_soft_in", "word": 160}])

# ---------------------------------------------------------------- quiet morning, race, bells again
S("30_quietest_morning", 162, "court",
  actors=[A("bram", -2, -6, yaw=25, face="happyArcs", talk=True),
          A("sister", 2.5, -7, yaw=-25, face="bigHappy")],
  crowds=[crowd([-20, -18, -9, -6], 14, "water", 40, "calm", 0.3, 45),
          crowd([9, -18, 20, -6], 14, "fire", -40, "calm", 0.3, 47)],
  camera=wide(0, -7, dist=24, h=8, ty=5),
  vfx=[props(*fountain(6.5, -15)), FOUNTAIN_WATER(6.5, -15), EMBERS((0, 8, -14), 90)],
  sfx=[{"type": "transition", "at": 0}])
S("30b_quietest", 165, "court",
  actors=[A("sister", 0, -6, yaw=5, face="bigHappy", clips=[CW("castUpBoth", 166)]),
          A("bram", -4, -8, yaw=35, face="happyArcs")],
  camera=med(0, -6, side=4.2, dist=11.5, ty=4.3),
  vfx=[props(*fountain(6.5, -15)), FOUNTAIN_WATER(6.5, -15), props(*(stall(-8.5, -18, "#2f8f83") + barrel(6, -7)))],
  sfx=[{"type": "pop_soft_in", "word": 166}])
S("31_blue_sky_fountain", 168, "court",
  actors=[A("baker", -4.5, -8, yaw=30, face="laugh", clips=[CW("castUpBoth", 172)]),
          A("bram", 1, -5.5, yaw=-15, face="neutralTalk", talk=True)],
  camera=med(-1.5, -7, side=-4.4, dist=12.5, ty=4.4),
  vfx=[props(*fountain(5.5, -14)), FOUNTAIN_WATER(5.5, -14), props(*(stall(-8, -20, "#c8382c") + barrel(7.5, -7)))],
  sfx=[{"type": "splash", "word": 170}, {"type": "pop_soft", "word": 172}])
S("32_race_sister", 174, "plaza",
  actors=[A("bram", 1.8, -2.5, yaw=None, face="bigHappy", talk=True, clips=[CA("runLeaning", -10)], to=[1.8, -17]),
          A("sister", -2.2, -3.5, yaw=None, face="bigHappy", clips=[CA("runLeaning", -10)], to=[-2.2, -15])],
  crowds=[crowd([-9, -44, -5.5, -12], 14, "fire", 55, "cheer", 0.3, 49, 0.2),
          crowd([6, -44, 11, -12], 14, "water", -55, "cheer", 0.3, 51, 0.2)],
  camera=track([0, 4.4, -4], [6.2, 5, 7], [0, 0, -12]),
  vfx=[MARKET_PROPS()], sfx=[{"type": "transition", "at": 0}, {"type": "whoosh_air", "at": 0}])
S("33_winning_easily", 180, "plaza",
  actors=[A("bram", 0.5, -6, yaw=None, face="smug", talk=True, clips=[CA("runLeaning", -10)], to=[0.5, -14]),
          A("sister", -3.5, -8, yaw=None, face="worried", clips=[CA("runLeaning", -10)], to=[-3.5, -14])],
  camera=track([-1, 4.4, -7], [5.5, 4.9, 4.5], [0, 0, -7]), vfx=[MARKET_PROPS()],
  sfx=[{"type": "whoosh_quick", "at": 0}])
S("34_then_ding", 182, "streetT",
  actors=[A("bram", -2, -5.5, yaw=35, face="bigHappy", faces=[(183, "blank")], talk=True, look=UP),
          A("sister", -5.5, -8, yaw=40, face="blank", look=UP)],
  crowds=TOWN(53, "stunned", 0.1), camera=med(-2.5, -6, side=4.4, dist=12.5, ty=4.6),
  vfx=[tower(9), STREET_PROPS()],
  sfx=[{"type": "transition", "at": 0}, {"type": "bell_pop", "word": 183}])
S("35_one_bell_soft", 184, "streetT",
  actors=[A("bram", -3.5, -6, yaw=55, face="blank", talk=True, look=UP)],
  camera=TOWER_CAM(0.1), vfx=[tower(-8), STREET_PROPS()],
  sfx=[{"type": "pop_soft", "word": 186}])
S("36_ding_faster_a", 189, "streetT",
  actors=[A("sister", -1.5, -5.5, yaw=28, face="worried", look=UP),
          A("bram", -5.5, -8, yaw=45, face="blank", look=UP)],
  crowds=TOWN(55, "stunned", 0.1), camera=close(-1.5, -5.5, side=-2.4, dist=8.4),
  vfx=[tower(11), STREET_PROPS()], sfx=[{"type": "bell_pop", "word": 189}])
S("37_ding_faster_b", 190, "streetT",
  actors=[A("bram", -3.5, -6, yaw=55, face="worried", talk=True, look=UP)],
  camera=TOWER_LOW(0.1), vfx=[tower(-11), STREET_PROPS()],
  sfx=[{"type": "bell_pop", "word": 190}])
S("38_faster_now", 191, "streetT",
  actors=[A("bram", -1.5, -5.5, yaw=25, face="nervous", talk=True, look=UP)],
  crowds=TOWN(57, "stunned", 0.12), camera=med(-1.5, -5.5, side=4.2, dist=12, ty=4.5),
  vfx=[tower(12), STREET_PROPS()], sfx=[{"type": "riser", "at": 0, "lead": 1.84}])
S("39_street_froze", 193, "streetT",
  actors=[A("bram", -3, -6, yaw=42, face="blank", talk=True, look=UP),
          A("mother", 3.5, -9, yaw=-30, face="hollowShock", look=UP),
          A("kid", 6, -6.5, yaw=-40, face="blank", look=UP)],
  crowds=TOWN(59, "stunned", 0.05), camera=wide(0, -8, dist=25, h=8.5, ty=5.8),
  vfx=[tower(-10), STREET_PROPS()], sfx=[{"type": "camera_shutter", "word": 195}])
S("39b_froze", 195, "streetT",
  actors=[A("kid", 0, -6, yaw=20, face="hollowShock", look=UP),
          A("mother", -4, -8, yaw=42, face="blank", look=UP)],
  crowds=TOWN(60, "stunned", 0.05), camera=close(0, -6, side=2.4, dist=8.4),
  vfx=[tower(11), STREET_PROPS()], sfx=[{"type": "pop_soft", "word": 195}])
S("40_carts_stopped", 197, "streetT",
  actors=[A("baker", -4.5, -10, yaw=35, face="hollowShock", look=UP),
          A("bram", 1.5, -5.5, yaw=-18, face="neutralTalk", talk=True)],
  crowds=SIDES(61, "stunned", 0.08), camera=med(-1.5, -8, side=4.6, dist=12.5, ty=4.4),
  vfx=[tower(9), props(*(cart(-4.5, -13.5) + stall(8.2, -30, "#2f8f83")))],
  sfx=[{"type": "pop_soft", "word": 198}])
S("41_sister_sleeve", 201, "streetT",
  actors=[A("sister", -3.8, -5.8, yaw=48, face="worried", clips=[CW("reachForward", 203)], look=UP),
          A("bram", -1.2, -5.2, yaw=18, face="neutralTalk", talk=True)],
  camera=med(-2.5, -5.5, side=-4.2, dist=11.5, ty=4.3),
  vfx=[tower(-8), STREET_PROPS()], sfx=[{"type": "pop_b", "word": 204}])
S("42_bram_bells", 206, "streetT",
  actors=[A("sister", -2.5, -5.5, yaw=35, face="nervous", look=UP),
          A("bram", 0.8, -6.5, yaw=-30, face="blank")],
  camera=close(-1.2, -6, side=2.6, dist=8.6), vfx=[tower(10), STREET_PROPS()],
  sfx=[{"type": "bell_pop", "word": 207}])
S("43_checked_sky_river", 208, "waterT",
  actors=[A("bram", -2, -5.5, yaw=30, face="neutralTalk", faces=[(211, "smug")], talk=True, look=UP),
          A("sister", -5.5, -8, yaw=42, face="worried", look=UP)],
  crowds=SIDES(63, "stunned", 0.1), camera=med(-2.5, -6.5, side=4.6, dist=12.5, ty=4.4),
  vfx=[bridge(), RIVER(), props(*(boat(8.5, -20) + barrel(-7, -10)))],
  sfx=[{"type": "transition", "at": 0}])
S("44_nothing", 215, "waterT",
  actors=[A("bram", -1.5, -5.5, yaw=20, face="smug", talk=True, clips=[CW("shrugOut", 217)])],
  camera=close(-1.5, -5.5, side=-2.2, dist=8.2),
  vfx=[bridge(), RIVER(), props(*(boat(-8.5, -22) + crate(5.5, -9)))],
  sfx=[{"type": "pop_c", "word": 217}])
S("45_ten_plenty_watch", 219, "waterT",
  actors=[A("bram", -1, -5.5, yaw=15, face="smug", faces=[(222, "bigHappy")], talk=True,
           clips=[CW("pointUp", 223)]),
          A("sister", -4.5, -7.5, yaw=40, face="worried")],
  crowds=SIDES(65, "worried", 0.25), camera=med(-2, -6.5, side=4.4, dist=12, ty=4.3),
  vfx=[bridge(), RIVER()], sfx=[{"type": "clock_tick", "at": 0, "gain": -6},
                                {"type": "bell_pop", "word": 222}])
S("46_and_i_ran", 225, "waterT",
  actors=[A("bram", 1.2, -2.5, yaw=None, face="bigHappy", talk=True, clips=[CA("runLeaning", -10)], to=[1.2, -17]),
          A("sister", -2.4, -4, yaw=None, face="worried", clips=[CA("runLeaning", -10)], to=[-2.4, -16])],
  crowds=[crowd([-8, -46, -5, -12], 12, "water", 55, "worried", 0.4, 67),
          crowd([5.5, -46, 11, -12], 12, "fire", -55, "worried", 0.4, 69)],
  camera=track([0, 4.4, -4.5], [6.4, 5.1, 7], [0, 0, -12.5]),
  vfx=[bridge(), RIVER(), props(*(boat(8.5, -24) + barrel(-6.5, -8)))],
  sfx=[{"type": "whoosh_air", "at": 0}])
S("47_sisters_do_that", 232, "waterT",
  actors=[A("sister", -1.5, -7, yaw=None, face="worried", clips=[CA("runLeaning", -10)], to=[-1.5, -15]),
          A("bram", 2.5, -9, yaw=None, face="bigHappy", talk=True, clips=[CA("runLeaning", -10)], to=[2.5, -16])],
  camera=track([0.5, 4.4, -8], [-5.8, 5, 3.5], [0, 0, -7]),
  vfx=[bridge(), RIVER()], sfx=[{"type": "whoosh_quick", "at": 0}])

# ---------------------------------------------------------------- bridge climax (tense -> late)
S("48_halfway_bridge", 237, "waterT",
  actors=[A("bram", 1.2, -13, yaw=None, face="bigHappy", faces=[(242, "blank")], talk=True,
           clips=[CA("runLeaning", -10)], to=[1.2, -19]),
          A("sister", -1.8, -12, yaw=None, face="worried", clips=[CA("runLeaning", -10)], to=[-1.8, -17.5])],
  camera=track([0, 4.5, -14], [6.6, 5.4, -2], [0, 0, -5.5]),
  vfx=[bridge(), RIVER()],
  sfx=[{"type": "riser_fear", "at": 0, "lead": 7.15}])
S("48b_on_bridge", 240, "waterT",
  actors=[A("sister", -1.8, -16, yaw=None, face="worried", clips=[CA("runLeaning", -10)], to=[-1.8, -18.5]),
          A("bram", 1.4, -17.5, yaw=None, face="blank", talk=True, clips=[CA("runLeaning", -10)], to=[1.4, -20])],
  camera=track([0, 4.5, -17], [-6.6, 5.4, -6], [0, 0, -2.5]),
  vfx=[bridge(), RIVER()], sfx=[{"type": "whoosh_quick", "at": 0}])
S("49_bells_wild", 242, "streetT",
  actors=[A("bram", -3.5, -6, yaw=55, face="hollowShock", talk=True, look=UP),
          A("sister", -6.5, -8.5, yaw=48, face="hollowShock", look=UP)],
  crowds=TOWN(71, "panic", 0.5), camera=TOWER_LOW(0.08), vfx=[tower(14), STREET_PROPS()],
  sfx=[{"type": "transition", "at": 0}, {"type": "bell_pop", "word": 243},
       {"type": "crowd_panic", "dur": "shot", "gain": -16}])
S("50_ding_wild_a", 244, "streetT",
  actors=[A("bram", -2, -5.5, yaw=35, face="hollowShock", talk=True, look=UP)],
  camera=close(-2, -5.5, side=-2.4, dist=8.4, whip=6), vfx=[tower(-14), STREET_PROPS()],
  sfx=[{"type": "whoosh_quick", "at": 0}, {"type": "bell_pop", "word": 244}])
S("51_ding_wild_b", 246, "streetT",
  actors=[A("sister", -1.5, -5.5, yaw=28, face="scream", look=UP),
          A("mother", -5, -8, yaw=42, face="hollowShock", look=UP)],
  crowds=TOWN(73, "panic", 0.5), camera=med(-2, -6.5, side=4.4, dist=12, ty=4.5),
  vfx=[tower(14), STREET_PROPS()], sfx=[{"type": "bell_pop", "word": 246}])
S("52_tower_shouting", 248, "streetT",
  actors=[A("bram", -3.5, -6, yaw=55, face="blank", talk=True, look=UP)],
  crowds=TOWN(75, "panic", 0.45), camera=TOWER_WIDE(0.1), vfx=[tower(-13), STREET_PROPS()],
  sfx=[{"type": "bell_pop", "word": 247}, {"type": "crowd_panic", "dur": "shot", "gain": -17}])
S("53_bridge_hum", 252, "waterT",
  actors=[A("bram", 1.2, -16.5, yaw=180, face="worried", talk=True, look=[0, 0.05]),
          A("sister", -1.8, -15.5, yaw=180, face="nervous", look=[0, 0.05])],
  camera=cam([0, 3.2, -17], [6.8, 4.6, -5], push=0.14, shake=RUMBLE(4, 55)),
  vfx=[bridge(), RIVER()], sfx=[{"type": "transition", "at": 0}])
S("54_crack_ran", 260, "waterT",
  actors=[A("bram", 2.2, -14.5, yaw=165, face="hollowShock", talk=True, look=[-0.03, 0.05]),
          A("sister", -1.8, -16, yaw=180, face="nervous", look=[0, 0.05])],
  camera=cam([-0.5, 2.6, -18.5], [5.2, 3.4, -7.5], push=0.13, shake=RUMBLE(2, 60)),
  vfx=[bridge("crack"), RIVER(), STEAM([0, 1.2, -19], n=8, size=3.5, color="#c9b8a8", op=0.45, rise=4)],
  sfx=[{"type": "pop_b", "word": 261}, {"type": "crowd_panic", "dur": "shot", "gain": -18}])
S("54b_down_middle", 265, "waterT",
  actors=[A("bram", 2.2, -17, yaw=175, face="hollowShock", talk=True, look=[-0.04, 0.05])],
  camera=cam([0, 2.2, -19.5], [-5.4, 3.2, -9], push=0.12, shake=RUMBLE(0, 40)),
  vfx=[bridge("crack"), RIVER(), STEAM([-0.5, 1.2, -19], n=8, size=3.5, color="#c9b8a8", op=0.45, rise=4)],
  sfx=[{"type": "pop_soft", "word": 266}])
S("55_stones_popped", 269, "waterT",
  actors=[A("sister", -1.8, -17.5, yaw=175, face="scream", clips=[CW("castUpBoth", 271)]),
          A("bram", 2.2, -20.5, yaw=190, face="hollowShock", talk=True)],
  camera=med(0, -19, side=-5.2, dist=11.5, h=4.6, ty=3.8, shake=RUMBLE(0, 45)),
  vfx=[bridge("crack"), RIVER(), STEAM([0.5, 1.4, -19.5], n=10, size=4, color="#c9b8a8", op=0.5, rise=5)],
  sfx=[{"type": "pop_c", "word": 271}, {"type": "splash", "word": 276}])
S("56_sister_froze", 278, "waterT",
  actors=[A("sister", -2.4, -18.5, yaw=95, face="hollowShock", clips=[CA("reachForward", -5)], look=[0.04, 0.03]),
          A("bram", 2.4, -21, yaw=195, face="worried", talk=True)],
  camera=med(-0.5, -19.5, side=5.4, dist=11.5, h=4.6, ty=3.9, shake=RUMBLE(0, 40)),
  vfx=[bridge("crack"), RIVER()], sfx=[{"type": "pop_soft", "word": 281}])
S("57_far_side_close", 287, "waterT",
  actors=[A("bram", 1.8, -22.5, yaw=180, face="worried", faces=[(290, "blank")], talk=True, look=[0, -0.02])],
  camera=close(1.8, -22.5, side=2.6, dist=8.4, shake=RUMBLE(0, 35)),
  vfx=[bridge("crack"), RIVER(), props(*(boat(8.5, -28) + barrel(-6.5, -26)))],
  sfx=[{"type": "riser", "at": 0, "lead": 1.84}])
S("58_could_have_run", 292, "waterT",
  actors=[A("bram", 1.8, -23, yaw=168, face="blank", talk=True, look=[-0.05, 0.02])],
  camera=med(1.8, -23, side=-4.4, dist=11.5, h=4.6, ty=4.0),
  vfx=[bridge("crack"), RIVER()], sfx=[{"type": "pop_soft_in", "word": 295}])
S("59_turned_back", 296, "waterT",
  actors=[A("bram", 1.6, -22, yaw=None, face="worried", talk=True, clips=[CA("runLeaning", -10)], to=[-0.6, -19.2]),
          A("sister", -2.4, -18.5, yaw=95, face="hollowShock", clips=[CA("reachForward", -5)])],
  camera=track([0, 4.2, -20.5], [6.4, 5.2, -10], [-2, 0, 2.5], shake=RUMBLE(0, 45)),
  vfx=[bridge("crack"), RIVER()], sfx=[{"type": "whoosh_air", "at": 0}])
S("60_ten_minutes_hand", 303, "waterLate",
  actors=[A("bram", -0.8, -19.2, yaw=-95, face="dotSmile", talk=True, clips=[CW("reachForward", 308)]),
          A("sister", -2.4, -18.5, yaw=95, face="worried", faces=[(307, "blank")])],
  camera=med(-1.6, -18.8, side=4.8, dist=10.5, h=4.6, ty=3.9),
  vfx=[bridge("crack"), RIVER()],
  sfx=[{"type": "transition", "at": 0}, {"type": "clock_tick", "at": 0, "gain": -7},
       {"type": "bell_pop", "word": 307}])
S("61_we_jumped", 311, "waterLate",
  actors=[A("bram", -1.2, -19.5, yaw=None, face="bigHappy", talk=True, clips=[CA("runLeaning", -10)], to=[1.4, -25.5]),
          A("sister", -2.6, -19, yaw=None, face="blank", clips=[CA("runLeaning", -10)], to=[-0.6, -25.5])],
  camera=track([-1, 4.3, -20], [6.2, 5.4, -9.5], [2.2, 0, -5.5], shake=IMPACT(14)),
  vfx=[bridge("drop"), RIVER(), STEAM([0, 1.6, -20], n=10, size=3.2, color="#e8f2f8", op=0.34, rise=5)],
  sfx=[{"type": "whoosh_air", "at": 0}, {"type": "pop_soft_in", "word": 312}])
S("62_middle_folded", 315, "waterLate",
  actors=[A("bram", 1.4, -25.5, yaw=195, face="blank", talk=True, look=[-0.03, 0.02]),
          A("sister", -0.8, -25.5, yaw=175, face="blank", look=[0.02, 0.02])],
  # motionBlur off: shake pitch flip triggers 8 blur samples on this heavy
  # water/steam wide shot; one sample alone is ~20 s locally, so blurred
  # frames exceed Remotion's 120 s timeout (Actions chunk 15, frame 3060)
  motionBlur="off",
  camera=wide(0, -21, side=8, dist=24, h=9, ty=4.5, shake=RUMBLE(0, 40)),
  vfx=[bridge("drop"), RIVER(), STEAM([0, 2, -20], n=11, size=3.8, color="#e8f2f8", op=0.36, rise=6)],
  sfx=[{"type": "riser_burst", "at": 0, "lead": 2.31}])
S("63_bridge_splashed", 319, "waterLate",
  actors=[A("bram", 1.2, -25, yaw=190, face="hollowShock", talk=True),
          A("sister", -1, -25, yaw=180, face="hollowShock", clips=[CW("castUpBoth", 322)])],
  crowds=[crowd([-8, -44, -5, -30], 12, "water", 55, "panic", 0.3, 77),
          crowd([5.5, -44, 11, -30], 12, "fire", -55, "panic", 0.3, 79)],
  motionBlur="off",  # same timeout risk as 62: IMPACT shake + water/steam/crowds
  camera=med(0, -24, side=-5.4, dist=12.5, h=5.2, ty=4.2, shake=IMPACT(6)),
  vfx=[bridge("drop"), RIVER(), STEAM([0, 2.4, -20], n=12, size=4.2, color="#eef6fa", op=0.38, rise=6)],
  sfx=[{"type": "splash", "word": 322}, {"type": "crowd_panic", "dur": "shot", "gain": -15}])
S("64_spray_quiet", 325, "waterLate",
  actors=[A("bram", 0.8, -25, yaw=185, face="blank", faces=[(332, "dotSmile")], talk=True),
          A("sister", -1.6, -25, yaw=178, face="blank", faces=[(330, "dotSmile")])],
  camera=med(-0.4, -25, side=4.8, dist=11.5, h=4.8, ty=4.1),
  vfx=[bridge("drop"), RIVER(), STEAM([0, 3, -20.5], n=9, size=4, color="#eef6fa", op=0.32, rise=5)],
  sfx=[{"type": "hiss", "word": 326}, {"type": "pop_soft", "word": 332}])
S("64b_everything_quiet", 329, "waterLate",
  actors=[A("sister", -1.2, -25, yaw=182, face="blank", faces=[(332, "dotSmile")], look=[0.02, 0.02])],
  camera=close(-1.2, -25, side=-2.6, dist=8.6),
  vfx=[bridge("drop"), RIVER(), STEAM([0, 3, -20.5], n=8, size=3.6, color="#eef6fa", op=0.3, rise=5)],
  sfx=[{"type": "pop_soft_in", "word": 332}])
S("65_bells_stopped", 333, "streetLate",
  actors=[A("bram", -3.5, -6, yaw=55, face="blank", talk=True, look=UP),
          A("sister", -6.5, -8.5, yaw=48, face="dotSmile", look=UP)],
  crowds=TOWN(81, "stunned", 0.12), camera=TOWER_CAM(0.1), vfx=[tower(0), STREET_PROPS()],
  sfx=[{"type": "transition", "at": 0}, {"type": "click", "word": 335}])
S("66_mid_ring", 336, "streetLate",
  actors=[A("bram", -1.5, -5.5, yaw=25, face="dotSmile", talk=True, look=UP)],
  camera=close(-1.5, -5.5, side=-2.4, dist=8.2), vfx=[tower(3), STREET_PROPS()],
  sfx=[{"type": "bell_pop", "word": 336}])
S("67_town_both_banks", 340, "waterLate",
  actors=[A("bram", 1.2, -25, yaw=190, face="dotSmile", talk=True),
          A("sister", -1.2, -25, yaw=180, face="dotSmile"),
          A("mother", -4.5, -27, yaw=165, face="bigHappy", clips=[CW("castUpBoth", 344)]),
          A("guard", 4.5, -27, yaw=200, face="blank", prop="spear")],
  crowds=[crowd([-8, -46, -5, -29], 14, "water", 55, "cheer", 0.3, 83, 0.25),
          crowd([5.5, -46, 11, -29], 14, "fire", -55, "cheer", 0.3, 85, 0.25),
          crowd([-8, -14, -5, -8], 10, "fire", 55, "cheer", 0.25, 87, 0.2)],
  camera=wide(0, -24, side=8, dist=25, h=9.5, ty=5),
  vfx=[bridge("drop"), RIVER()],
  sfx=[{"type": "transition", "at": 0}, {"type": "crowd_cheer", "dur": "shot", "gain": -13}])
S("67b_both_banks", 344, "waterLate",
  actors=[A("mother", -3.5, -26.5, yaw=170, face="bigHappy", clips=[CW("castUpBoth", 345)]),
          A("bram", 1.5, -25, yaw=195, face="bigHappy", talk=True)],
  crowds=[crowd([5.5, -44, 11, -29], 12, "fire", -55, "cheer", 0.3, 86, 0.3)],
  camera=med(-1, -26, side=5, dist=12, h=5, ty=4.3),
  vfx=[bridge("drop"), RIVER()], sfx=[{"type": "pop_b", "word": 345}])
S("68_guard_saluted", 347, "streetLate",
  actors=[A("guard", -2.5, -7, yaw=42, face="blank", faces=[(349, "dotSmile")],
           clips=[CW("handUpQuick", 349)], prop="spear", look=UP),
          A("bram", -6, -4.5, yaw=30, face="neutralTalk", talk=True)],
  crowds=TOWN(89, "calm", 0.35), camera=med(-3.5, -6.5, side=4.6, dist=12.5, ty=4.4),
  vfx=[tower(0), STREET_PROPS()], sfx=[{"type": "transition", "at": 0},
                                       {"type": "pop_soft_in", "word": 349}])
S("69_baker_loaf_cross", 352, "streetLate",
  actors=[A("baker", -3, -8, yaw=32, face="dotSmile", clips=[CW("castUpBoth", 354)]),
          A("bram", 2, -5.5, yaw=-22, face="neutralTalk", talk=True)],
  crowds=SIDES(91, "calm", 0.4), camera=med(-1.5, -7, side=-4.4, dist=12.5, ty=4.3),
  vfx=[tower(2), props(dict(shape="box", pos=[-1.4, 5.7, -7.2], size=[1.7, 0.9, 1.0], color="#d8a860")) ,
       STREET_PROPS()],
  sfx=[{"type": "pop_b", "word": 354}])
S("70_grandma_held_face", 359, "streetLate",
  actors=[A("grandma", -3.6, -5.8, yaw=45, face="laugh", clips=[CW("reachForward", 361)]),
          A("bram", -0.8, -5.2, yaw=-28, face="bigHappy", talk=True),
          A("sister", 2.2, -7, yaw=-35, face="bigHappy")],
  crowds=TOWN(93, "cheer", 0.35, 0.15), camera=med(-1.8, -5.8, side=4.4, dist=11.5, ty=4.2),
  vfx=[tower(-2), STREET_PROPS()], sfx=[{"type": "pop_soft_in", "word": 363}])
S("71_opened_early", 365, "streetLate",
  actors=[A("grandma", -3, -5.5, yaw=38, face="dotSmile", talk=True),
          A("bram", -0.2, -6.2, yaw=-35, face="blank", faces=[(368, "dotSmile")])],
  camera=close(-2, -5.8, side=-2.6, dist=8.6), vfx=[tower(0), STREET_PROPS()],
  sfx=[{"type": "bell_pop", "word": 366}])
S("72_almost_too_late", 369, "streetLate",
  actors=[A("bram", -1, -5.5, yaw=12, face="worried", faces=[(371, "dotSmile")], talk=True)],
  camera=close(-1, -5.5, side=2.2, dist=8.2), vfx=[tower(1), STREET_PROPS()],
  sfx=[{"type": "pop_soft", "word": 371}])

# ---------------------------------------------------------------- understanding + dusk coda
S("73_understood_bells", 372, "streetDusk",
  actors=[A("bram", -3.5, -6, yaw=55, face="dotSmile", talk=True, look=UP),
          A("sister", -6.5, -8.5, yaw=48, face="dotSmile", look=UP)],
  crowds=TOWN(95, "calm", 0.35), camera=TOWER_CAM(), vfx=[tower(4), STREET_PROPS(), EMBERS((0, 9, -18), 160)],
  sfx=[{"type": "transition", "at": 0}, {"type": "bell_pop", "word": 378}])
S("74_not_scare_us", 379, "streetDusk",
  actors=[A("bram", -1.5, -5.5, yaw=22, face="neutralTalk", talk=True, look=UP)],
  camera=med(-1.5, -5.5, side=-4.2, dist=12, ty=4.4), vfx=[tower(-3), STREET_PROPS()],
  sfx=[{"type": "pop_soft_in", "word": 382}])
S("75_give_us_time", 384, "streetDusk",
  actors=[A("bram", -2.5, -6, yaw=40, face="dotSmile", talk=True, clips=[CW("shrugOut", 386)]),
          A("mother", 3, -8, yaw=-32, face="dotSmile"), A("kid", 5.5, -6, yaw=-42, face="bigHappy")],
  crowds=TOWN(97, "calm", 0.4), camera=wide(-1, -7, dist=23, h=8, ty=5.5),
  vfx=[tower(3), STREET_PROPS()], sfx=[{"type": "clock_tick", "at": 0, "gain": -6}])
S("76_ten_save_each_other", 388, "courtLate",
  actors=[A("bram", -2, -6, yaw=25, face="bigHappy", talk=True),
          A("sister", 1.5, -7, yaw=-25, face="bigHappy"), A("grandma", 4.5, -8.5, yaw=-38, face="dotSmile")],
  crowds=[crowd([-20, -18, -9, -6], 14, "water", 40, "cheer", 0.3, 99, 0.25),
          crowd([9, -18, 20, -6], 14, "fire", -40, "cheer", 0.3, 101, 0.25)],
  camera=wide(0, -7, dist=24, h=8, ty=5),
  vfx=[props(*fountain(6.5, -15)), FOUNTAIN_WATER(6.5, -15)],
  sfx=[{"type": "transition", "at": 0}, {"type": "crowd_cheer", "dur": "shot", "gain": -14}])
S("76b_each_other", 392, "courtLate",
  actors=[A("sister", -1, -6, yaw=18, face="bigHappy", clips=[CW("castUpBoth", 392)]),
          A("bram", 2.5, -7.5, yaw=-28, face="bigHappy", talk=True)],
  camera=med(0.5, -6.5, side=-4.4, dist=11.5, ty=4.3),
  vfx=[props(*fountain(6.5, -15)), FOUNTAIN_WATER(6.5, -15), props(*(stall(-8.5, -19, "#c8382c") + barrel(6, -7)))],
  sfx=[{"type": "pop_soft_in", "word": 392}])
S("77_now_bells_ring", 394, "streetDusk",
  actors=[A("bram", -3.5, -6, yaw=55, face="blank", faces=[(396, "dotSmile")], talk=True, look=UP)],
  crowds=TOWN(103, "stunned", 0.15), camera=TOWER_CAM(0.12), vfx=[tower(9), STREET_PROPS(), EMBERS((0, 9, -18), 150)],
  sfx=[{"type": "transition", "at": 0}, {"type": "bell_pop", "word": 396}])
S("78_move_first", 398, "streetDusk",
  actors=[A("bram", 1.2, -3, yaw=None, face="bigHappy", talk=True, clips=[CA("runLeaning", -10)], to=[1.2, -15]),
          A("sister", -2.5, -4.5, yaw=None, face="bigHappy", clips=[CA("runLeaning", -10)], to=[-2.5, -14])],
  crowds=SIDES(105, "worried", 0.5), camera=track([0, 4.4, -4.5], [6.2, 5, 7], [0, 0, -11]),
  vfx=[tower(-8), STREET_PROPS()], sfx=[{"type": "whoosh_air", "at": 0}])
S("79_pull_carts", 401, "streetDusk",
  actors=[A("bram", -4.5, -8, yaw=None, face="dotSmile", talk=True, clips=[CA("walk", -10)], to=[-4.5, -17]),
          A("baker", -1, -10, yaw=30, face="dotSmile")],
  crowds=SIDES(107, "calm", 0.45), camera=track([-2.5, 4.4, -9], [3.5, 5, 3], [0, 0, -8]),
  vfx=[tower(6), props(*(cart(-4.5, -12) + stall(8.2, -30, "#2f8f83")))],
  sfx=[{"type": "pop_soft", "word": 402}])
S("80_call_kids", 404, "streetDusk",
  actors=[A("bram", -2, -6, yaw=35, face="bigHappy", talk=True, clips=[CW("castUpBoth", 405)]),
          A("kid", 3.5, -4.5, yaw=None, face="bigHappy", clips=[CA("runLeaning", -10)], to=[0.5, -9]),
          A("mother", -6, -9, yaw=45, face="dotSmile")],
  crowds=TOWN(109, "calm", 0.45), camera=med(-1, -6.5, side=-4.4, dist=12.5, ty=4.3),
  vfx=[tower(-5), STREET_PROPS()], sfx=[{"type": "pop_b", "word": 405}])
S("81_check_bridge", 407, "waterDusk",
  actors=[A("bram", -2.5, -8, yaw=35, face="neutralTalk", talk=True, look=[0.03, 0.02]),
          A("guard", 3.5, -10, yaw=-32, face="blank", prop="spear")],
  crowds=SIDES(111, "calm", 0.4), camera=wide(0, -12, dist=25, h=8.5, ty=5),
  vfx=[bridge("drop"), RIVER("#1f5a7e"), props(*(boat(8.5, -24) + barrel(-6.5, -10)))],
  sfx=[{"type": "transition", "at": 0}, {"type": "splash", "word": 409}])
S("82_still_call_me", 410, "plazaLate",
  actors=[A("bram", 0, -5, yaw=0, face="smug", talk=True, clips=[CW("shrugOut", 413)]),
          A("sister", -4.5, -7, yaw=35, face="bigHappy"), A("kid", 4.5, -7, yaw=-35, face="bigHappy")],
  crowds=[crowd([-18, -18, -8, -5], 16, "fire", 40, "cheer", 0.25, 113, 0.3),
          crowd([8, -18, 18, -5], 16, "water", -40, "cheer", 0.25, 115, 0.3)],
  camera=wide(0, -5, dist=22, h=7.5, ty=4.8), vfx=[MARKET_PROPS()],
  sfx=[{"type": "transition", "at": 0}, {"type": "crowd_cheer", "dur": "shot", "gain": -13}])
S("83_spend_every_one", 417, "streetDusk",
  actors=[A("bram", -2.5, -6, yaw=42, face="bigHappy", talk=True, look=UP, clips=[CW("wave", 420)]),
          A("sister", -6, -8.5, yaw=48, face="bigHappy", look=UP, clips=[CW("wave", 421)])],
  crowds=TOWN(117, "cheer", 0.4, 0.2), camera=TOWER_CAM(0.14),
  vfx=[tower(7), STREET_PROPS(), EMBERS((0, 9, -18), 180)],
  sfx=[{"type": "transition", "at": 0}, {"type": "bell_pop", "word": 420},
       {"type": "crowd_cheer", "dur": "shot", "gain": -14}])

# second-face pass: nobody holds one expression >~1s in a longer shot
for s in shots:
    cue = s["cue"]; nxt = None
    idx = shots.index(s)
    end_word = shots[idx + 1]["cue"] - 1 if idx + 1 < len(shots) else len(W) - 1
    if end_word - cue < 7: continue
    for a in s["actors"]:
        if len(a["faces"]) < 2:
            mid = cue + max(3, (end_word - cue) // 2)
            cur = a["faces"][0]["v"]
            alt = {"neutralTalk": "eyesClosedTalk", "blank": "worried", "dotSmile": "happyArcs",
                   "bigHappy": "laugh", "smug": "neutralTalk", "worried": "blank",
                   "hollowShock": "blank", "happyArcs": "dotSmile", "deadpan": "blank",
                   "nervous": "worried", "scream": "hollowShock", "laugh": "bigHappy"}.get(cur, "neutralTalk")
            a["faces"].append({"word": mid, "v": alt})

story = {"audio": "audio/bells-trouble.wav", "names": ["Bram"], "sfx": ["DING"],
         "endHoldFrames": 32, "shots": shots}
with open(os.path.join(HERE, "story.json"), "w", encoding="utf-8") as f:
    json.dump(story, f, indent=1)
print(f"story.json: {len(shots)} shots, cues {shots[0]['cue']}..{shots[-1]['cue']}")
