"""Writes story.json for 'Don't Sing In The Rain' (sing-in-rain).
usage: .venv/bin/python projects/sing-in-rain/make_story.py   (run from the studio folder)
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

# ---------------------------------------------------------------- shots: premise + rule (day)
S("01_aerial", 0, "aerial", camera=cam([0, 0, -260], [38, 148, 128], push=0.12, fov=50),
  sfx=[{"type": "transition", "at": 0}])
S("02_never_sing", 3, "street",
  actors=[A("nico", -1, -6, yaw=10, face="angryTalk", talk=True, clips=[CW("pointUp", 6)])],
  crowds=TOWN(1, "calm", 0.4), camera=med(-1, -6), vfx=[STREET_PROPS()],
  sfx=[{"type": "click", "word": 6}])
S("03_one_song", 10, "street",
  actors=[A("nico", -2, -6, yaw=15, face="neutralTalk", talk=True)],
  crowds=TOWN(3, "calm", 0.4), camera=wide(-2, -6, dist=22, h=7.5, ty=4.5), vfx=[STREET_PROPS(), RAIN(900, (0, 14, -20), 0.35)],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -14}])
S("04_cloud_parks", 20, "plaza",
  actors=[A("nico", 0, -4, yaw=5, face="neutralTalk", faces=[(21, "blank")], talk=True, look=[0, -0.05])],
  crowds=[crowd([-14, -24, 14, -12], 16, "water", 0, "calm", 0.3, 21)],
  camera=med(0, -4, dist=12.5, ty=4.1), vfx=[CLOUD(0, -4, appear=2), props(*(barrel(-7, -14) + barrel(8, -16)))],
  sfx=[{"type": "bell_pop", "at": 2}, {"type": "rain_light", "dur": "shot", "gain": -12}])
S("05_rains_on_you", 25, "street",
  actors=[A("nico", -1, -6, yaw=5, face="worried", talk=True, look=[0, -0.05])],
  crowds=TOWN(5, "calm", 0.45), camera=close(-1, -6, dist=8.6, ty=4.5), vfx=[CLOUD(-1, -6), STREET_PROPS()],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -11}, {"type": "drip", "word": 27}])
S("06_only_you", 30, "waterSt",
  actors=[A("nico", 1, -5, yaw=0, face="deadpan", talk=True), A("sister", 5.5, -7, yaw=-30, face="happyArcs")],
  crowds=SIDES(7, "calm", 0.55), camera=med(1, -5, side=-3.2, dist=12.5, ty=4.1),
  vfx=[CLOUD(1, -5), props(*(barrel(-7, -14) + barrel(9, -18)))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -12}])
S("07_rule_sign", 35, "plaza",
  actors=[A("guard", -3, -4, yaw=25, face="angryTalk", clips=[CW("pointUp", 36)], prop="spear"),
          A("nico", 2.5, -3, yaw=-25, face="neutralTalk", talk=True)],
  crowds=[crowd([-14, -24, 14, -12], 18, "fire", 0, "calm", 0.25, 23)],
  camera=wide(-1, -4), vfx=[props(*(barrel(-7, -14) + barrel(8, -16)))],
  sfx=[{"type": "bell_pop", "word": 36}])
S("08_baker_bread", 40, "street",
  actors=[A("baker", -4, -10, yaw=20, face="worried", clips=[CW("presentPlate", 42)]),
          A("nico", 3, -6, yaw=-30, face="neutralTalk", talk=True)],
  crowds=TOWN(9, "calm", 0.4), camera=med(-4, -10, dist=12.5, ty=4.1),
  vfx=[CLOUD(-4, -10, follow=0), props(*(stall(-5, -14, "#c8382c") + bread(-3.1, 3.4, -8.6)))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -12}, {"type": "pop_soft_in", "word": 42}])
S("09_wet_bread", 45, "street",
  actors=[A("baker", -3, -8, yaw=15, face="disgust", look=[0, 0.05])],
  camera=close(-3, -8, side=-1.6, dist=8.4, ty=4.4),
  vfx=[CLOUD(-3, -8), props(*(bread(-2.1, 3.2, -6.6) + stall(-6, -13, "#c8382c")))],
  sfx=[{"type": "drip", "at": 4}, {"type": "rain_light", "dur": "shot", "gain": -12}])
S("10_guard_boots", 49, "waterSt",
  actors=[A("guard", 2, -4, yaw=None, face="worried", clips=[CA("walk", -10)], to=[2, -16]),
          A("nico", -4.5, -6, yaw=35, face="neutralTalk", talk=True)],
  crowds=[crowd([-8, -60, -3.5, -10], 16, "water", 60, "calm", 0.5, 11), crowd([9.5, -60, 14, -10], 14, "fire", -60, "calm", 0.5, 13)],
  camera=track([0, 4.1, -5], [5.5, 4.6, 7.5], [0, 0, -11]),
  vfx=[CLOUD(2, -4, follow=0, lag=7), props(*(barrel(-7, -16) + barrel(9, -24)))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -12}, {"type": "splash", "word": 52}])
S("11_strange_part", 56, "street",
  actors=[A("nico", -1, -6, yaw=10, face="smug", talk=True, look=[0.04, 0])],
  crowds=TOWN(13, "calm", 0.4), camera=close(-1, -6, whip=7), vfx=[STREET_PROPS()],
  sfx=[{"type": "whoosh_air", "at": 0}])
S("12_cloud_hums", 62, "plaza",
  actors=[A("nico", 0, -4, yaw=0, face="happyArcs", talk=True, look=[0, -0.05])],
  crowds=[crowd([-14, -24, 14, -12], 14, "water", 0, "calm", 0.3, 25)],
  camera=med(0, -4, dist=12.5, ty=4.1), vfx=[CLOUD(0, -4, rain=0.5, dark=0.35), props(*(barrel(-7, -14) + barrel(8, -16)))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -14}])
S("13_soft", 70, "street",
  actors=[A("nico", 0, -6, yaw=0, face="eyesClosedTalk", talk=True)],
  camera=close(0, -6), vfx=[CLOUD(0, -6, rain=0.5, dark=0.35), STREET_PROPS()],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -14}])
S("14_slow", 71, "plaza",
  actors=[A("nico", 0, -4, yaw=0, face="happyArcs", talk=True)],
  camera=close(0, -4, side=-1.6), vfx=[CLOUD(0, -4, rain=0.5, dark=0.35)],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -14}])
S("15_on_key", 72, "kitchen",
  actors=[A("nico", -3, -4, yaw=20, face="dotSmile", talk=True)],
  camera=close(-3, -4, side=2.2, dist=8.2),
  setParams={"chairs": [], "table": {"x": -3, "z": -8.5, "length": 5, "width": 2, "height": 1.6}})

# ---------------------------------------------------------------- narrator trait + grandpa
S("16_my_name", 75, "street",
  actors=[A("nico", -1, -6, yaw=10, face="neutralTalk", talk=True, clips=[CW("handUpQuick", 78)])],
  crowds=TOWN(15, "calm", 0.4), camera=med(-1, -6), vfx=[STREET_PROPS()],
  sfx=[{"type": "pop_soft", "word": 78}])
S("17_tunes_leak", 86, "waterSt",
  actors=[A("nico", 0, -5, yaw=5, face="neutralTalk", faces=[(88, "smug")], talk=True, clips=[CW("shrugOut", 87)])],
  crowds=SIDES(17, "calm", 0.5), camera=close(0, -5), vfx=[props(*(barrel(-7, -14) + barrel(9, -20)))])
S("18_hum_shoes", 91, "kitchen",
  actors=[A("nico", -3.5, -4, yaw=20, face="happyArcs", talk=True, look=[0, 0.05]),
          A("sister", 1.5, -7, yaw=-40, face="deadpan")],
  camera=cam([-2.5, 3.6, -5], [6.5, 4.2, 3.5], push=0.18, fov=40),
  setParams={"chairs": [], "table": {"x": -3.2, "z": -8.8, "length": 5.5, "width": 2.2, "height": 1.5}},
  sfx=[{"type": "pop_b", "word": 92}])
S("19_hum_chew", 98, "kitchen",
  actors=[A("nico", -3, -4.5, yaw=15, face="bigHappy", talk=True)],
  camera=close(-3, -4.5, side=2.2, dist=8.2),
  setParams={"chairs": [], "table": {"x": -3, "z": -7.6, "length": 5, "width": 2.4, "height": 1.7}},
  vfx=[props(dict(shape="cyl", pos=[-2.2, 1.95, -6.4], size=[0.85, 0.5], color="#31556e"))],
  sfx=[{"type": "pop_c", "word": 99}])
S("20_hum_sleep", 103, "kitchen", lookOverrides=KITCH_NIGHT_OV,
  actors=[A("nico", -4, -4, yaw=25, face="eyesClosedTalk", talk=True),
          A("sister", 0.5, -6.5, yaw=-45, face="deadpan", faces=[(107, "worried")])],
  camera=cam([-2.8, 4.0, -5], [6.8, 4.5, 3.2], push=0.16, fov=40),
  setParams={"chairs": [], "table": None},
  vfx=[props(dict(shape="box", pos=[-5.5, 1.0, -7.5], size=[4.5, 1.2, 7], color="#7a5a3c"),
             dict(shape="box", pos=[-5.5, 1.75, -9.8], size=[3.6, 0.5, 1.8], color="#f2ead8"),
             dict(shape="box", pos=[-5.5, 1.7, -5.8], size=[4.3, 0.35, 3.6], color="#31556e"))])
S("21_puddle_boy_wide", 109, "fireCourt",
  actors=[A("nico", 0, -5, yaw=0, face="neutralTalk", talk=True)],
  crowds=[crowd([-20, -18, -8, -4], 18, "fire", 40, "cheer", 0.15, 31, 0.2),
          crowd([8, -18, 20, -4], 18, "water", -40, "cheer", 0.15, 35, 0.2)],
  camera=wide(0, -5, dist=23, h=7.5, ty=4.5))
S("22_puddle_boy", 115, "fireCourt",
  actors=[A("nico", 0, -5, yaw=0, face="worried", talk=True, look=[-0.04, 0])],
  crowds=[crowd([-16, -16, -7, -6], 12, "fire", 40, "cheer", 0.1, 37, 0.3),
          crowd([7, -16, 16, -6], 12, "water", -40, "cheer", 0.1, 39, 0.3)],
  camera=close(0, -5, side=-1.6), sfx=[{"type": "pop_soft_in", "word": 115}])
S("23_grandpa_says", 117, "kitchen",
  actors=[A("grandpa", -5, -4, yaw=35, face="dotSmile"),
          A("nico", -1.5, -6.5, yaw=-40, face="neutralTalk", talk=True)],
  camera=cam([-3.4, 4.2, -5], [7.5, 4.6, 3.5], push=0.18, fov=40),
  setParams={"chairs": [], "table": {"x": -3.2, "z": -8.8, "length": 5.5, "width": 2.2, "height": 1.5}})
S("24_bird_cage", 121, "kitchen",
  actors=[A("grandpa", -4, -3.5, yaw=25, face="dotSmile", talk=True, clips=[CW("pointUp", 128)]),
          A("nico", 0.5, -6, yaw=-50, face="blank")],
  camera=close(-4, -3.5, side=2.4, dist=8.4),
  setParams={"chairs": [], "table": {"x": -3.2, "z": -8.8, "length": 5.5, "width": 2.2, "height": 1.5}},
  sfx=[{"type": "bell_pop", "word": 128}])
S("25_let_it_out", 132, "kitchen",
  actors=[A("grandpa", -4.5, -4, yaw=30, face="bigHappy", talk=True, clips=[CW("castUpBoth", 132)]),
          A("nico", -1, -6.2, yaw=-35, face="blank", faces=[(134, "dotSmile")])],
  camera=cam([-2.8, 4.4, -5], [6.8, 4.8, 3.2], push=0.16, fov=40),
  setParams={"chairs": [], "table": {"x": -3, "z": -9, "length": 6, "width": 2.2, "height": 1.4}},
  sfx=[{"type": "pop_soft", "word": 132}])
S("26_rain_part", 136, "street",
  actors=[A("nico", -1, -6, yaw=10, face="deadpan", talk=True)],
  crowds=TOWN(19, "calm", 0.4), camera=close(-1, -6, whip=-7), vfx=[STREET_PROPS(), RAIN(700, (0, 14, -20), 0.3)],
  sfx=[{"type": "whoosh_short", "at": 0}])

# ---------------------------------------------------------------- storm turn
S("27_storm", 142, "streetRain",
  actors=[A("nico", 0, -8, yaw=10, face="worried", talk=True, look=[0, -0.05])],
  crowds=TOWN(21, "panic", 0.6), camera=cam([0, 6.5, -14], [6, 2.2, 12], push=0.16),
  vfx=[RAIN(3200), STEAM([-8, 16, -34], n=12, size=10, color="#5a606c", op=0.5, rise=6)],
  sfx=[{"type": "riser_fear", "at": 0, "lead": 7.15}, {"type": "thunder", "word": 145},
       {"type": "rain_heavy", "dur": "shot", "gain": -10}])
S("28_century", 145, "plazaRain",
  actors=[A("nico", 0, -4, yaw=0, face="hollowShock", talk=True, look=[0, -0.05])],
  crowds=[crowd([-14, -24, 14, -12], 16, "water", 0, "panic", 0.6, 27)],
  camera=med(0, -4), vfx=[RAIN(3000, (0, 14, -14))],
  sfx=[{"type": "rain_heavy", "dur": "shot", "gain": -10}])
S("29_roofs", 149, "streetRain",
  actors=[A("nico", -2, -10, yaw=15, face="worried", talk=True)],
  crowds=TOWN(23, "panic", 0.55), camera=wide(-2, -10, h=11, ty=7),
  vfx=[RAIN(3400), STEAM([0, 18, -40], n=10, size=11, color="#5a606c", op=0.45, rise=6)],
  sfx=[{"type": "rain_heavy", "dur": "shot", "gain": -9}])
S("30_favorite_song", 153, "streetRain",
  actors=[A("nico", -1, -6, yaw=10, face="happyArcs", faces=[(156, "bigHappy")], talk=True)],
  crowds=SIDES(25, "worried", 0.5), camera=med(-1, -6), vfx=[RAIN(3000)],
  sfx=[{"type": "rain_heavy", "dur": "shot", "gain": -10}, {"type": "pop_soft_in", "word": 156}])
S("31_lips_pressed", 162, "streetRain",
  actors=[A("nico", 0, -6, yaw=0, face="grittedAngry", talk=True)],
  camera=close(0, -6), vfx=[RAIN(2400, (0, 13, -14))],
  sfx=[{"type": "rain_heavy", "dur": "shot", "gain": -11}])
S("32_held_breath", 167, "plazaRain",
  actors=[A("nico", 0, -4, yaw=0, face="nervous", talk=True)],
  crowds=[crowd([-14, -24, 14, -12], 12, "fire", 0, "worried", 0.4, 29)],
  camera=close(0, -4, side=-1.6), vfx=[RAIN(2400, (0, 13, -12))],
  sfx=[{"type": "rain_heavy", "dur": "shot", "gain": -11}])
S("33_counting", 171, "streetRain",
  actors=[A("nico", -1, -6, yaw=10, face="worried", talk=True, clips=[CW("handUpQuick", 172)])],
  crowds=SIDES(27, "worried", 0.45), camera=med(-1, -6, side=-3.2), vfx=[RAIN(2800)],
  sfx=[{"type": "clock_tick", "at": 0, "gain": -6}, {"type": "rain_heavy", "dur": "shot", "gain": -11}])
S("34_note_escapes", 177, "streetRain",
  actors=[A("nico", 0, -6, yaw=0, face="blank", faces=[(179, "scream")], talk=True, look=[0, -0.05])],
  camera=close(0, -6), vfx=[RAIN(2400, (0, 13, -14))],
  sfx=[{"type": "pop_b", "word": 179}, {"type": "rain_heavy", "dur": "shot", "gain": -11}])
S("35_one_note", 183, "streetRain",
  actors=[A("nico", -1, -6, yaw=5, face="hollowShock", talk=True, look=[0, -0.05])],
  crowds=SIDES(29, "stunned", 0.2), camera=med(-1, -6, dist=12.5, ty=4.1),
  vfx=[RAIN(2200), CLOUD(-1, -6, appear=0, dark=0.7)],
  sfx=[{"type": "bell_pop", "at": 0}, {"type": "rain_heavy", "dur": "shot", "gain": -12}])
S("36_that_was_all", 185, "plazaRain",
  actors=[A("nico", 0, -4, yaw=0, face="deadpan", talk=True)],
  camera=close(0, -4, side=-1.6, dist=8.6, ty=4.5), vfx=[RAIN(2000, (0, 13, -12)), CLOUD(0, -4, dark=0.7)],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -11}])
S("37_cloud_waiting", 188, "streetRain",
  actors=[A("nico", -1, -7, yaw=10, face="blank", faces=[(192, "worried")], talk=True, look=[0, -0.05])],
  crowds=TOWN(31, "stunned", 0.15), camera=wide(-1, -7),
  vfx=[RAIN(1800, (0, 14, -20), 0.4), CLOUD(-1, -7, dark=0.65, size=3.8)],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -11}, {"type": "transition", "at": 0}])
S("38_small_grey_polite", 197, "street",
  actors=[A("nico", -1, -6, yaw=5, face="blank", faces=[(201, "worried"), (203, "dotSmile")], talk=True, look=[0, -0.05])],
  crowds=TOWN(33, "calm", 0.35), camera=med(-1, -6, dist=12.5, ty=4.1),
  vfx=[CLOUD(-1, -6, dark=0.45), STREET_PROPS()],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -11}, {"type": "pop_soft", "word": 203}])

# ---------------------------------------------------------------- cloud life: soup, umbrella, run, window
S("39_rained_soup", 205, "kitchen",
  actors=[A("nico", -3.5, -4.5, yaw=25, face="worried", talk=True, look=[0, 0.05]),
          A("sister", 1, -6.5, yaw=-45, face="blank", faces=[(210, "laugh")])],
  camera=cam([-2.6, 4.2, -5], [7, 4.6, 3.5], push=0.18, fov=40),
  setParams={"chairs": [], "table": {"x": -3.2, "z": -8, "length": 5.5, "width": 2.4, "height": 1.6}},
  vfx=[CLOUD(-3.5, -4.5, y=7.4), props(dict(shape="cyl", pos=[-2.6, 1.85, -6.6], size=[0.9, 0.5], color="#b04a30"))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -13}, {"type": "drip", "word": 209}])
S("40_in_my_soup", 210, "kitchen",
  actors=[A("nico", -3, -4.5, yaw=15, face="disgust", talk=True, look=[0, 0.05])],
  camera=close(-3, -4.5, side=2.2, dist=8.4, ty=4.4),
  setParams={"chairs": [], "table": {"x": -3, "z": -7.4, "length": 5, "width": 2.4, "height": 1.7}},
  vfx=[CLOUD(-3, -4.5, y=7.4), props(dict(shape="cyl", pos=[-2.3, 1.95, -6.2], size=[0.95, 0.5], color="#b04a30"))],
  sfx=[{"type": "splash", "word": 212}, {"type": "rain_light", "dur": "shot", "gain": -13}])
S("41_left_shoe", 214, "street",
  actors=[A("nico", 0, -5, yaw=0, face="worried", talk=True, look=[0, 0.05])],
  crowds=SIDES(35, "calm", 0.5), camera=cam([0, 2.6, -5], [4.5, 2.2, 6.5], push=0.15),
  vfx=[CLOUD(0, -5), props(*(barrel(-7, -14) + barrel(8, -16)))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -11}, {"type": "drip", "word": 216}])
S("42_only_left", 218, "waterSt",
  actors=[A("nico", -1, -5, yaw=5, face="deadpan", talk=True), A("sister", 3.5, -6.5, yaw=-30, face="laugh")],
  crowds=SIDES(37, "calm", 0.5), camera=med(-1, -5, dist=12.5, ty=4.1),
  vfx=[CLOUD(-1, -5), props(*(barrel(-7, -14) + barrel(9, -18)))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -11}, {"type": "pop_c", "word": 220}])
S("43_umbrella", 222, "street",
  actors=[A("nico", -1, -6, yaw=10, face="neutralTalk", faces=[(224, "smug")], talk=True, clips=[CW("handUpQuick", 224)])],
  crowds=TOWN(39, "calm", 0.4), camera=med(-1, -6, dist=12.5, ty=4.1),
  vfx=[CLOUD(-1, -6), props(*(umbrella(-1, -6) + stall(7.5, -20, "#2f8f83")))],
  sfx=[{"type": "pop_soft_in", "word": 224}, {"type": "rain_light", "dur": "shot", "gain": -11}])
S("44_sideways", 226, "street",
  actors=[A("nico", 0, -5, yaw=0, face="blank", faces=[(229, "disgust")], talk=True)],
  camera=close(0, -5, side=-1.6, dist=8.8, ty=4.5),
  vfx=[CLOUD(0, -5, rain=1.6), props(*umbrella(0, -5))],
  sfx=[{"type": "splash", "word": 229}, {"type": "rain_light", "dur": "shot", "gain": -10}])
S("45_running", 232, "street",
  actors=[A("nico", 2, -2, yaw=None, face="nervous", talk=True, clips=[CA("runLeaning", -10)], to=[2, -20])],
  crowds=[crowd([-8, -64, -3.5, -10], 18, "water", 60, "calm", 0.3, 41), crowd([9, -64, 13.5, -10], 16, "fire", -60, "calm", 0.3, 43)],
  camera=track([2, 4.1, -2], [6.4, 4.7, 10.5], [0, 0, -18]),
  vfx=[CLOUD(2, -2, lag=8, rain=1.4), STREET_PROPS()],
  sfx=[{"type": "whoosh_quick", "at": 0}, {"type": "rain_light", "dur": "shot", "gain": -10}])
S("46_staying_inside", 240, "kitchen",
  actors=[A("nico", -3.5, -4, yaw=20, face="smug", faces=[(243, "neutralTalk")], talk=True),
          A("sister", 1.5, -7, yaw=-40, face="happyArcs")],
  camera=cam([-2.5, 4.2, -5], [6.8, 4.6, 3.5], push=0.18, fov=40),
  setParams={"chairs": [], "table": {"x": -3.2, "z": -8.8, "length": 5.5, "width": 2.2, "height": 1.5}},
  vfx=[props(dict(shape="cyl", pos=[-2.6, 1.8, -7.6], size=[0.8, 0.45], color="#b04a30"))])
S("47_cloud_window", 246, "kitchen",
  actors=[A("nico", -2, -5, yaw=-55, face="blank", faces=[(251, "worried")], talk=True, look=[-0.05, -0.03]),
          A("sister", 2, -7, yaw=-50, face="blank")],
  camera=cam([-4, 4.4, -5.5], [7.5, 4.8, 4], push=0.16, fov=40),
  setParams={"chairs": [], "table": {"x": -3.2, "z": -9, "length": 5.5, "width": 2.2, "height": 1.4}},
  vfx=[CLOUD(-11.5, -6, follow=None, y=6.8, dark=0.5)],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -13}, {"type": "drip", "word": 251}])

# ---------------------------------------------------------------- heat
S("48_day_three_heat", 254, "courtHot",
  actors=[A("nico", -2, -8, yaw=20, face="worried", talk=True)],
  crowds=[crowd([-20, -18, -10, -6], 12, "water", 40, "worried", 0.15, 45),
          crowd([10, -18, 20, -6], 12, "fire", -40, "worried", 0.15, 47)],
  camera=wide(-0.5, -9, dist=24, h=8, ty=4.5, side=5), vfx=[CLOUD(-2, -8), props(*fountain(3.5, -13))],
  sfx=[{"type": "transition", "at": 0}, {"type": "rain_light", "dur": "shot", "gain": -13}])
S("49_rain_stopped", 260, "streetHot",
  actors=[A("nico", -1, -6, yaw=10, face="blank", talk=True, look=[0, -0.05])],
  crowds=TOWN(41, "worried", 0.35), camera=med(-1, -6, dist=12.5, ty=4.1),
  vfx=[CLOUD(-1, -6), STREET_PROPS()],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -12}])
S("50_fountain_dry", 264, "courtHot",
  actors=[A("nico", -4.5, -7, yaw=35, face="worried", talk=True)],
  camera=med(-1, -9, side=3.5, dist=12, ty=3.6),
  vfx=[CLOUD(-4.5, -7), props(*fountain(1.5, -12))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -14}])
S("51_gardens_brown", 268, "waterHot",
  actors=[A("nico", 3.5, -5, yaw=-20, face="worried", talk=True)],
  crowds=SIDES(43, "worried", 0.3), camera=wide(0, -8, side=-7),
  vfx=[CLOUD(3.5, -5), props(*(garden(-4, -14, "#8a6a38") + garden(6, -20, "#7a5c30")))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -14}])
S("52_flowers_fainted", 274, "streetHot",
  actors=[A("baker", -3.5, -8, yaw=20, face="worried", look=[0, 0.05]),
          A("nico", 3, -5.5, yaw=-30, face="neutralTalk", talk=True)],
  crowds=TOWN(43, "worried", 0.3), camera=med(-3.5, -8),
  vfx=[CLOUD(3, -5.5, follow=1), props(*(pots(-5.5, -11, "#9a7a40") + stall(-6, -16, "#c8382c")))],
  sfx=[{"type": "pop_soft", "word": 277}, {"type": "rain_light", "dur": "shot", "gain": -14}])
S("53_buckets", 281, "streetHot",
  actors=[A("guard", -3, -8, yaw=20, face="worried", clips=[CA("walk", -10)], to=[-3, -18]),
          A("sister", 4, -6, yaw=-25, face="worried")],
  crowds=TOWN(45, "worried", 0.55), camera=wide(0, -8),
  vfx=[props(*(bucket(-1.8, -7) + bucket(5.2, -5) + bucket(-6, -13) + barrel(8.5, -15)))],
  sfx=[{"type": "splash", "word": 283}])
S("54_except_me", 287, "waterHot",
  actors=[A("nico", 0, -5, yaw=0, face="smug", talk=True)],
  crowds=SIDES(45, "worried", 0.55), camera=med(0, -5, dist=12.5, ty=4.1),
  vfx=[CLOUD(0, -5), props(*(garden(-6.5, -15, "#8a6a38", rows=2) + barrel(8.5, -13)))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -11}, {"type": "pop_b", "word": 288}])
S("55_wherever_walked", 290, "streetHot",
  actors=[A("nico", 2, -2, yaw=None, face="neutralTalk", talk=True, clips=[CA("walk", -10)], to=[2, -16])],
  crowds=[crowd([-8, -60, -3.5, -10], 16, "water", 60, "worried", 0.4, 47),
          crowd([9, -60, 13.5, -10], 14, "fire", -60, "worried", 0.4, 49)],
  camera=track([2, 4.1, -2], [6.2, 4.6, 10.5], [0, 0, -14]),
  vfx=[CLOUD(2, -2, lag=7, rain=1.4), props(*(garden(-5.5, -12, "#8a6a38", rows=2) + garden(7.5, -20, "#7a5c30", rows=2)))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -11}])
S("56_flowers_watered", 296, "streetHot",
  actors=[A("nico", -1, -6, yaw=15, face="blank", faces=[(301, "dotSmile")], talk=True, look=[-0.04, 0.03]),
          A("baker", -6, -10, yaw=40, face="blank", faces=[(301, "bigHappy")])],
  crowds=TOWN(47, "calm", 0.35), camera=med(-2.5, -8, dist=12.5, ty=4.1),
  vfx=[CLOUD(-1, -6, rain=1.5), props(*(pots(-4.5, -9.5, "#3f9e4d") + stall(-6.5, -15, "#c8382c")))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -11}, {"type": "pop_soft_in", "word": 301}])
S("57_guard_boots_wet", 304, "waterHot",
  actors=[A("nico", -2, -5, yaw=20, face="smug", talk=True),
          A("guard", 3, -7, yaw=-30, face="blank", faces=[(308, "laugh")])],
  crowds=SIDES(49, "calm", 0.45), camera=med(0, -6, side=-3.2, dist=12.5, ty=4.1),
  vfx=[CLOUD(-2, -5, rain=1.5), props(*(barrel(-7, -14) + bucket(4.4, -5.8)))],
  sfx=[{"type": "splash", "word": 307}, {"type": "rain_light", "dur": "shot", "gain": -11}])

# ---------------------------------------------------------------- reframe + act
S("58_understood", 312, "streetHot",
  actors=[A("nico", -1, -6, yaw=10, face="blank", faces=[(316, "bigHappy")], talk=True, clips=[CW("pointUp", 316)])],
  crowds=TOWN(49, "calm", 0.4), camera=close(-1, -6, whip=6), vfx=[CLOUD(-1, -6), STREET_PROPS()],
  sfx=[{"type": "whoosh_quick", "at": 0}, {"type": "riser", "at": 0, "lead": 1.84},
       {"type": "rain_light", "dur": "shot", "gain": -12}])
S("59_not_punishment", 318, "waterHot",
  actors=[A("nico", 0, -5, yaw=5, face="neutralTalk", faces=[(321, "smug")], talk=True)],
  crowds=SIDES(51, "calm", 0.45), camera=med(0, -5, dist=12.5, ty=4.1),
  vfx=[CLOUD(0, -5), props(*(garden(-6.5, -15, "#6a8a3a", rows=2) + barrel(8.5, -13)))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -12}])
S("60_watering_can", 324, "streetHot",
  actors=[A("nico", -1, -6, yaw=10, face="smug", talk=True, clips=[CW("castUpBoth", 327)])],
  crowds=TOWN(51, "calm", 0.4), camera=close(-1, -6, side=-1.6, dist=8.6, ty=4.5),
  vfx=[CLOUD(-1, -6), STREET_PROPS()],
  sfx=[{"type": "bell_pop", "word": 327}, {"type": "rain_light", "dur": "shot", "gain": -12}])
S("61_sang_and_walked", 333, "street",
  actors=[A("nico", 2, -2, yaw=None, face="bigHappy", talk=True, clips=[CA("walk", -10)], to=[2, -17])],
  crowds=[crowd([-8, -60, -3.5, -10], 16, "water", 60, "cheer", 0.45, 53, 0.15),
          crowd([9, -60, 13.5, -10], 14, "fire", -60, "cheer", 0.45, 55, 0.15)],
  camera=track([2, 4.1, -2], [6.2, 4.6, 10.5], [0, 0, -15]),
  vfx=[CLOUD(2, -2, lag=7, rain=1.6, pour=0), props(*(garden(-5.5, -12, "#3f9e4d", rows=2) + garden(7.5, -20, "#3f9e4d", rows=2)))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -10}, {"type": "transition", "at": 0}])
S("62_past_gardens", 339, "waterSt",
  actors=[A("nico", -2, -2, yaw=None, face="bigHappy", talk=True, clips=[CA("walk", -10)], to=[-2, -15])],
  crowds=[crowd([4, -56, 12, -10], 16, "fire", -60, "cheer", 0.45, 57, 0.15),
          crowd([-11, -56, -6.5, -10], 12, "water", 60, "cheer", 0.45, 59, 0.15)],
  camera=track([-2, 4.1, -2], [-6.4, 4.6, 10.5], [0, 0, -13]),
  vfx=[CLOUD(-2, -2, lag=7, rain=1.6, pour=0), props(*(garden(3.5, -13, "#3f9e4d") + garden(-8, -22, "#57b34d", rows=2)))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -10}])
S("63_slow_keep_up", 344, "street",
  actors=[A("nico", 0, -5, yaw=0, face="dotSmile", talk=True, look=[0, -0.05])],
  crowds=SIDES(61, "calm", 0.45), camera=close(0, -5, dist=8.6, ty=4.5),
  vfx=[CLOUD(0, -5, rain=1.4), props(*(garden(-6, -13, "#3f9e4d", rows=2) + barrel(8, -15)))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -11}])
S("64_around_fountain", 350, "courtF",
  actors=[A("nico", -4.5, -7, yaw=40, face="bigHappy", talk=True, clips=[CW("castUpBoth", 351)])],
  crowds=[crowd([-20, -18, -11, -6], 14, "water", 40, "cheer", 0.2, 63, 0.2),
          crowd([11, -18, 20, -6], 14, "fire", -40, "cheer", 0.2, 65, 0.2)],
  camera=wide(-1, -8), vfx=[CLOUD(-4.5, -7, rain=1.6, pour=0), props(*fountain(2.5, -13))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -10}, {"type": "pop_soft_in", "word": 351}])
S("65_sparkled", 355, "courtF",
  actors=[A("nico", -5.5, -6, yaw=40, face="bigHappy", talk=True),
          A("sister", 5.5, -7, yaw=-40, face="bigHappy", clips=[CW("cheerLoop", 356)])],
  crowds=[crowd([-20, -18, -11, -8], 12, "water", 40, "cheer", 0.15, 67, 0.3),
          crowd([11, -18, 20, -8], 12, "fire", -40, "cheer", 0.15, 69, 0.3)],
  camera=med(-1, -9, side=4.5, dist=13, ty=3.8),
  vfx=[CLOUD(-5.5, -6, rain=1.2), props(*fountain(2, -13)), FOUNTAIN_WATER(2, -13)],
  sfx=[{"type": "splash", "word": 356}, {"type": "crowd_cheer", "dur": "shot", "gain": -15},
       {"type": "rain_light", "dur": "shot", "gain": -12}])
S("66_baker_danced", 358, "street",
  actors=[A("baker", -3, -8, yaw=15, face="laugh", clips=[CW("cheerLoop", 360)]),
          A("nico", 3.5, -5.5, yaw=-30, face="bigHappy", talk=True)],
  crowds=TOWN(53, "cheer", 0.4, 0.2), camera=med(-3, -8, dist=12.5, ty=4.1),
  vfx=[CLOUD(3.5, -5.5, follow=1), props(*(bread(-1.9, 3.6, -6.8) + pots(-5.5, -11, "#3f9e4d") + stall(-6.5, -16, "#c8382c")))],
  sfx=[{"type": "pop_b", "word": 360}, {"type": "rain_light", "dur": "shot", "gain": -12}])
S("67_sister_laughs", 364, "waterSt",
  actors=[A("sister", -2.5, -6, yaw=20, face="laugh", clips=[CW("castUpBoth", 366)]),
          A("nico", 3, -5, yaw=-30, face="bigHappy", talk=True)],
  crowds=SIDES(71, "cheer", 0.45), camera=med(-1, -6, dist=12.5, ty=4.1),
  vfx=[CLOUD(3, -5, follow=1, rain=1.3), props(*(garden(-6.5, -14, "#3f9e4d", rows=2) + barrel(8.5, -14)))],
  sfx=[{"type": "pop_c", "word": 366}, {"type": "rain_light", "dur": "shot", "gain": -11}])

# ---------------------------------------------------------------- day seven + coda
S("68_day_seven", 372, "streetLate",
  actors=[A("nico", -1, -6, yaw=10, face="neutralTalk", talk=True, look=[0, -0.05])],
  crowds=TOWN(55, "calm", 0.4), camera=med(-1, -6, dist=12.5, ty=4.1),
  vfx=[CLOUD(-1, -6, rain=0.5, dark=0.3), STREET_PROPS()],
  sfx=[{"type": "transition", "at": 0}, {"type": "rain_light", "dur": "shot", "gain": -14}])
S("69_hummed_last", 375, "streetLate",
  actors=[A("nico", 0, -5, yaw=0, face="eyesClosedTalk", talk=True)],
  crowds=SIDES(73, "calm", 0.4), camera=close(0, -5, dist=8.6, ty=4.5),
  vfx=[CLOUD(0, -5, rain=0.4, dark=0.3), props(*(barrel(-7, -13) + barrel(8, -15)))],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -15}])
S("70_soft2", 382, "plaza",
  actors=[A("nico", 0, -4, yaw=0, face="eyesClosedTalk", talk=True)],
  camera=close(0, -4), vfx=[CLOUD(0, -4, rain=0.3, dark=0.28)],
  sfx=[{"type": "rain_light", "dur": "shot", "gain": -15}])
S("71_slow2", 383, "streetLate",
  actors=[A("nico", 0, -5, yaw=0, face="happyArcs", talk=True)],
  crowds=SIDES(75, "calm", 0.4), camera=close(0, -5, side=-1.6, dist=8.6, ty=4.5),
  vfx=[CLOUD(0, -5, rain=0.3, dark=0.28), props(*(barrel(-7, -13) + barrel(8, -15)))])
S("72_on_key2", 384, "waterSt",
  actors=[A("nico", 0, -5, yaw=0, face="dotSmile", talk=True)],
  crowds=SIDES(77, "calm", 0.4), camera=med(0, -5, dist=12.5, ty=4.1),
  vfx=[CLOUD(0, -5, rain=0.3, dark=0.28), props(*(garden(-6.5, -14, "#3f9e4d", rows=2) + barrel(8.5, -14)))])
S("73_floated_up", 387, "streetLate",
  actors=[A("nico", -1, -7, yaw=10, face="bigHappy", faces=[(390, "dotSmile")], talk=True,
           look=[0, -0.05], clips=[CW("wave", 389)])],
  crowds=TOWN(57, "calm", 0.4), camera=wide(-1, -7, dist=24, h=8, ty=5),
  vfx=[CLOUD(-1, -7, rain=0, dark=0.25, vanish=8), STREET_PROPS()],
  sfx=[{"type": "bell_pop", "word": 389}])
S("74_now_gardens", 395, "streetLate",
  actors=[A("nico", -2, -6, yaw=15, face="neutralTalk", talk=True)],
  crowds=TOWN(59, "calm", 0.4), camera=wide(-2, -6, dist=23, h=7.5, ty=4.5),
  vfx=[props(*(garden(4.5, -14, "#6a8a3a", rows=2) + stall(-6.6, -24, "#c8382c")))],
  sfx=[{"type": "transition", "at": 0}])
S("75_street_looks", 400, "streetLate",
  actors=[A("nico", 0, -5, yaw=0, face="blank", faces=[(402, "smug")], talk=True),
          A("sister", 4.5, -7, yaw=-35, face="happyArcs"), A("baker", -4.5, -7, yaw=35, face="happyArcs")],
  crowds=[crowd([-9, -30, -6, -8], 14, "water", 60, "calm", 0.2, 79),
          crowd([7, -30, 12, -8], 14, "fire", -60, "calm", 0.2, 81)],
  camera=med(0, -5.5), vfx=[STREET_PROPS()])
S("76_they_call_me", 405, "waterSt",
  actors=[A("nico", -1, -5, yaw=10, face="neutralTalk", talk=True),
          A("sister", 3.5, -6.5, yaw=-30, face="happyArcs")],
  crowds=SIDES(83, "calm", 0.45), camera=med(-1, -5, side=-3.2),
  vfx=[props(*(garden(-6.5, -14, "#3f9e4d", rows=2) + barrel(8.5, -14)))])
S("77_puddle_boy2", 409, "streetLate",
  actors=[A("nico", 0, -5, yaw=0, face="smug", talk=True)],
  crowds=SIDES(85, "calm", 0.4), camera=close(0, -5),
  vfx=[props(*(barrel(-7, -13) + barrel(8, -15)))],
  sfx=[{"type": "pop_soft_in", "word": 409}])
S("78_hero_name", 411, "streetLate",
  actors=[A("nico", -1, -5.5, yaw=10, face="bigHappy", talk=True, clips=[CW("pointUp", 418)]),
          A("sister", 3.5, -7, yaw=-30, face="laugh"), A("baker", -5, -7.5, yaw=35, face="bigHappy")],
  crowds=TOWN(61, "cheer", 0.4, 0.15), camera=med(-1, -6), vfx=[STREET_PROPS()],
  sfx=[{"type": "bell_pop", "word": 418}])

# ---------------------------------------------------------------- second-face pass (from volcano-songs):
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

story = {"audio": "audio/sing-in-rain.wav", "names": ["Nico", "Puddle", "Boy"],
         "sfx": [], "endHoldFrames": 32, "shots": shots}
out = os.path.join(HERE, "story.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(story, f, indent=1)
print(f"wrote {out}: {len(shots)} shots, cues {shots[0]['cue']}..{shots[-1]['cue']}")
back = json.load(open(out, encoding="utf-8"))
assert len(back["shots"]) == len(shots) and back["shots"][10]["id"] == "11_strange_part"
print("verified on disk:", len(back["shots"]), "shots")
