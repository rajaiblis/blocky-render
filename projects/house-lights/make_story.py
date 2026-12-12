"""Writes story.json for 'The House That Turns Its Lights On by Itself' (house-lights).
usage: .venv/bin/python projects/house-lights/make_story.py   (run from the studio folder)
Shots are listed in order with the word index they start on (cue). One shot per sentence minimum,
plus extra cuts on clause starts. Camera/look helpers follow references/long-story-example.py patterns."""
import json, os, math

HERE = os.path.dirname(os.path.abspath(__file__))
W = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))["words"]
shots = []

# ---------------------------------------------------------------- looks / scenes
BLUE_SKY = {"top": "#4f86d8", "horizon": "#b4d2f4", "gradientHeight": 0.5, "haze": "#e2edf9", "hazeHeight": 0.06,
            "cloudLight": "#ffffff", "cloudDark": "#aebcd8", "cloudCover": 0.36, "cloudScale": 1.3, "cloudSeed": 5}
DAY_OV = {"sky": BLUE_SKY, "fog": {"color": "#cfdcf2", "density": 0.0028},
          "lights": {"hemi": {"sky": "#dfe6ff", "ground": "#9a948c", "intensity": 0.95},
                     "key": {"color": "#fff0d8", "intensity": 3.2, "from": [0.55, 0.62, 0.6], "shadow": True}},
          "post": {"toneMapping": "none", "exposure": 0.92, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.95},
                   "grade": {"saturation": 1.03, "contrast": 1, "lift": [0, 0, 0], "gain": [1.04, 1, 0.94], "gamma": 1, "vignette": 0}}}
AERIAL_OV = {**DAY_OV, "fog": {"color": "#cfdcf2", "density": 0.0007}}
DUSK_OV = {"sky": {"top": "#7f5f96", "horizon": "#e8a0a0", "gradientHeight": 0.55, "haze": "#eab0a8", "hazeHeight": 0.06,
                   "cloudLight": "#f6c8c0", "cloudDark": "#8f6488", "cloudCover": 0.5, "cloudScale": 1.2, "cloudSeed": 4},
           "fog": {"color": "#c9a0b4", "density": 0.003},
           "lights": {"hemi": {"sky": "#c79ab4", "ground": "#4a2a30", "intensity": 1.0},
                      "key": {"color": "#ffc4a4", "intensity": 2.2, "from": [0.4, 0.5, 0.8], "shadow": True}}}
NIGHT_POST = {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.35, "radius": 0.8, "threshold": 0.92},
              "ao": {"radius": 1.5, "intensity": 1},
              "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.05, 0.97, 0.9], "gamma": 1, "vignette": 0}}
NIGHT_OV = {"post": NIGHT_POST,
            "lights": {"hemi": {"sky": "#9a6a60", "ground": "#3a2018", "intensity": 1.5},
                       "key": {"color": "#ffd8c0", "intensity": 2.8, "from": [0.35, 0.6, 0.8], "shadow": True}}}
LATE_SKY = {"top": "#6f97c4", "horizon": "#f2c49a", "gradientHeight": 0.5, "haze": "#f6ddba", "hazeHeight": 0.06,
            "cloudLight": "#fff2dc", "cloudDark": "#c8a68a", "cloudCover": 0.3, "cloudScale": 1.2, "cloudSeed": 7}
LATE_POST = {"toneMapping": "none", "exposure": 0.85, "bloom": {"strength": 0.25, "radius": 0.6, "threshold": 0.95},
             "ao": {"radius": 1.2, "intensity": 1.0},
             "grade": {"saturation": 1.05, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.03, 0.99, 0.94], "gamma": 1, "vignette": 0}}
LATE_OV = {"sky": LATE_SKY, "fog": {"color": "#ecd8bc", "density": 0.0026},
           "lights": {"hemi": {"sky": "#e8cdb8", "ground": "#8a6a58", "intensity": 0.8},
                      "key": {"color": "#ffe2c0", "intensity": 2.3, "from": [0.5, 0.42, 0.7], "shadow": True}},
           "post": LATE_POST}
KITCH_OV = {"lights": {"hemi": {"sky": "#e6ddd2", "ground": "#8a7a6a", "intensity": 1.55},
                       "key": {"color": "#ffe6c0", "intensity": 2.5, "from": [-0.55, 0.6, 0.6], "shadow": True}}}
KITCH_NIGHT_OV = {"lights": {"hemi": {"sky": "#e6cfb8", "ground": "#8a6a54", "intensity": 1.45},
                             "key": {"color": "#ffe2c4", "intensity": 1.7, "from": [0.5, 0.6, 0.7], "shadow": True}},
                  "post": LATE_POST}

SCENES = {
    "aerial":    dict(set="aerialKingdoms", look="DAY_SUN", lookOverrides=AERIAL_OV, shadow={"focus": [0, 0, -600], "extent": 700}),
    "volcDay":   dict(set="volcano", look="DAY_SUN", lookOverrides=DAY_OV, shadow={"focus": [0, 0, -200], "extent": 260}),
    "volcDusk":  dict(set="volcano", look="DUSK_MAGENTA", lookOverrides=DUSK_OV, setParams={"houses": {"lit": 0.5}},
                      shadow={"focus": [0, 0, -200], "extent": 260}),
    "volcNight": dict(set="volcano", look="NIGHT_EMBER", lookOverrides=NIGHT_OV, setParams={"lavaGlow": 3, "houses": {"lit": 0.8}},
                      shadow={"focus": [0, 0, -200], "extent": 260}),
    "volcLate":  dict(set="volcano", look="DAY_SUN", lookOverrides=LATE_OV, shadow={"focus": [0, 0, -200], "extent": 260}),
    "street":    dict(set="fireStreet", look="DAY_SUN", lookOverrides=DAY_OV, shadow={"focus": [0, 0, -8], "extent": 44}),
    "streetDusk": dict(set="fireStreet", look="DUSK_MAGENTA", lookOverrides=DUSK_OV, setParams={"houses": {"lit": 0.5}},
                      shadow={"focus": [0, 0, -8], "extent": 44}),
    "streetNight": dict(set="fireStreet", look="NIGHT_EMBER", lookOverrides=NIGHT_OV, setParams={"houses": {"lit": 0.75}},
                      shadow={"focus": [0, 0, -8], "extent": 44}),
    "streetLate": dict(set="fireStreet", look="DAY_SUN", lookOverrides=LATE_OV, setParams={"houses": {"lit": 0.2}},
                      shadow={"focus": [0, 0, -8], "extent": 44}),
    "waterSt":   dict(set="waterStreet", look="DAY_SUN", lookOverrides=DAY_OV, shadow={"focus": [0, 0, -8], "extent": 44}),
    "plaza":     dict(set="tabletPlaza", look="DAY_COOL", lookOverrides=DAY_OV, shadow={"focus": [0, 0, -4], "extent": 34}),
    "kitchen":   dict(set="kitchen", setParams={"chairs": []}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_OV,
                      shadow={"focus": [-4, 3, -3], "extent": 26}),
    "kitchenN":  dict(set="kitchen", setParams={"chairs": []}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_NIGHT_OV,
                      shadow={"focus": [-4, 3, -3], "extent": 26}),
    "court":     dict(set="fireCourtyard", look="DAY_SUN", lookOverrides=DAY_OV, shadow={"focus": [0, 0, -8], "extent": 50}),
    "courtDusk": dict(set="fireCourtyard", look="DUSK_MAGENTA", lookOverrides=DUSK_OV, shadow={"focus": [0, 0, -8], "extent": 50}),
    "courtNight": dict(set="fireCourtyard", look="NIGHT_EMBER", lookOverrides=NIGHT_OV, shadow={"focus": [0, 0, -8], "extent": 50}),
    "courtNightF": dict(set="fireCourtyard", look="NIGHT_EMBER", lookOverrides=NIGHT_OV, shadow={"focus": [0, 0, -8], "extent": 50}),
    "waterCourt": dict(set="waterCourtyard", look="PEACH_HIGHKEY", lookOverrides=LATE_OV, shadow={"focus": [0, 0, -8], "extent": 50}),
    "field":     dict(set="nightField", look="NIGHT_EMBER", lookOverrides=NIGHT_OV, setParams={"houses": {"lit": 0.7}},
                      shadow={"focus": [0, 0, -10], "extent": 55}),
}

# ---------------------------------------------------------------- helpers
def A(ch, x, z, yaw=0, face="neutralTalk", faces=(), clips=(), talk=False, look=None, **kw):
    a = {"character": ch, "pos": [x, z], "faces": [{"f": 0, "v": face}] + [{"word": w, "v": v} for w, v in faces]}
    if yaw is not None: a["yaw"] = yaw
    if clips: a["clips"] = list(clips)
    if talk: a["talk"] = True
    if look: a["look"] = look
    a.update(kw)
    return a

def CW(clip, word): return {"clip": clip, "word": word}
def CA(clip, at): return {"clip": clip, "at": at}

def cam(target, frm, push=0.2, whip=None, shake=None, fov=47, to=None):
    t = list(target); p0 = list(frm)
    near = math.dist(p0, t) < 9.5
    if to: p1 = list(to)
    else:
        f = min(push, 0.05) if near else push
        p1 = [p0[i] + (t[i] - p0[i]) * f for i in range(3)]
        p1[0] += 0.8 * (1 if len(shots) % 2 == 0 else -1)
    keys = []
    if whip: keys += [{"f": -1, "pos": p0, "target": [t[0] + whip, t[1], t[2]]}, {"f": 4, "pos": p0, "target": t, "ease": "easeOutCubic"}]
    else: keys += [{"u": 0, "pos": p0, "target": t}]
    keys += [{"u": 1, "pos": p1, "target": t, "ease": "linear"}]
    c = {"fov": fov, "keys": keys}
    if shake: c["shake"] = shake
    return c

def med(x, z, side=3.0, dist=12.0, h=4.4, ty=4.0, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def close(x, z, side=1.6, dist=8.0, h=4.8, ty=4.7, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def wide(x, z, side=7, dist=30, h=8.5, ty=5, **kw): return cam([x, ty, z], [x + side, h, z + dist], **kw)
def track(target, frm, delta, shake=None):
    t1 = [target[i] + delta[i] for i in range(3)]; p1 = [frm[i] + delta[i] for i in range(3)]
    c = {"fov": 47, "keys": [{"u": 0, "pos": list(frm), "target": list(target)}, {"u": 1, "pos": p1, "target": t1, "ease": "linear"}]}
    if shake: c["shake"] = shake
    return c

IMPACT = lambda f=0: [{"f0": f, "f1": f + 10, "ampDeg": [0.5, 0.5], "mode": "alt", "decay": 0.75}]
RUMBLE = lambda f=0, n=50: [{"f0": f, "f1": f + n, "ampDeg": [0.04, 0.5], "mode": "alt", "bursts": 2}]
DREAD = lambda f=0, n=25: [{"f0": f, "f1": f + n, "ampDeg": [0.25, 0.35], "mode": "random"}]

def crowd(area, n, pal="water", facing=0, mood="calm", walk=0.0, seed=1, cheer=0.0, **kw):
    c = {"palette": pal, "count": n, "area": list(area), "facing": facing, "mood": mood, "seed": seed, "cheer": cheer, **kw}
    if walk: c.update({"walk": walk, "walkDir": 0, "bothWays": True})
    return c

def TOWN(seed=1, mood="calm", walk=0.4, cheer=0.0):
    return [crowd([-8, -70, 12, -16], 30, "water", 0, mood, walk, seed, cheer),
            crowd([-8, -70, 12, -16], 22, "fire", 0, mood, walk, seed + 7, cheer),
            crowd([-8, -130, 14, -76], 22, "water", 0, mood, walk, seed + 3, cheer)]

def SIDES(seed=1, mood="calm", walk=0.5):
    return [crowd([-8, -70, -3, -4], 20, "water", 60, mood, walk, seed),
            crowd([7, -70, 13, -4], 20, "fire", -60, mood, walk, seed + 4)]

EMBERS = lambda c=(0, 12, -16), n=300, size=0.16, gain=1.6: {"type": "embers", "count": n, "box": [60, 30, 60], "centre": list(c), "size": size, "gain": gain}
STEAM = lambda pos, n=14, size=7, color="#e6e2de", op=0.35, rise=9: {"type": "steam", "pos": list(pos), "count": n, "spread": 8, "rise": rise, "size": size, "color": color, "opacity": op}
SMOKE = lambda pos, n=18, size=10: STEAM(pos, n=n, size=size, color="#3a3230", op=0.5, rise=12)
def props(*items): return {"type": "props", "items": [dict(i) for i in items]}
def stall(x, z, col):
    return [dict(shape="box", pos=[x, 1.3, z], size=[4.2, 2.6, 2.2], color="#7a5a3c"),
            dict(shape="box", pos=[x, 2.75, z], size=[4.4, 0.3, 2.4], color="#c9a878"),
            dict(shape="box", pos=[x, 7.3, z - 0.2], size=[5.2, 0.35, 3.4], color=col, rotX=14),
            dict(shape="box", pos=[x - 1, 3.2, z], size=[0.9, 0.7, 0.9], color="#d8a03a"),
            dict(shape="box", pos=[x + 0.6, 3.2, z], size=[1.1, 0.6, 0.9], color="#e8e0cc")]
def barrel(x, z): return [dict(shape="cyl", pos=[x, 0.9, z], size=[0.75, 1.8], color="#6a4a30")]
def drum(x, z, col="#a03a30"):
    return [dict(shape="cyl", pos=[x, 1.1, z], size=[1.5, 2.2], color=col),
            dict(shape="cyl", pos=[x, 2.25, z], size=[1.55, 0.12], color="#e8dcc2")]
STREET_PROPS = lambda: props(*(stall(-6.6, -24, "#c8382c") + stall(7.5, -34, "#2f8f83") + barrel(-8.2, -4) + barrel(9, -16)))
FIELD_CROWD = lambda mood, seed=31, walk=0.0, cheer=0.0: [
    crowd([-26, -46, -6, -18], 26, "water", 30, mood, walk, seed, cheer),
    crowd([8, -46, 28, -18], 26, "fire", -30, mood, walk, seed + 5, cheer),
    crowd([-24, -80, 24, -52], 30, "water", 0, mood, walk, seed + 9, cheer)]

def S(id_, cue, scene, actors=(), camera=None, crowds=(), vfx=(), **kw):
    s = {"id": id_, "cue": cue, **SCENES[scene], "actors": list(actors), "camera": camera}
    if crowds: s["crowds"] = list(crowds)
    if vfx: s["vfx"] = list(vfx)
    s.update(kw)
    shots.append(s)
    return s


RAIN_OV = {"fog": {"color": "#8a93a4", "density": 0.012},
           "lights": {"hemi": {"sky": "#aab4c6", "ground": "#70757f", "intensity": 1.75},
                      "key": {"color": "#dfe6f2", "intensity": 0.9, "from": [0.2, 1, 0.5], "shadow": False}}}
HOT_OV = {"sky": {"top": "#3f7fd0", "horizon": "#cfe4f6", "gradientHeight": 0.5, "haze": "#f2e8d2", "hazeHeight": 0.08,
                  "cloudLight": "#ffffff", "cloudDark": "#b8c8dc", "cloudCover": 0.12, "cloudScale": 1.3, "cloudSeed": 9},
          "fog": {"color": "#e8dcbc", "density": 0.0022},
          "lights": {"hemi": {"sky": "#e8ecff", "ground": "#b0a088", "intensity": 1.05},
                     "key": {"color": "#fff2da", "intensity": 3.6, "from": [0.55, 0.75, 0.6], "shadow": True}},
          "post": {"toneMapping": "none", "exposure": 0.99, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.95},
                   "grade": {"saturation": 1.02, "contrast": 1, "lift": [0, 0, 0], "gain": [1.02, 1, 0.96], "gamma": 1, "vignette": 0}}}
SCENES.update({
    "streetRain": dict(set="fireStreet", look="RAIN_OVERCAST", lookOverrides=RAIN_OV, setParams={"flames": False, "houses": {"lit": 0.35}}, shadow={"focus": [0, 0, -8], "extent": 44}),
    "plazaRain":  dict(set="tabletPlaza", look="RAIN_OVERCAST", lookOverrides=RAIN_OV, shadow={"focus": [0, 0, -4], "extent": 34}),
    "streetHot":  dict(set="fireStreet", look="DAY_SUN", lookOverrides=HOT_OV, setParams={"flames": False}, shadow={"focus": [0, 0, -8], "extent": 44}),
    "waterHot":   dict(set="waterStreet", look="DAY_SUN", lookOverrides=HOT_OV, shadow={"focus": [0, 0, -8], "extent": 44}),
    "courtHot":   dict(set="waterCourtyard", look="DAY_SUN", lookOverrides=HOT_OV, shadow={"focus": [0, 0, -8], "extent": 50}),
    "courtF":     dict(set="waterCourtyard", look="DAY_SUN", lookOverrides=DAY_OV, shadow={"focus": [0, 0, -8], "extent": 50}),
    "courtLate":  dict(set="waterCourtyard", look="DAY_SUN", lookOverrides=LATE_OV, shadow={"focus": [0, 0, -8], "extent": 50}),
    "fireCourt":  dict(set="fireCourtyard", look="DAY_SUN", lookOverrides=DAY_OV, shadow={"focus": [0, 0, -8], "extent": 50}),
})
def CLOUD(x, z, follow=0, lag=7, rain=1.2, dark=0.55, size=3.4, y=7.6, **kw):
    c = {"type": "cloud", "pos": [x, y, z], "size": size, "dark": dark, "rain": rain}
    if follow is not None: c.update({"follow": follow, "lag": lag})
    c.update(kw); return c
RAIN = lambda n=2600, c=(0, 14, -16), op=0.5: {"type": "rain", "count": n, "box": [56, 30, 44], "centre": list(c), "length": 1.6, "opacity": op}
def umbrella(x, z, col="#31556e"):
    return [dict(shape="cyl", pos=[x + 0.9, 6.4, z], size=[2.6, 0.28], color=col, rotZ=8),
            dict(shape="cyl", pos=[x + 1.05, 4.6, z], size=[0.09, 3.6], color="#3a3230", rotZ=8)]
def fountain(x, z, water=True):
    items = [dict(shape="cyl", pos=[x, 0.7, z], size=[4.6, 1.4], color="#b8b0a0"),
             dict(shape="cyl", pos=[x, 2.2, z], size=[0.7, 3.2], color="#a89f8e"),
             dict(shape="cyl", pos=[x, 3.9, z], size=[1.7, 0.5], color="#b8b0a0")]
    return items
def garden(x, z, col, rows=3):
    items = []
    for r in range(rows):
        items.append(dict(shape="box", pos=[x, 0.35, z - r * 2.2], size=[7, 0.7, 1.4], color="#6a4a30"))
        for i in range(5):
            items.append(dict(shape="box", pos=[x - 2.8 + i * 1.4, 1.0, z - r * 2.2], size=[0.8, 0.7, 0.8], color=col))
    return items
def pots(x, z, col):
    items = []
    for i in range(4):
        items.append(dict(shape="cyl", pos=[x + i * 1.7, 0.55, z], size=[0.65, 1.1], color="#a85a38"))
        items.append(dict(shape="box", pos=[x + i * 1.7, 1.45, z], size=[0.95, 0.8, 0.95], color=col))
    return items
def bread(x, y, z): return [dict(shape="box", pos=[x, y, z], size=[1.5, 0.8, 0.9], color="#d8a860")]
def bucket(x, z): return [dict(shape="cyl", pos=[x, 0.6, z], size=[0.62, 1.2], color="#7a8894")]
FOUNTAIN_WATER = lambda x, z: {"type": "water", "pos": [x, 1.45, z], "size": [7.4, 7.4], "deep": "#2a7a9e", "light": "#7ac4de", "line": "#dff4fc", "lineAmount": 0.4, "glint": 0.6}


# ---------------------------------------------------------------- house-lights scenes
DARK_OV = {"post": {"toneMapping": "none", "exposure": 0.82, "bloom": {"strength": 0.3, "radius": 0.7, "threshold": 0.9},
                    "ao": {"radius": 1.5, "intensity": 1},
                    "grade": {"saturation": 0.92, "contrast": 1.02, "lift": [0, 0, 0], "gain": [0.95, 0.97, 1.08], "gamma": 1, "vignette": 0}},
           "lights": {"hemi": {"sky": "#5a6480", "ground": "#1c1a24", "intensity": 1.15},
                      "key": {"color": "#b8c4e0", "intensity": 1.5, "from": [0.35, 0.6, 0.8], "shadow": True}},
           "fog": {"color": "#232838", "density": 0.006}}
WARM_NIGHT_OV = {"post": {"toneMapping": "none", "exposure": 0.9, "bloom": {"strength": 0.35, "radius": 0.8, "threshold": 0.9},
                          "ao": {"radius": 1.5, "intensity": 1},
                          "grade": {"saturation": 1.08, "contrast": 1.0, "lift": [0, 0, 0], "gain": [1.14, 1.0, 0.82], "gamma": 1, "vignette": 0}},
                 "lights": {"hemi": {"sky": "#8a5c4c", "ground": "#332016", "intensity": 1.35},
                            "key": {"color": "#ffd8c0", "intensity": 2.5, "from": [0.35, 0.6, 0.8], "shadow": True}}}
KITCH_DARK_OV = {"lights": {"hemi": {"sky": "#7a7c8c", "ground": "#3a3630", "intensity": 0.95},
                            "key": {"color": "#c8d2e8", "intensity": 1.0, "from": [0.5, 0.6, 0.7], "shadow": True}},
                 "post": {"toneMapping": "none", "exposure": 0.85, "bloom": {"strength": 0.3, "radius": 0.7, "threshold": 0.9},
                          "grade": {"saturation": 0.95, "contrast": 1, "lift": [0, 0, 0], "gain": [0.97, 0.98, 1.06], "gamma": 1, "vignette": 0}}}
SCENES.update({
    "aerialDusk": dict(set="aerialKingdoms", look="DUSK_MAGENTA", lookOverrides={**DUSK_OV, "fog": {"color": "#c9a0b4", "density": 0.0007}},
                       shadow={"focus": [0, 0, -600], "extent": 700}),
    "stDusk":  dict(set="fireStreet", look="DUSK_MAGENTA", lookOverrides=DUSK_OV, setParams={"houses": {"lit": 0.35}},
                    shadow={"focus": [0, 0, -8], "extent": 48}),
    "stNight": dict(set="fireStreet", look="NIGHT_EMBER", lookOverrides=NIGHT_OV, setParams={"houses": {"lit": 0.55}},
                    shadow={"focus": [0, 0, -8], "extent": 48}),
    "stDark":  dict(set="fireStreet", look="NIGHT_EMBER", lookOverrides=DARK_OV, setParams={"houses": {"lit": 0}, "flames": False},
                    shadow={"focus": [0, 0, -8], "extent": 48}),
    "stWarm":  dict(set="fireStreet", look="NIGHT_EMBER", lookOverrides=WARM_NIGHT_OV, setParams={"houses": {"lit": 0.35}},
                    shadow={"focus": [0, 0, -8], "extent": 48}),
    "waNight": dict(set="waterStreet", look="NIGHT_EMBER", lookOverrides=NIGHT_OV, setParams={"houses": {"lit": 0.5}},
                    shadow={"focus": [0, 0, -8], "extent": 48}),
    "waDark":  dict(set="waterStreet", look="NIGHT_EMBER", lookOverrides=DARK_OV, setParams={"houses": {"lit": 0}},
                    shadow={"focus": [0, 0, -8], "extent": 48}),
    "waWarm":  dict(set="waterStreet", look="NIGHT_EMBER", lookOverrides=WARM_NIGHT_OV, setParams={"houses": {"lit": 0.3}},
                    shadow={"focus": [0, 0, -8], "extent": 48}),
    "courtDusk2": dict(set="fireCourtyard", look="DUSK_MAGENTA", lookOverrides=DUSK_OV, shadow={"focus": [0, 0, -8], "extent": 50}),
    "plazaDusk": dict(set="tabletPlaza", look="DUSK_MAGENTA", lookOverrides=DUSK_OV, shadow={"focus": [0, 0, -4], "extent": 34}),
    "kitchDark": dict(set="kitchen", setParams={"chairs": []}, look="INTERIOR_NEUTRAL", lookOverrides=KITCH_DARK_OV,
                      shadow={"focus": [-4, 3, -3], "extent": 26}),
    "fieldNight": dict(set="nightField", look="NIGHT_EMBER", lookOverrides=NIGHT_OV, setParams={"houses": {"lit": 0.55}},
                       shadow={"focus": [0, 0, -10], "extent": 55}),
    "fieldDark": dict(set="nightField", look="NIGHT_EMBER", lookOverrides=DARK_OV, setParams={"houses": {"lit": 0}},
                      shadow={"focus": [0, 0, -10], "extent": 55}),
})

# Hero house: prop-built at the end of the street, front face toward camera (+Z).
HX, HZ = 11.0, -31.0
WIN = {  # name: (dx, y, w, h)
    "porch": (-5.2, 4.6, 1.1, 1.5), "kitchen": (-4.2, 7.6, 2.6, 2.6), "stairs": (0.4, 10.6, 1.9, 2.4),
    "top": (0.0, 14.9, 2.2, 2.6), "extra1": (4.4, 7.6, 2.4, 2.6), "extra2": (-4.4, 11.8, 2.2, 2.4),
    "extra3": (4.4, 11.8, 2.2, 2.4), "doorwin": (3.2, 4.4, 1.4, 2.0)}
def house(lit=(), bright=1.7):
    items = [
        dict(shape="box", pos=[HX, 8.5, HZ], size=[15, 17, 10], color="#5c4a52"),
        dict(shape="box", pos=[HX, 17.6, HZ], size=[16.4, 1.2, 11.4], color="#3a2c34"),
        dict(shape="box", pos=[HX - 3.9, 19.6, HZ], size=[9.6, 0.7, 11.6], color="#33262e", rotZ=26),
        dict(shape="box", pos=[HX + 3.9, 19.6, HZ], size=[9.6, 0.7, 11.6], color="#3d2d36", rotZ=-26),
        dict(shape="box", pos=[HX + 5.6, 20.6, HZ - 2], size=[1.6, 4.4, 1.6], color="#6a4a42"),
        dict(shape="box", pos=[HX, 0.35, HZ + 8.5], size=[7, 0.7, 7], color="#7d7a74"),          # driveway slab
        dict(shape="box", pos=[HX - 3.4, 2.6, HZ + 5.4], size=[6.4, 0.5, 2.6], color="#4a3a42"),  # porch roof
        dict(shape="box", pos=[HX - 6.2, 1.3, HZ + 6.4], size=[0.45, 2.6, 0.45], color="#8a7a72"),
        dict(shape="box", pos=[HX - 0.6, 1.3, HZ + 6.4], size=[0.45, 2.6, 0.45], color="#8a7a72"),
        dict(shape="box", pos=[HX - 3.4, 2.3, HZ + 5.05], size=[2.2, 4.6, 0.3], color="#2e2430"), # door
        dict(shape="box", pos=[HX - 8.6, 1.1, HZ + 7], size=[0.35, 2.2, 0.35], color="#5a4a3a"),  # mailbox post
        dict(shape="box", pos=[HX - 8.6, 2.5, HZ + 7], size=[1.3, 0.8, 0.9], color="#7a3b3b"),
        dict(shape="cyl", pos=[HX + 8.8, 3.4, HZ + 5], size=[0.55, 6.8], color="#3c2e28"),        # bare tree trunk
        dict(shape="box", pos=[HX + 7.6, 7.6, HZ + 5], size=[3.4, 0.4, 0.4], color="#3c2e28", rotZ=32),
        dict(shape="box", pos=[HX + 10.0, 7.9, HZ + 5], size=[3.2, 0.4, 0.4], color="#3c2e28", rotZ=-28),
    ]
    for name, (dx, y, w, h) in WIN.items():
        on = name in lit
        items.append(dict(shape="box", pos=[HX + dx, y, HZ + 5.06], size=[w + 0.35, h + 0.35, 0.18], color="#d8cfc2"))
        items.append(dict(shape="box", pos=[HX + dx, y, HZ + 5.18], size=[w, h, 0.18],
                          color="#ffca7a" if on else "#14161e", glow=bright*0.62 if on else 0))
    return props(*items)
ALLWIN = tuple(WIN.keys())
def lamp_post(x, z, on=True):
    return [dict(shape="cyl", pos=[x, 3.6, z], size=[0.28, 7.2], color="#2c2c34"),
            dict(shape="box", pos=[x, 7.5, z], size=[1.1, 1.1, 1.1], color="#ffd9a0" if on else "#1a1c24", glow=1.5 if on else 0)]
def bed_set(lamp_on=True):
    return props(
        dict(shape="box", pos=[-5.5, 1.0, -7.5], size=[4.5, 1.2, 7], color="#7a5a3c"),
        dict(shape="box", pos=[-5.5, 1.75, -9.8], size=[3.6, 0.5, 1.8], color="#f2ead8"),
        dict(shape="box", pos=[-5.5, 1.7, -5.8], size=[4.3, 0.35, 3.6], color="#3a5a8a"),
        dict(shape="box", pos=[-1.8, 1.5, -9.6], size=[1.8, 3.0, 1.8], color="#6a4a30"),
        dict(shape="cyl", pos=[-1.8, 3.9, -9.6], size=[0.9, 1.4], color="#ffd9a0" if lamp_on else "#4a4a52", glow=1.6 if lamp_on else 0),
        dict(shape="box", pos=[-4, 0.12, -3.2], size=[7, 0.24, 4.5], color="#8a3b4a"),
        dict(shape="box", pos=[2.5, 3.2, -10.4], size=[4.5, 6.4, 0.8], color="#6a4a30"),
        dict(shape="box", pos=[1.6, 4.6, -9.9], size=[0.7, 1.6, 0.5], color="#b04a30"),
        dict(shape="box", pos=[2.5, 4.6, -9.9], size=[0.7, 1.6, 0.5], color="#31556e"),
        dict(shape="box", pos=[3.4, 4.6, -9.9], size=[0.7, 1.6, 0.5], color="#3f9e4d"),
        dict(shape="box", pos=[-8.5, 5.5, -10.5], size=[3.4, 4.2, 0.3], color="#1c2438", glow=0.25))
FLAME = lambda pos, size=1.1, follow=None: dict({"type": "flame", "pos": list(pos), "size": size, "light": 7},
                                               **({"follow": follow} if follow is not None else {}))
NIGHT_CROWD = lambda seed=1, mood="calm", walk=0.4: [
    crowd([-9, -64, -5, -22], 16, "water", 55, mood, walk, seed),
    crowd([-1, -72, 7, -44], 12, "fire", -55, mood, walk, seed + 4)]
HOUSE_CAM = lambda push=0.14: cam([3.0, 6.9, -24], [-7.5, 6.0, 11], push=push)   # Milo fg left, whole house right
HOUSE_WIDE = lambda push=0.12: cam([3, 7.4, -26], [-9.5, 8.0, 17], push=push)

# ---------------------------------------------------------------- premise: the house (dusk -> night)
S("01_aerial", 0, "aerialDusk", camera=cam([0, 0, -260], [38, 148, 128], push=0.12, fov=50),
  sfx=[{"type": "transition", "at": 0}])
S("02_one_house", 6, "stDusk",
  actors=[A("milo", -3.5, -6, yaw=55, face="neutralTalk", talk=True, look=[0.05, -0.04])],
  crowds=NIGHT_CROWD(1, "calm", 0.4), camera=HOUSE_CAM(),
  vfx=[house(), EMBERS((0, 10, -18), 160, 0.14, 1.2)],
  sfx=[{"type": "pop_soft_in", "word": 7}])
S("03_nobody_lived", 14, "stDusk",
  actors=[A("milo", -2.5, -5, yaw=35, face="neutralTalk", faces=[(17, "blank")], talk=True, look=[0.04, -0.03])],
  crowds=NIGHT_CROWD(3, "calm", 0.4), camera=med(-2.5, -5, side=4.2, dist=12.5, ty=4.2),
  vfx=[house(), props(*(barrel(-7.5, -13) + barrel(5, -16)))],
  sfx=[{"type": "click", "word": 17}])
S("04_no_car", 23, "stDusk",
  actors=[A("milo", -4.5, -4, yaw=60, face="deadpan", talk=True, look=[0.05, 0.03])],
  camera=cam([5, 3.2, -22], [-6, 4.2, 6], push=0.15),
  vfx=[house(), props(dict(shape="box", pos=[2.4, 1.1, -18], size=[1.3, 0.8, 0.9], color="#7a3b3b"))],
  sfx=[{"type": "pop_soft", "word": 24}])
S("05_no_curtains", 28, "stNight",
  actors=[A("milo", -3, -6, yaw=50, face="worried", talk=True, look=[0.05, -0.05])],
  camera=cam([8, 10, -25], [-5, 6.8, 8], push=0.1),
  vfx=[house(), STEAM([16, 22, -33], n=8, size=6, color="#9a8f96", op=0.3, rise=7)],
  sfx=[{"type": "transition", "at": 0}])
S("06_no_one_home", 31, "stNight",
  actors=[A("milo", -1, -5.5, yaw=18, face="deadpan", faces=[(33, "blank")], talk=True)],
  crowds=NIGHT_CROWD(5, "calm", 0.35), camera=close(-1, -5.5, side=2.4, dist=8.4),
  vfx=[house(), props(*(barrel(-7, -13) + barrel(5.5, -15)))],
  sfx=[{"type": "pop_b", "word": 33}])
S("07_every_night", 36, "stNight",
  actors=[A("milo", -4, -5, yaw=45, face="neutralTalk", talk=True, look=[0.05, -0.04]),
          A("sister", -6.5, -8, yaw=40, face="happyArcs")],
  crowds=NIGHT_CROWD(7, "calm", 0.45), camera=HOUSE_WIDE(),
  vfx=[house(), EMBERS((0, 10, -18), 200, 0.14, 1.3)],
  sfx=[{"type": "clock_tick", "at": 0, "gain": -5}])
S("08_click_porch", 41, "stNight",
  actors=[A("milo", -3.5, -6, yaw=55, face="blank", faces=[(43, "hollowShock")], talk=True, look=[0.05, -0.05])],
  crowds=NIGHT_CROWD(9, "stunned", 0.15), camera=HOUSE_CAM(0.1),
  vfx=[house(lit=("porch",)), FLAME((5.8, 4.6, -25.2), 0.8)],
  sfx=[{"type": "click", "word": 41}])
S("09_porch_wakes", 43, "stNight",
  actors=[A("milo", -1.5, -5.5, yaw=30, face="hollowShock", faces=[(45, "blank")], talk=True, look=[0.05, -0.05])],
  camera=close(-1.5, -5.5, side=-2.2, dist=8.2),
  vfx=[house(lit=("porch",)), props(*(barrel(-6.5, -12) + barrel(5, -14)))],
  sfx=[{"type": "pop_soft_in", "word": 45}])
S("10_kitchen_light", 47, "stNight",
  actors=[A("milo", -3.5, -6, yaw=55, face="blank", talk=True, look=[0.05, -0.04])],
  crowds=NIGHT_CROWD(11, "stunned", 0.15), camera=cam([5, 7.2, -24], [-7, 5.8, 9], push=0.1),
  vfx=[house(lit=("porch", "kitchen"))],
  sfx=[{"type": "click", "at": 2}])
S("11_stairs_light", 50, "stNight",
  actors=[A("milo", -3.5, -6, yaw=55, face="worried", talk=True, look=[0.05, -0.05])],
  camera=cam([6, 9.2, -24], [-6.5, 6.6, 9], push=0.1),
  vfx=[house(lit=("porch", "kitchen", "stairs"))],
  sfx=[{"type": "pop_soft", "at": 2}])
S("12_every_window", 53, "stNight",
  actors=[A("milo", -4, -5, yaw=50, face="blank", talk=True, look=[0.05, -0.05]),
          A("sister", -6.8, -8.5, yaw=45, face="blank")],
  crowds=NIGHT_CROWD(13, "stunned", 0.12), camera=HOUSE_WIDE(0.1),
  vfx=[house(lit=ALLWIN), EMBERS((2, 12, -20), 220, 0.15, 1.4)],
  sfx=[{"type": "click", "word": 54}, {"type": "pop_b", "word": 56}, {"type": "pop_c", "word": 58}])
S("13_walking_through", 59, "stNight",
  actors=[A("milo", -2, -5.5, yaw=35, face="worried", faces=[(62, "nervous")], talk=True, look=[0.05, -0.04])],
  camera=med(-2, -5.5, side=-3.6, dist=12, ty=4.2),
  vfx=[house(lit=ALLWIN), props(*(barrel(-7, -13) + barrel(5.5, -15)))],
  sfx=[{"type": "riser", "at": 0, "lead": 1.84}])
S("14_baker_crosses", 64, "stNight",
  actors=[A("baker", -5, -9, yaw=None, face="worried", clips=[CA("walk", -10)], to=[4.5, -13]),
          A("milo", -3.5, -4.5, yaw=40, face="neutralTalk", talk=True, look=[0.04, -0.02])],
  crowds=[crowd([-8, -56, -4, -16], 14, "water", 55, "calm", 0.4, 15)],
  camera=track([0, 4.4, -9], [4.5, 5.2, 4], [5, 0, -3]),
  vfx=[house(lit=ALLWIN), props(*(stall(-6.6, -20, "#c8382c") + barrel(6, -10)))],
  sfx=[{"type": "whoosh_quick", "at": 0}])
S("15_avoid_it", 70, "stNight",
  actors=[A("baker", 2.5, -9, yaw=-35, face="nervous", look=[0.05, -0.04])],
  camera=close(2.5, -9, side=2.4, dist=8.4),
  vfx=[house(lit=ALLWIN), props(*(barrel(-4, -14) + barrel(6.5, -13)))],
  sfx=[{"type": "pop_soft", "word": 70}])
S("16_guard_salutes", 72, "stNight",
  actors=[A("guard", -3, -7, yaw=45, face="blank", faces=[(74, "dotSmile")], clips=[CW("handUpQuick", 74)], prop="spear"),
          A("milo", -6, -4.5, yaw=30, face="neutralTalk", talk=True)],
  crowds=NIGHT_CROWD(17, "calm", 0.35), camera=med(-3.5, -6.5, side=4.4, dist=12.5, ty=4.2),
  vfx=[house(lit=ALLWIN)],
  sfx=[{"type": "pop_soft_in", "word": 74}])
S("17_just_in_case", 76, "stNight",
  actors=[A("guard", -2.5, -7, yaw=40, face="smug", look=[0.05, -0.04])],
  camera=close(-2.5, -7, side=-2.2, dist=8.2),
  vfx=[house(lit=ALLWIN), props(*(barrel(-7, -13) + barrel(4.5, -14)))],
  sfx=[{"type": "click", "word": 77}])
S("18_strange_part", 79, "stNight",
  actors=[A("milo", -1, -5.5, yaw=15, face="smug", talk=True, look=[0.04, -0.02])],
  crowds=NIGHT_CROWD(19, "calm", 0.35), camera=close(-1, -5.5, whip=7),
  vfx=[house(lit=ALLWIN), props(*(barrel(-6.5, -12) + barrel(5, -14)))],
  sfx=[{"type": "whoosh_air", "at": 0}])
S("19_top_window", 87, "stNight",
  actors=[A("milo", -3.5, -6, yaw=55, face="neutralTalk", talk=True, look=[0.05, -0.05])],
  camera=cam([6.5, 10.6, -24], [-6.5, 7.0, 9], push=0.08),
  vfx=[house(lit=ALLWIN)],
  sfx=[{"type": "pop_soft", "word": 90}])
S("20_blink_one", 93, "stNight",
  actors=[A("milo", -3.5, -6, yaw=55, face="blank", talk=True, look=[0.05, -0.05])],
  camera=cam([6.5, 11, -24], [-6.5, 7.4, 8], push=0.05),
  vfx=[house(lit=tuple(w for w in ALLWIN if w != "top"))],
  sfx=[{"type": "click", "word": 93}])
S("21_blink_two", 94, "stNight",
  actors=[A("milo", -3.5, -6, yaw=55, face="blank", faces=[(94, "dotSmile")], talk=True, look=[0.05, -0.05])],
  camera=cam([5.5, 10.6, -24], [-7.5, 6.9, 9.5], push=0.05),
  vfx=[house(lit=ALLWIN, bright=2.1)],
  sfx=[{"type": "bell_pop", "word": 94}])
S("22_goodnight", 95, "stNight",
  actors=[A("milo", -1.5, -5.5, yaw=28, face="dotSmile", talk=True, look=[0.05, -0.05],
           clips=[CW("wave", 99)])],
  crowds=NIGHT_CROWD(21, "calm", 0.3), camera=med(-1.5, -5.5, side=-3.8, dist=12, ty=4.2),
  vfx=[house(lit=ALLWIN), props(*(barrel(-6.5, -12) + barrel(5, -14)))],
  sfx=[{"type": "pop_soft_in", "word": 99}])

# ---------------------------------------------------------------- Milo trait + grandma
S("23_my_name", 101, "stNight",
  actors=[A("milo", -1, -5.5, yaw=12, face="neutralTalk", talk=True, clips=[CW("handUpQuick", 104)])],
  crowds=NIGHT_CROWD(23, "calm", 0.4), camera=med(-1, -5.5, side=3.6, dist=12),
  vfx=[house(lit=ALLWIN), props(*(barrel(-6.5, -12) + barrel(5, -14)))],
  sfx=[{"type": "pop_soft", "word": 104}])
S("24_afraid_dark", 106, "stNight",
  actors=[A("milo", -1, -5.5, yaw=10, face="worried", faces=[(109, "nervous")], talk=True, look=[-0.04, 0.02])],
  camera=close(-1, -5.5, side=-2.2, dist=8.2),
  vfx=[house(lit=ALLWIN), props(*(barrel(-6.5, -12) + barrel(5, -14)))],
  sfx=[{"type": "pop_b", "word": 109}])
S("25_lamp_on", 112, "kitchenN",
  actors=[A("milo", -3.2, -4.5, yaw=25, face="happyArcs", talk=True, look=[-0.03, -0.02])],
  camera=cam([-3.4, 4.0, -5.5], [6.5, 4.6, 3.5], push=0.16, fov=40),
  setParams={"chairs": [], "table": None}, vfx=[bed_set(True)],
  sfx=[{"type": "transition", "at": 0}, {"type": "click", "word": 116}])
S("26_flashlight", 118, "kitchenN",
  actors=[A("milo", -3, -4.5, yaw=20, face="smug", talk=True, clips=[CW("presentPlate", 122)])],
  camera=close(-3, -4.5, side=2.4, dist=8.2),
  setParams={"chairs": [], "table": None},
  vfx=[bed_set(True), props(dict(shape="cyl", pos=[-1.6, 3.3, -3.6], size=[0.32, 1.1], color="#c8382c", rotZ=65),
                            dict(shape="box", pos=[-0.9, 3.7, -3.6], size=[0.5, 0.5, 0.5], color="#fff2c8", glow=1.8))],
  sfx=[{"type": "click", "word": 122}])
S("27_lamp_tired", 124, "kitchenN",
  actors=[A("milo", -3.4, -4.8, yaw=30, face="deadpan", faces=[(129, "eyesClosedTalk")], talk=True, look=[-0.04, -0.02])],
  camera=cam([-3.8, 4.2, -5.5], [5.5, 4.8, 4.5], push=0.14, fov=40),
  setParams={"chairs": [], "table": None}, vfx=[bed_set(True)],
  sfx=[{"type": "pop_c", "word": 130}])
S("28_school_wide", 131, "courtDusk2",
  actors=[A("milo", 0, -5, yaw=0, face="neutralTalk", talk=True)],
  crowds=[crowd([-20, -18, -8, -4], 18, "fire", 40, "cheer", 0.15, 31, 0.2),
          crowd([8, -18, 20, -4], 18, "water", -40, "cheer", 0.15, 35, 0.2)],
  camera=wide(0, -5, dist=23, h=7.5, ty=4.5),
  sfx=[{"type": "transition", "at": 0}])
S("29_nightlight_boy", 137, "courtDusk2",
  actors=[A("milo", 0, -5, yaw=0, face="worried", talk=True, look=[-0.04, 0])],
  crowds=[crowd([-16, -16, -7, -6], 12, "fire", 40, "cheer", 0.1, 37, 0.3),
          crowd([7, -16, 16, -6], 12, "water", -40, "cheer", 0.1, 39, 0.3)],
  camera=close(0, -5, side=-1.8, dist=8.2),
  sfx=[{"type": "pop_soft_in", "word": 137}])
S("30_grandma_says", 139, "kitchen",
  actors=[A("grandma", -5, -4, yaw=38, face="dotSmile"),
          A("milo", -1.2, -6.5, yaw=-42, face="neutralTalk", talk=True)],
  camera=cam([-3.4, 4.2, -5], [7.5, 4.6, 3.5], push=0.16, fov=40),
  setParams={"chairs": [], "table": {"x": -3.2, "z": -8.8, "length": 5.5, "width": 2.2, "height": 1.5}},
  vfx=[props(dict(shape="cyl", pos=[-2.4, 1.85, -7.6], size=[0.8, 0.45], color="#31556e"),
             dict(shape="box", pos=[2.5, 3.2, -10.4], size=[4.5, 6.4, 0.8], color="#6a4a30"))],
  sfx=[{"type": "transition", "at": 0}])
S("31_lit_window_promise", 144, "kitchen",
  actors=[A("grandma", -4, -3.5, yaw=28, face="dotSmile", talk=True, clips=[CW("pointUp", 145)]),
          A("milo", 0.5, -6, yaw=-52, face="blank")],
  camera=close(-4, -3.5, side=2.4, dist=8.4),
  setParams={"chairs": [], "table": {"x": -3.2, "z": -8.8, "length": 5.5, "width": 2.2, "height": 1.5}},
  sfx=[{"type": "bell_pop", "word": 148}])
S("32_expected_home", 149, "kitchen",
  actors=[A("grandma", -4.5, -4, yaw=32, face="dotSmile", talk=True),
          A("milo", -1, -6.2, yaw=-38, face="blank", faces=[(153, "dotSmile")])],
  camera=cam([-2.8, 4.4, -5], [6.8, 4.8, 3.2], push=0.14, fov=40),
  setParams={"chairs": [], "table": {"x": -3, "z": -9, "length": 6, "width": 2.2, "height": 1.4}},
  vfx=[props(dict(shape="box", pos=[-8.5, 5.5, -10.5], size=[3.4, 4.2, 0.3], color="#ffd9a0", glow=1.2))])

# ---------------------------------------------------------------- blackout turn
S("33_blackest_night", 155, "stDark",
  actors=[A("milo", -2, -8, yaw=30, face="worried", talk=True, look=[0.03, -0.05])],
  crowds=NIGHT_CROWD(25, "panic", 0.55), camera=cam([2, 7.5, -18], [-5, 2.0, 10], push=0.14),
  vfx=[house(), RAIN(3000), STEAM([8, 20, -36], n=10, size=10, color="#3c4252", op=0.5, rise=6)],
  sfx=[{"type": "riser_fear", "at": 0, "lead": 7.15}, {"type": "thunder", "word": 158},
       {"type": "rain_heavy", "dur": "shot", "gain": -10}])
S("34_storm_knocked", 163, "stDark",
  actors=[A("milo", -3, -6, yaw=40, face="hollowShock", talk=True, look=[0.04, -0.04])],
  crowds=NIGHT_CROWD(27, "panic", 0.6), camera=HOUSE_WIDE(0.12),
  vfx=[house(), RAIN(3200)],
  sfx=[{"type": "rain_heavy", "dur": "shot", "gain": -9}, {"type": "crowd_panic", "dur": "shot", "gain": -16}])
S("35_every_light", 168, "waDark",
  actors=[A("milo", -1.5, -5.5, yaw=20, face="worried", talk=True)],
  crowds=SIDES(29, "panic", 0.5), camera=wide(-1, -8, h=10, ty=6.5),
  vfx=[RAIN(3000), props(*lamp_post(6.5, -14, on=False)), props(*lamp_post(-7.5, -20, on=False))],
  sfx=[{"type": "rain_heavy", "dur": "shot", "gain": -10}])
S("36_streetlights", 171, "stDark",
  actors=[A("milo", -2.5, -6, yaw=35, face="blank", talk=True, look=[0.04, -0.05])],
  camera=cam([5, 6.5, -16], [-5, 4.6, 5], push=0.12),
  vfx=[house(), RAIN(2600), props(*lamp_post(4.5, -13, on=False))],
  sfx=[{"type": "click", "word": 171}, {"type": "rain_heavy", "dur": "shot", "gain": -11}])
S("37_gone_one", 172, "stDark",
  actors=[A("milo", -1, -5.5, yaw=15, face="hollowShock", talk=True)],
  camera=close(-1, -5.5, side=2.2, dist=8.2),
  vfx=[house(), RAIN(2200, (0, 13, -14))],
  sfx=[{"type": "pop_soft", "word": 172}, {"type": "rain_light", "dur": "shot", "gain": -11}])
S("38_kitchen_lights", 173, "kitchDark",
  actors=[A("milo", -3.2, -4.5, yaw=25, face="worried", talk=True, look=[-0.03, -0.03]),
          A("mom", 0.8, -6.5, yaw=-40, face="worried")],
  camera=cam([-3.2, 4.1, -5.5], [6.8, 4.6, 3.5], push=0.14, fov=40),
  setParams={"chairs": [], "table": {"x": -3.2, "z": -8.8, "length": 5.5, "width": 2.2, "height": 1.5}},
  vfx=[bed_set(False)],
  sfx=[{"type": "transition", "at": 0}, {"type": "rain_light", "dur": "shot", "gain": -14}])
S("39_gone_two", 175, "kitchDark",
  actors=[A("milo", -3, -4.5, yaw=20, face="blank", talk=True)],
  camera=close(-3, -4.5, side=-2.2, dist=8.2),
  setParams={"chairs": [], "table": None}, vfx=[bed_set(False)],
  sfx=[{"type": "click", "word": 175}])
S("40_lamp_gave_up", 176, "kitchDark",
  actors=[A("milo", -3.4, -4.8, yaw=32, face="nervous", faces=[(179, "hollowShock")], talk=True, look=[-0.04, -0.03])],
  camera=cam([-3.8, 4.2, -5.5], [5.5, 4.8, 4.5], push=0.12, fov=40),
  setParams={"chairs": [], "table": None}, vfx=[bed_set(False)],
  sfx=[{"type": "pop_b", "word": 179}, {"type": "rain_light", "dur": "shot", "gain": -14}])
S("41_sister_walking", 181, "waDark",
  actors=[A("sister", 2, -3, yaw=None, face="worried", clips=[CA("walk", -10)], to=[2, -15]),
          A("milo", -4.5, -5, yaw=35, face="worried", talk=True)],
  crowds=[crowd([-8, -56, -4.5, -14], 12, "water", 55, "worried", 0.45, 31)],
  camera=track([0, 4.3, -5], [5.5, 4.8, 6.5], [0, 0, -11]),
  vfx=[RAIN(2600), props(*lamp_post(6.5, -16, on=False)), props(*(barrel(-7, -14) + barrel(8, -22)))],
  sfx=[{"type": "transition", "at": 0}, {"type": "rain_light", "dur": "shot", "gain": -11}])
S("42_alone", 188, "waDark",
  actors=[A("sister", 1.5, -9, yaw=15, face="nervous", look=[-0.04, 0])],
  camera=med(1.5, -9, side=-3.6, dist=12, ty=4.1),
  vfx=[RAIN(2400), props(*lamp_post(6, -15, on=False)), props(*(barrel(-6, -16) + barrel(8.5, -20)))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -11}, {"type": "pop_soft", "word": 188}])
S("43_far_end", 195, "fieldDark",
  actors=[A("sister", -3, -12, yaw=20, face="worried", clips=[CA("walk", -10)], to=[-1, -20])],
  crowds=[crowd([-24, -40, -10, -18], 14, "water", 30, "worried", 0.3, 33)],
  camera=wide(-2, -12, dist=26, h=8.5, ty=4.5),
  vfx=[RAIN(2400, (0, 14, -24), 0.45), props(*lamp_post(5, -18, on=False))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -12}])
S("44_mom_hand", 200, "stDark",
  actors=[A("mom", -3.2, -5.5, yaw=32, face="worried", clips=[CW("reachForward", 202)]),
          A("milo", -0.6, -4.8, yaw=-25, face="worried", talk=True)],
  crowds=NIGHT_CROWD(29, "worried", 0.4), camera=med(-2, -5.2, side=4.2, dist=12, ty=4.1),
  vfx=[house(), RAIN(2000, (0, 13, -16), 0.45)],
  sfx=[{"type": "transition", "at": 0}, {"type": "rain_light", "dur": "shot", "gain": -12}])
S("45_squeaked", 205, "stDark",
  actors=[A("milo", -0.8, -5, yaw=-15, face="nervous", faces=[(207, "blank")], talk=True),
          A("mom", -3.6, -6, yaw=38, face="worried")],
  camera=close(-1.4, -5.4, side=-2.4, dist=8.4),
  vfx=[house(), RAIN(1800, (0, 13, -14), 0.4)],
  sfx=[{"type": "pop_c", "word": 207}, {"type": "rain_light", "dur": "shot", "gain": -12}])
S("46_dad_candle", 208, "stDark",
  actors=[A("dad", 2.5, -3, yaw=None, face="worried", clips=[CA("runLeaning", -10)], to=[2.5, -14]),
          A("milo", -4.5, -5, yaw=35, face="worried", talk=True)],
  crowds=[crowd([-8, -52, -4.5, -14], 12, "fire", 55, "worried", 0.4, 35)],
  camera=track([0, 4.3, -5], [5.8, 4.8, 6.5], [0, 0, -10]),
  vfx=[house(), RAIN(2400), FLAME((3.6, 3.6, -3.4), 1.0, follow=0),
       props(dict(shape="cyl", pos=[3.6, 2.9, -3.4], size=[0.22, 1.0], color="#f2ead8"))],
  sfx=[{"type": "whoosh_quick", "at": 0}, {"type": "fire", "dur": "shot", "gain": -16},
       {"type": "rain_light", "dur": "shot", "gain": -11}])
S("47_wind_blew", 214, "stDark",
  actors=[A("dad", 1.5, -8, yaw=25, face="blank", faces=[(216, "worried")], look=[0.03, 0.03]),
          A("milo", -4, -5.5, yaw=35, face="worried", talk=True)],
  camera=med(-0.5, -7, side=4.4, dist=12, ty=4.1),
  vfx=[house(), RAIN(2600), STEAM([3, 4.2, -8.4], n=6, size=2.5, color="#b8bcc6", op=0.5, rise=5)],
  sfx=[{"type": "whoosh_air", "word": 215}, {"type": "hiss", "word": 217},
       {"type": "rain_light", "dur": "shot", "gain": -11}])
S("48_two_steps", 220, "waDark",
  actors=[A("dad", 0.5, -7, yaw=15, face="deadpan", look=[0, 0.05])],
  camera=close(0.5, -7, side=-2.2, dist=8.2),
  vfx=[RAIN(2000, (0, 13, -14), 0.45), props(*lamp_post(6, -14, on=False))],
  sfx=[{"type": "pop_soft", "word": 221}, {"type": "rain_light", "dur": "shot", "gain": -12}])
S("49_guard_lantern", 222, "stDark",
  actors=[A("guard", -3, -7, yaw=40, face="worried", clips=[CW("castUpBoth", 224)], prop="spear"),
          A("milo", -6, -4.5, yaw=30, face="neutralTalk", talk=True)],
  crowds=NIGHT_CROWD(31, "worried", 0.4), camera=med(-3.5, -6.5, side=4.4, dist=12.5, ty=4.2),
  vfx=[house(), RAIN(2000, (0, 13, -16), 0.45), FLAME((-1.4, 4.6, -6.2), 1.3, follow=0),
       props(dict(shape="box", pos=[-1.4, 3.9, -6.2], size=[0.9, 1.1, 0.9], color="#ffd9a0", glow=1.4))],
  sfx=[{"type": "pop_soft_in", "word": 224}, {"type": "fire", "dur": "shot", "gain": -15},
       {"type": "rain_light", "dur": "shot", "gain": -12}])
S("50_baker_loaf", 227, "stDark",
  actors=[A("baker", -3.5, -8, yaw=25, face="worried", clips=[CW("castUpBoth", 229)]),
          A("milo", 2.5, -5.5, yaw=-30, face="neutralTalk", talk=True)],
  crowds=NIGHT_CROWD(33, "worried", 0.4), camera=med(-2, -7, side=-4.2, dist=12.5, ty=4.2),
  vfx=[house(), RAIN(2000, (0, 13, -16), 0.45),
       props(dict(shape="box", pos=[-1.9, 5.6, -7.2], size=[1.7, 0.9, 1.0], color="#ffca7a", glow=1.7))],
  sfx=[{"type": "pop_b", "word": 229}, {"type": "rain_light", "dur": "shot", "gain": -12}])
S("51_glowing_loaf", 231, "stDark",
  actors=[A("baker", -2.5, -8, yaw=20, face="smug", look=[0.02, -0.04])],
  camera=close(-2.5, -8, side=2.4, dist=8.4),
  vfx=[house(), RAIN(1800, (0, 13, -14), 0.4),
       props(dict(shape="box", pos=[-0.9, 5.6, -7.2], size=[1.7, 0.9, 1.0], color="#ffca7a", glow=1.9))],
  sfx=[{"type": "bell_pop", "word": 231}, {"type": "rain_light", "dur": "shot", "gain": -12}])
S("52_nobody_see_road", 234, "fieldDark",
  actors=[A("milo", -3, -8, yaw=35, face="worried", talk=True, look=[0.04, 0.02]),
          A("mom", -6, -10, yaw=30, face="worried"), A("dad", 0.5, -11, yaw=20, face="worried")],
  crowds=[crowd([-24, -38, -10, -16], 16, "water", 30, "worried", 0.35, 37),
          crowd([8, -38, 24, -16], 16, "fire", -30, "worried", 0.35, 39)],
  camera=wide(-2, -10, dist=27, h=9, ty=5),
  vfx=[RAIN(2600, (0, 14, -24), 0.5), props(*lamp_post(6, -16, on=False))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -11}, {"type": "crowd_panic", "dur": "shot", "gain": -18}])

# ---------------------------------------------------------------- house wakes, pointing, rescue
S("53_then_click", 239, "stDark",
  actors=[A("milo", -3.5, -6, yaw=55, face="blank", faces=[(240, "hollowShock")], talk=True, look=[0.05, -0.05])],
  crowds=NIGHT_CROWD(35, "stunned", 0.12), camera=HOUSE_CAM(0.08),
  vfx=[house(lit=("porch",), bright=2.2), FLAME((5.8, 4.6, -25.2), 1.0), RAIN(1600, (0, 13, -18), 0.4)],
  sfx=[{"type": "click", "word": 240}, {"type": "rain_light", "dur": "shot", "gain": -13}])
S("54_end_of_street", 241, "stDark",
  actors=[A("milo", -4, -5, yaw=50, face="blank", talk=True, look=[0.05, -0.05]),
          A("mom", -6.8, -8, yaw=45, face="blank")],
  crowds=NIGHT_CROWD(37, "stunned", 0.12), camera=HOUSE_WIDE(0.1),
  vfx=[house(lit=("porch", "kitchen"), bright=2.2), RAIN(1500, (0, 13, -20), 0.38)],
  sfx=[{"type": "riser", "at": 0, "lead": 1.84}, {"type": "rain_light", "dur": "shot", "gain": -13}])
S("55_empty_house_woke", 247, "stDark",
  actors=[A("milo", -2, -5.5, yaw=32, face="hollowShock", faces=[(250, "bigHappy")], talk=True, look=[0.05, -0.04])],
  camera=med(-2, -5.5, side=-3.8, dist=12, ty=4.2),
  vfx=[house(lit=("porch", "kitchen", "stairs"), bright=2.2), RAIN(1400, (0, 13, -16), 0.36)],
  sfx=[{"type": "pop_soft_in", "word": 250}, {"type": "rain_light", "dur": "shot", "gain": -13}])
S("56_porch_first", 252, "stWarm",
  actors=[A("milo", -3.5, -6, yaw=55, face="blank", talk=True, look=[0.05, -0.04])],
  crowds=NIGHT_CROWD(39, "stunned", 0.15), camera=cam([5.5, 6.5, -24], [-5, 5.0, 3], push=0.1),
  vfx=[house(lit=("porch",), bright=2.3), FLAME((5.8, 4.6, -25.2), 1.0)],
  sfx=[{"type": "click", "word": 252}, {"type": "transition", "at": 0}])
S("57_kitchen_again", 255, "stWarm",
  actors=[A("milo", -3.5, -6, yaw=55, face="dotSmile", talk=True, look=[0.05, -0.04])],
  camera=cam([6, 8, -24], [-4.5, 5.8, 3], push=0.1),
  vfx=[house(lit=("porch", "kitchen"), bright=2.3)],
  sfx=[{"type": "pop_soft", "at": 2}])
S("58_stairs_again", 258, "stWarm",
  actors=[A("milo", -3.5, -6, yaw=55, face="dotSmile", faces=[(260, "bigHappy")], talk=True, look=[0.05, -0.05])],
  camera=cam([6.5, 10, -24], [-4, 6.6, 3], push=0.1),
  vfx=[house(lit=("porch", "kitchen", "stairs"), bright=2.3)],
  sfx=[{"type": "pop_b", "at": 2}])
S("59_every_window_bright", 261, "stWarm",
  actors=[A("milo", -4, -5, yaw=50, face="bigHappy", talk=True, look=[0.05, -0.05]),
          A("mom", -6.8, -8.5, yaw=45, face="bigHappy"), A("dad", -1.2, -9, yaw=40, face="bigHappy")],
  crowds=NIGHT_CROWD(41, "cheer", 0.3), camera=HOUSE_WIDE(0.1),
  vfx=[house(lit=ALLWIN, bright=2.4), EMBERS((2, 12, -20), 260, 0.16, 1.6)],
  sfx=[{"type": "click", "word": 262}, {"type": "pop_c", "word": 263}])
S("60_brighter_than_ever", 264, "stWarm",
  actors=[A("milo", -1.8, -5.5, yaw=30, face="bigHappy", faces=[(265, "laugh")], talk=True, look=[0.05, -0.05])],
  camera=close(-1.8, -5.5, side=-2.2, dist=8.2),
  vfx=[house(lit=ALLWIN, bright=2.5), props(*(barrel(-6.5, -12) + barrel(5, -14)))],
  sfx=[{"type": "bell_pop", "word": 265}])
S("61_top_blinked", 267, "stWarm",
  actors=[A("milo", -3.5, -6, yaw=55, face="blank", talk=True, look=[0.05, -0.05])],
  camera=cam([7, 11, -24], [-4.5, 6.8, 3], push=0.08),
  vfx=[house(lit=ALLWIN, bright=2.4)],
  sfx=[{"type": "pop_soft", "word": 271}])
S("62_blink_one2", 273, "stWarm",
  actors=[A("milo", -3.5, -6, yaw=55, face="blank", talk=True, look=[0.05, -0.05])],
  camera=cam([7, 11.5, -24], [-4.5, 7.2, 2], push=0.05),
  vfx=[house(lit=tuple(w for w in ALLWIN if w != "top"), bright=2.4)],
  sfx=[{"type": "click", "word": 273}])
S("63_blink_two2", 274, "stWarm",
  actors=[A("milo", -3.5, -6, yaw=55, face="dotSmile", talk=True, look=[0.05, -0.05])],
  camera=cam([6, 11, -24], [-5.5, 6.6, 3.5], push=0.05),
  vfx=[house(lit=ALLWIN, bright=2.7)],
  sfx=[{"type": "bell_pop", "word": 274}])
S("64_kept_blinking", 275, "stWarm",
  actors=[A("milo", -2.5, -5.5, yaw=38, face="blank", faces=[(279, "worried")], talk=True, look=[0.05, -0.05])],
  crowds=NIGHT_CROWD(43, "stunned", 0.15), camera=med(-2.5, -5.5, side=4.4, dist=12.5, ty=4.4),
  vfx=[house(lit=tuple(w for w in ALLWIN if w != "top"), bright=2.4)],
  sfx=[{"type": "click", "word": 279}])
S("65_slow_blink", 281, "stWarm",
  actors=[A("milo", -3.5, -6, yaw=55, face="worried", talk=True, look=[0.05, -0.05])],
  camera=cam([7, 11.5, -24], [-4.5, 7.2, 2], push=0.05),
  vfx=[house(lit=ALLWIN, bright=2.6)],
  sfx=[{"type": "pop_soft_in", "word": 281}])
S("66_fast_blink", 283, "stWarm",
  actors=[A("milo", -3.5, -6, yaw=55, face="blank", talk=True, look=[0.05, -0.05])],
  camera=cam([7.5, 12, -24], [-4, 7.6, 1.5], push=0.04),
  vfx=[house(lit=tuple(w for w in ALLWIN if w != "top"), bright=2.4)],
  sfx=[{"type": "click", "word": 283}, {"type": "pop_b", "at": 6}])
S("67_slow_again", 285, "stWarm",
  actors=[A("milo", -3.5, -6, yaw=55, face="blank", faces=[(286, "dotSmile")], talk=True, look=[0.05, -0.05])],
  camera=cam([6.5, 11.2, -24], [-5, 6.8, 3.2], push=0.05),
  vfx=[house(lit=ALLWIN, bright=2.7)],
  sfx=[{"type": "bell_pop", "word": 285}])
S("68_pointing", 287, "stWarm",
  actors=[A("milo", -1.8, -5.5, yaw=32, face="blank", faces=[(290, "bigHappy")], talk=True,
           look=[0.05, -0.05], clips=[CW("pointUp", 290)])],
  crowds=NIGHT_CROWD(45, "stunned", 0.15), camera=close(-1.8, -5.5, whip=6),
  vfx=[house(lit=ALLWIN, bright=2.6), props(*(barrel(-6.5, -12) + barrel(5, -14)))],
  sfx=[{"type": "whoosh_quick", "at": 0}, {"type": "riser_burst", "at": 0, "lead": 2.31}])
S("69_followed_light", 291, "stWarm",
  actors=[A("milo", 1.5, -2.5, yaw=None, face="bigHappy", talk=True, clips=[CA("runLeaning", -10)], to=[1.5, -16]),
          A("mom", -2.5, -4, yaw=None, face="worried", clips=[CA("walk", -10)], to=[-2.5, -15]),
          A("dad", 5, -4.5, yaw=None, face="worried", clips=[CA("walk", -10)], to=[5, -15.5])],
  crowds=[crowd([-8, -56, -4.5, -16], 14, "water", 55, "cheer", 0.45, 47, 0.1)],
  camera=track([1, 4.4, -4], [6.2, 5.0, 7], [0, 0, -12]),
  vfx=[house(lit=ALLWIN, bright=2.5), props(*lamp_post(6.8, -14, on=True)), EMBERS((0, 10, -18), 200, 0.15, 1.4)],
  sfx=[{"type": "whoosh_air", "at": 0}])
S("70_past_fountain", 298, "courtNightF",
  actors=[A("milo", -4.5, -6, yaw=None, face="bigHappy", talk=True, clips=[CA("walk", -10)], to=[-1, -11]),
          A("mom", -7, -8, yaw=None, face="worried", clips=[CA("walk", -10)], to=[-4, -12.5])],
  crowds=[crowd([-20, -18, -11, -8], 12, "water", 40, "cheer", 0.25, 49, 0.15),
          crowd([11, -18, 20, -8], 12, "fire", -40, "cheer", 0.25, 51, 0.15)],
  camera=track([-2, 4.2, -8], [3.5, 4.8, 4.5], [3.5, 0, -4.5]),
  vfx=[props(*fountain(3, -13)), {"type": "water", "pos": [3, 1.45, -13], "size": [7.4, 7.4],
       "deep": "#0f4a34", "light": "#2f8a58", "line": "#9fe0b8", "lineAmount": 0.38, "glint": 0.6}],
  sfx=[{"type": "transition", "at": 0}, {"type": "splash", "word": 300}])
S("71_past_bakery", 301, "stWarm",
  actors=[A("milo", 1.5, -3, yaw=None, face="bigHappy", talk=True, clips=[CA("runLeaning", -10)], to=[1.5, -14]),
          A("baker", -5.5, -10, yaw=40, face="bigHappy", clips=[CW("wave", 302)])],
  crowds=[crowd([-8, -52, -4.5, -16], 12, "fire", 55, "cheer", 0.45, 53, 0.1)],
  camera=track([0.5, 4.4, -4], [5.8, 5.0, 7], [0, 0, -10]),
  vfx=[house(lit=ALLWIN, bright=2.4), props(*(stall(-6.6, -16, "#c8382c") + bread(-4.2, 3.6, -8.8)))],
  sfx=[{"type": "whoosh_short", "at": 0}])
S("72_sister_lamppost", 304, "waWarm",
  actors=[A("sister", 2.5, -10, yaw=-15, face="nervous", look=[-0.03, 0.02]),
          A("milo", -3.5, -5.5, yaw=35, face="blank", faces=[(308, "bigHappy")], talk=True)],
  crowds=[crowd([-8, -52, -5, -16], 12, "water", 55, "cheer", 0.35, 55, 0.1)],
  camera=med(-0.5, -8, side=4.6, dist=13, ty=4.2),
  vfx=[props(*lamp_post(4.2, -11, on=True)), props(*(barrel(-7, -14) + barrel(8, -18)))],
  sfx=[{"type": "transition", "at": 0}, {"type": "pop_soft_in", "word": 308}])
S("73_hugging_crying", 309, "waWarm",
  actors=[A("sister", 2.2, -9.5, yaw=-20, face="nervous", faces=[(312, "worried")], look=[-0.04, 0.03],
           clips=[CW("castUpBoth", 309)])],
  camera=close(2.2, -9.5, side=-2.4, dist=8.4),
  vfx=[props(*lamp_post(4.0, -10.8, on=True)), FLAME((4.0, 7.5, -10.8), 0.9)],
  sfx=[{"type": "pop_soft", "word": 312}])
S("74_lit_way_home", 313, "waWarm",
  actors=[A("sister", 1.8, -9, yaw=-30, face="worried", faces=[(317, "bigHappy")], clips=[CW("castUpBoth", 317)]),
          A("milo", -1.2, -7.5, yaw=35, face="bigHappy", talk=True, clips=[CW("castUpBoth", 317)]),
          A("mom", -4.5, -9.5, yaw=40, face="bigHappy")],
  crowds=[crowd([-8, -48, -5.5, -16], 12, "water", 55, "cheer", 0.35, 57, 0.2),
          crowd([8, -48, 12.5, -16], 10, "fire", -55, "cheer", 0.35, 59, 0.2)],
  camera=wide(0, -9, dist=22, h=7.5, ty=4.5),
  vfx=[props(*lamp_post(4.2, -11, on=True)), EMBERS((0, 10, -16), 220, 0.15, 1.4)],
  sfx=[{"type": "crowd_cheer", "dur": "shot", "gain": -14}, {"type": "bell_pop", "word": 317}])

# ---------------------------------------------------------------- reframe + warm night coda
S("75_understood", 321, "stWarm",
  actors=[A("milo", -1.8, -5.5, yaw=28, face="blank", faces=[(325, "bigHappy")], talk=True,
           look=[0.05, -0.04], clips=[CW("pointUp", 325)])],
  crowds=NIGHT_CROWD(47, "calm", 0.35), camera=close(-1.8, -5.5, whip=6),
  vfx=[house(lit=ALLWIN, bright=2.4), props(*(barrel(-6.5, -12) + barrel(5, -14)))],
  sfx=[{"type": "whoosh_quick", "at": 0}, {"type": "riser", "at": 0, "lead": 1.84}])
S("76_never_haunted", 326, "stWarm",
  actors=[A("milo", -2.5, -5.5, yaw=38, face="neutralTalk", faces=[(330, "smug")], talk=True, look=[0.05, -0.04])],
  crowds=NIGHT_CROWD(49, "calm", 0.35), camera=med(-2.5, -5.5, side=-4.0, dist=12.5, ty=4.2),
  vfx=[house(lit=ALLWIN, bright=2.4)],
  sfx=[{"type": "pop_soft", "word": 330}])
S("77_keeping_promise", 331, "stWarm",
  actors=[A("milo", -3.5, -6, yaw=55, face="dotSmile", talk=True, look=[0.05, -0.05])],
  camera=HOUSE_CAM(0.1),
  vfx=[house(lit=ALLWIN, bright=2.5), EMBERS((2, 12, -20), 200, 0.15, 1.4)],
  sfx=[{"type": "bell_pop", "word": 335}])
S("78_expected_home2", 336, "stWarm",
  actors=[A("milo", -2, -5.5, yaw=35, face="neutralTalk", talk=True, look=[0.05, -0.04]),
          A("sister", -5, -7.5, yaw=40, face="happyArcs")],
  crowds=NIGHT_CROWD(51, "calm", 0.35), camera=med(-2.5, -6, side=4.4, dist=12.5, ty=4.2),
  vfx=[house(lit=ALLWIN, bright=2.4)],
  sfx=[{"type": "pop_soft_in", "word": 339}])
S("79_left_lights_on", 342, "stWarm",
  actors=[A("milo", -3.5, -6, yaw=55, face="dotSmile", talk=True, look=[0.05, -0.05])],
  camera=cam([6, 8.5, -24], [-5, 5.8, 3], push=0.1),
  vfx=[house(lit=ALLWIN, bright=2.5)],
  sfx=[{"type": "click", "word": 344}])
S("80_ten_years", 346, "stWarm",
  actors=[A("milo", -4, -5, yaw=50, face="neutralTalk", talk=True, look=[0.05, -0.05]),
          A("grandma", -6.8, -8, yaw=45, face="dotSmile")],
  crowds=NIGHT_CROWD(53, "calm", 0.3), camera=HOUSE_WIDE(0.1),
  vfx=[house(lit=ALLWIN, bright=2.3), STEAM([16, 22, -33], n=8, size=6, color="#c9a898", op=0.3, rise=7)],
  sfx=[{"type": "clock_tick", "at": 0, "gain": -6}])
S("81_waited_for_us", 353, "stWarm",
  actors=[A("milo", -1.8, -5.5, yaw=30, face="dotSmile", faces=[(357, "bigHappy")], talk=True, look=[0.05, -0.04]),
          A("sister", 1.8, -7, yaw=-25, face="bigHappy"), A("mom", -5, -7.5, yaw=40, face="happyArcs")],
  crowds=NIGHT_CROWD(55, "calm", 0.35), camera=med(-1.5, -6, side=-4.2, dist=12.5, ty=4.2),
  vfx=[house(lit=ALLWIN, bright=2.5)],
  sfx=[{"type": "pop_b", "word": 357}])
S("82_every_night_waves", 359, "stWarm",
  actors=[A("milo", -4, -5, yaw=50, face="neutralTalk", talk=True, look=[0.05, -0.05], clips=[CW("wave", 366)]),
          A("sister", -6.5, -7.5, yaw=45, face="happyArcs", clips=[CW("wave", 366)]),
          A("baker", -1, -9, yaw=40, face="happyArcs", clips=[CW("wave", 366)]),
          A("guard", 2.5, -11, yaw=35, face="dotSmile", clips=[CW("wave", 366)], prop="spear")],
  crowds=NIGHT_CROWD(57, "cheer", 0.35), camera=HOUSE_WIDE(0.1),
  vfx=[house(lit=ALLWIN, bright=2.4), EMBERS((2, 12, -20), 240, 0.15, 1.5)],
  sfx=[{"type": "transition", "at": 0}, {"type": "crowd_cheer", "dur": "shot", "gain": -16}])
S("83_waves_at_house", 366, "stWarm",
  actors=[A("milo", -2.5, -5.5, yaw=40, face="bigHappy", talk=True, look=[0.05, -0.05], clips=[CW("wave", 366)]),
          A("mom", -5.5, -7.5, yaw=45, face="happyArcs", clips=[CW("wave", 366)]),
          A("dad", 0.5, -8.5, yaw=35, face="happyArcs", clips=[CW("wave", 366)])],
  crowds=NIGHT_CROWD(59, "cheer", 0.3), camera=med(-2.5, -6.5, side=4.6, dist=13, ty=4.4),
  vfx=[house(lit=ALLWIN, bright=2.4)],
  sfx=[{"type": "pop_soft_in", "word": 366}])
S("84_porch_light_coda", 370, "stWarm",
  actors=[A("milo", -3.5, -6, yaw=55, face="dotSmile", talk=True, look=[0.05, -0.04])],
  camera=cam([5.5, 6.5, -24], [-5, 5.0, 3], push=0.08),
  vfx=[house(lit=("porch",), bright=2.4), FLAME((5.8, 4.6, -25.2), 1.0)],
  sfx=[{"type": "click", "word": 370}])
S("85_kitchen_coda", 372, "stWarm",
  actors=[A("milo", -3.5, -6, yaw=55, face="dotSmile", talk=True, look=[0.05, -0.04])],
  camera=cam([6, 8, -24], [-4.5, 5.8, 3], push=0.08),
  vfx=[house(lit=("porch", "kitchen"), bright=2.4)],
  sfx=[{"type": "pop_soft", "word": 372}])
S("86_stairs_coda", 373, "stWarm",
  actors=[A("milo", -3.5, -6, yaw=55, face="bigHappy", talk=True, look=[0.05, -0.05])],
  camera=cam([6.5, 10, -24], [-4, 6.6, 3], push=0.08),
  vfx=[house(lit=ALLWIN, bright=2.4)],
  sfx=[{"type": "pop_b", "word": 373}])
S("87_top_blinks_coda", 374, "stWarm",
  actors=[A("milo", -3.5, -6, yaw=55, face="neutralTalk", talk=True, look=[0.05, -0.05])],
  camera=cam([7, 11, -24], [-4.5, 6.8, 3], push=0.07),
  vfx=[house(lit=ALLWIN, bright=2.4)],
  sfx=[{"type": "pop_c", "word": 378}])
S("88_blink_one3", 380, "stWarm",
  actors=[A("milo", -3.5, -6, yaw=55, face="blank", talk=True, look=[0.05, -0.05])],
  camera=cam([7, 11.5, -24], [-4.5, 7.2, 2], push=0.05),
  vfx=[house(lit=tuple(w for w in ALLWIN if w != "top"), bright=2.4)],
  sfx=[{"type": "click", "word": 380}])
S("89_blink_two3", 381, "stWarm",
  actors=[A("milo", -3.5, -6, yaw=55, face="dotSmile", talk=True, look=[0.05, -0.05])],
  camera=cam([6, 11, -24], [-5.5, 6.6, 3.5], push=0.05),
  vfx=[house(lit=ALLWIN, bright=2.7)],
  sfx=[{"type": "bell_pop", "word": 381}])
S("90_they_call_me", 382, "stWarm",
  actors=[A("milo", -1.8, -5.5, yaw=28, face="neutralTalk", talk=True),
          A("sister", 1.8, -7, yaw=-25, face="happyArcs")],
  crowds=NIGHT_CROWD(61, "calm", 0.35), camera=med(-1.5, -6, side=-4.0, dist=12.5, ty=4.2),
  vfx=[house(lit=ALLWIN, bright=2.4)],
  sfx=[{"type": "pop_soft", "word": 384}])
S("91_nightlight_boy2", 386, "stWarm",
  actors=[A("milo", -1.5, -5.5, yaw=25, face="smug", talk=True, look=[0.04, -0.03])],
  camera=close(-1.5, -5.5, side=2.2, dist=8.2),
  vfx=[house(lit=ALLWIN, bright=2.4), props(*(barrel(-6.5, -12) + barrel(5, -14)))],
  sfx=[{"type": "pop_soft_in", "word": 386}])
S("92_wave_back_first", 388, "stWarm",
  actors=[A("milo", -2, -5.5, yaw=35, face="bigHappy", talk=True, look=[0.05, -0.05], clips=[CW("wave", 391)]),
          A("sister", 1.5, -7.5, yaw=-20, face="laugh", clips=[CW("wave", 392)]),
          A("mom", -5.5, -8, yaw=42, face="happyArcs", clips=[CW("wave", 392)])],
  crowds=NIGHT_CROWD(63, "cheer", 0.3), camera=med(-2, -6, side=4.4, dist=12.5, ty=4.3),
  vfx=[house(lit=ALLWIN, bright=2.6), EMBERS((2, 12, -20), 240, 0.15, 1.5)],
  sfx=[{"type": "bell_pop", "word": 391}, {"type": "crowd_cheer", "dur": "shot", "gain": -16}])

# ---------------------------------------------------------------- second-face pass
PAIR = {"neutralTalk": "eyesClosedTalk", "bigHappy": "laugh", "laugh": "bigHappy", "worried": "nervous",
        "nervous": "worried", "blank": "worried", "deadpan": "blank", "smug": "happyArcs", "dotSmile": "happyArcs",
        "happyArcs": "dotSmile", "angryTalk": "angryFrown", "angryFrown": "angryTalk", "hollowShock": "blank",
        "scream": "hollowShock", "grittedAngry": "angryTalk", "disgust": "deadpan", "eyesClosedTalk": "neutralTalk"}
for i, s in enumerate(shots):
    end = shots[i + 1]["cue"] if i + 1 < len(shots) else len(W)
    span = end - s["cue"]
    if span < 5: continue
    mid = s["cue"] + max(2, round(span * 0.6))
    if mid >= end: continue
    for a in s["actors"]:
        if len(a["faces"]) == 1 and a["faces"][0]["v"] in PAIR:
            a["faces"].append({"word": mid, "v": PAIR[a["faces"][0]["v"]]})

story = {"audio": "audio/house-lights.wav", "names": ["Milo", "Nightlight", "Boy"],
         "sfx": [], "endHoldFrames": 32, "shots": shots}
out = os.path.join(HERE, "story.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(story, f, indent=1)
print(f"wrote {out}: {len(shots)} shots, cues {shots[0]['cue']}..{shots[-1]['cue']}")
back = json.load(open(out, encoding="utf-8"))
assert len(back["shots"]) == len(shots) and back["shots"][10]["id"] == "11_stairs_light"
print("verified on disk:", len(back["shots"]), "shots")
