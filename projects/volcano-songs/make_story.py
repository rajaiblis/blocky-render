"""Writes story.json for 'The Volcano Listens To Songs' (volcano-songs).
usage: .venv/bin/python projects/volcano-songs/make_story.py   (run from the studio folder)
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
          "post": {"toneMapping": "none", "exposure": 1, "bloom": {"strength": 0.3, "radius": 0.6, "threshold": 0.95},
                   "grade": {"saturation": 1, "contrast": 1, "lift": [0, 0, 0], "gain": [1, 1, 1], "gamma": 1, "vignette": 0}}}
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

# ---------------------------------------------------------------- shots: day (premise, rule, narrator)
S("01_aerial", 0, "aerial", camera=cam([0, 0, -260], [38, 148, 128], push=0.12, fov=50),
  sfx=[{"type": "transition", "at": 0}])
S("02_volcano_sleeps", 3, "volcDay",
  actors=[A("eli", 0, 0, yaw=180, face="happyArcs")],
  camera=cam([0, 55, -240], [7, 6, 30], push=0.15), vfx=[STEAM([0, 150, -250], n=10, size=12, op=0.3)])
S("03_somebody_singing", 12, "street",
  actors=[A("eli", -2, -6, yaw=15, face="neutralTalk", talk=True, clips=[CW("handUpQuick", 14)])],
  crowds=TOWN(1, "calm", 0.4), camera=wide(-2, -6), vfx=[STREET_PROPS()],
  sfx=[{"type": "pop_soft_in", "word": 14}])
S("04_bakers", 22, "street",
  actors=[A("baker", -4, -14, yaw=25, face="bigHappy", clips=[CW("presentPlate", 23)]),
          A("eli", 3, -8, yaw=-30, face="happyArcs")],
  crowds=TOWN(3, "calm", 0.4), camera=med(-4, -14), vfx=[props(*(stall(-5, -16, "#c8382c") + barrel(-8, -10)))],
  sfx=[{"type": "pop_b", "word": 23}])
S("05_guards", 27, "street",
  actors=[A("guard", -3, -18, yaw=20, face="happyArcs", clips=[CW("pointUp", 28)], prop="spear"),
          A("eli", 4, -10, yaw=-35, face="neutralTalk", talk=True)],
  crowds=TOWN(5, "calm", 0.4), camera=med(-3, -18, side=-3.2), vfx=[STREET_PROPS()],
  sfx=[{"type": "pop_c", "word": 28}])
S("06_kids_school", 32, "waterSt",
  actors=[A("eli", 4, -2, yaw=None, face="bigHappy", talk=True, clips=[CA("walk", -10)], to=[4, -20]),
          A("choirkid", 0.5, -4, yaw=None, face="happyArcs", clips=[CA("walk", -10)], to=[0.5, -22])],
  crowds=[crowd([-8, -60, -3.5, -8], 16, "water", 60, "calm", 0.5, 8), crowd([9.5, -60, 14, -8], 14, "fire", -60, "calm", 0.5, 12)],
  camera=track([2, 4.0, -3], [6.5, 4.6, 9], [0, 0, -18]), vfx=[props(*(barrel(-7, -14) + barrel(9, -26)))],
  sfx=[{"type": "whoosh_quick", "at": 0}])
S("07_rule", 39, "plaza",
  actors=[A("guard", -3, -4, yaw=25, face="angryTalk", clips=[CW("pointUp", 44)], prop="spear"),
          A("eli", 2.5, -3, yaw=-25, face="neutralTalk", talk=True)],
  crowds=[crowd([-14, -24, 14, -12], 18, "water", 0, "calm", 0.2, 21)],
  camera=wide(-1, -4), vfx=[props(*(barrel(-7, -14) + barrel(8, -16)))],
  sfx=[{"type": "bell_pop", "word": 44}])
S("08_rule_singing", 45, "plaza",
  actors=[A("eli", 0, -4, yaw=10, face="neutralTalk", faces=[(47, "angryTalk")], talk=True, clips=[CW("pointUp", 47)])],
  camera=close(0, -4), sfx=[{"type": "click", "word": 47}])
S("09_last_song", 52, "street",
  actors=[A("eli", -2, -8, yaw=15, face="bigHappy", talk=True, clips=[CW("castUpBoth", 55)]),
          A("choirkid", 3.5, -10, yaw=-20, face="happyArcs")],
  crowds=TOWN(11, "calm", 0.35), camera=med(-2, -8), vfx=[STREET_PROPS()])
S("10_mountain_grumbles", 59, "volcDay",
  actors=[A("eli", 0, 0, yaw=180, face="worried")],
  camera=cam([0, 40, -240], [9, 7, 32], push=0.15, shake=RUMBLE(6, 40)),
  vfx=[EMBERS((0, 30, -200), n=140, size=0.15, gain=1.2), SMOKE([0, 150, -250], n=12, size=12)],
  sound="hit")
S("11_nobody_knows", 64, "plaza",
  actors=[A("eli", 0, -4, yaw=0, face="neutralTalk", talk=True, clips=[CW("shrugOut", 65)])],
  crowds=[crowd([-14, -24, 14, -12], 14, "fire", 0, "calm", 0.2, 23)], camera=med(0, -4))
S("12_weird_part", 69, "street",
  actors=[A("eli", -1, -6, yaw=10, face="smug", talk=True, look=[0.04, 0])],
  camera=close(-1, -6, whip=7), vfx=[STREET_PROPS()], sfx=[{"type": "whoosh_air", "at": 0}])
S("13_volcano_hums", 75, "volcDay",
  actors=[A("eli", 0, 0, yaw=180, face="happyArcs")],
  camera=cam([0, 48, -240], [-8, 6, 30], push=0.15),
  vfx=[STEAM([0, 150, -250], n=12, size=12, op=0.35), EMBERS((0, 40, -190), n=120, size=0.15, gain=1.0)])
S("14_note_wrong", 81, "street",
  actors=[A("eli", -1, -6, yaw=5, face="neutralTalk", faces=[(85, "deadpan")], talk=True)],
  camera=close(-1, -6, side=-1.6), vfx=[STREET_PROPS()])
S("15_flat", 86, "street",
  actors=[A("eli", 0, -6, yaw=0, face="deadpan", talk=True)], camera=close(0, -6), vfx=[STREET_PROPS()])
S("16_low", 87, "plaza",
  actors=[A("eli", 0, -4, yaw=0, face="eyesClosedTalk", talk=True)], camera=close(0, -4, side=-1.6))
S("17_wobbly", 88, "kitchen",
  actors=[A("eli", -3, -4, yaw=20, face="nervous", talk=True)], camera=close(-3, -4, side=2.2, dist=8.2), setParams={"chairs": [], "table": {"x": -3, "z": -8.5, "length": 5, "width": 2, "height": 1.6}})
S("18_door", 89, "kitchen",
  actors=[A("eli", -3, -3, yaw=-15, face="deadpan", talk=True, look=[-0.04, 0])],
  camera=med(-3, -3), setParams={"chairs": [], "table": {"x": -3, "z": -8.5, "length": 5, "width": 2, "height": 1.6}},
  vfx=[props(dict(shape="box", pos=[4.5, 3.4, -10.6], size=[3.2, 6.8, 0.4], color="#6a4a30"),
             dict(shape="cyl", pos=[3.2, 3.2, -10.3], size=[0.16, 0.3], color="#d9a441"))])
S("19_my_name", 93, "street",
  actors=[A("eli", -1, -6, yaw=10, face="neutralTalk", talk=True, clips=[CW("handUpQuick", 94)])],
  crowds=TOWN(13, "calm", 0.4), camera=med(-1, -6), vfx=[STREET_PROPS()],
  sfx=[{"type": "pop_soft", "word": 94}])
S("20_worst_singer", 97, "street",
  actors=[A("eli", -1, -6, yaw=5, face="neutralTalk", faces=[(101, "nervous")], talk=True)],
  camera=close(-1, -6), vfx=[STREET_PROPS()])
S("21_high_notes", 105, "court",
  actors=[A("vera", -4, -6, yaw=20, face="bigHappy", clips=[CW("castUpBoth", 107)]),
          A("eli", 1, -5, yaw=-15, face="neutralTalk", talk=True, clips=[CW("castUpBoth", 107)]),
          A("choirkid", 5, -7, yaw=-25, face="happyArcs")],
  crowds=[crowd([-20, -18, -9, -4], 14, "fire", 40, "calm", 0.1, 31), crowd([9, -18, 20, -4], 14, "water", -40, "calm", 0.1, 35)],
  camera=wide(0, -6), sfx=[{"type": "pop_b", "word": 107}])
S("22_low_notes", 109, "court",
  actors=[A("eli", 0, -5, yaw=0, face="neutralTalk", faces=[(111, "disgust")], talk=True, clips=[CW("shrugOut", 112)])],
  camera=close(0, -5, side=-1.6))
S("23_dogs_leave", 117, "street",
  actors=[A("eli", 2, -2, yaw=None, face="bigHappy", talk=True, clips=[CA("walk", -10)], to=[2, -18])],
  crowds=[crowd([-8, -64, -3.5, -8], 20, "water", 60, "calm", 0, 15), crowd([8.5, -64, 13, -8], 20, "fire", -60, "calm", 0, 19)],
  camera=track([2, 4.0, -2], [6.2, 4.6, 10], [0, 0, -16]),
  vfx=[STREET_PROPS()], sfx=[{"type": "whoosh_short", "at": 0}])
S("24_grandma_says", 126, "kitchen",
  actors=[A("grandma", -5, -4, yaw=35, face="dotSmile"),
          A("eli", -1.5, -6.5, yaw=-40, face="neutralTalk", talk=True)],
  camera=cam([-3.4, 4.2, -5], [7.5, 4.6, 3.5], push=0.18, fov=40),
  setParams={"chairs": [], "table": {"x": -3.2, "z": -8.8, "length": 5.5, "width": 2.2, "height": 1.5}})
S("25_song_pretty", 131, "kitchen",
  actors=[A("grandma", -4, -3.5, yaw=25, face="dotSmile", faces=[(135, "neutralTalk")], talk=True, clips=[CW("pointUp", 134)]),
          A("eli", 0.5, -6, yaw=-50, face="blank")],
  camera=close(-4, -3.5, side=2.4, dist=8.4), setParams={"chairs": [], "table": {"x": -3.2, "z": -8.8, "length": 5.5, "width": 2.2, "height": 1.5}},
  sfx=[{"type": "bell_pop", "word": 134}])
S("26_meant", 139, "kitchen",
  actors=[A("grandma", -4.5, -4, yaw=30, face="dotSmile", talk=True),
          A("eli", -1, -6.2, yaw=-35, face="blank", faces=[(142, "dotSmile")])],
  camera=cam([-2.8, 4.4, -5], [6.8, 4.8, 3.2], push=0.16, fov=40),
  setParams={"chairs": [], "table": {"x": -3, "z": -9, "length": 6, "width": 2.2, "height": 1.4}})
S("27_never_understood", 144, "kitchen",
  actors=[A("eli", -3, -4.5, yaw=15, face="deadpan", faces=[(146, "blank")], talk=True)],
  camera=close(-3, -4.5), setParams={"chairs": [], "table": {"x": -3, "z": -8.5, "length": 5, "width": 2, "height": 1.6}})
S("28_vera_perfect", 148, "court",
  actors=[A("vera", -2, -6, yaw=15, face="bigHappy", clips=[CW("castUpBoth", 151)]),
          A("eli", 4, -4.5, yaw=-30, face="neutralTalk", talk=True, look=[-0.04, 0])],
  crowds=[crowd([-20, -18, -9, -4], 12, "fire", 40, "calm", 0.1, 33), crowd([9, -18, 20, -4], 12, "water", -40, "calm", 0.1, 37)],
  camera=med(-2, -6), sfx=[{"type": "pop_c", "word": 151}])
S("29_eli_notes", 155, "court",
  actors=[A("eli", 0, -5, yaw=0, face="nervous", talk=True, clips=[CW("shrugOut", 158)])],
  camera=close(0, -5, whip=-7), sfx=[{"type": "whoosh_air", "at": 0}])
S("30_sir_squeak", 162, "court",
  actors=[A("choirkid", -3.5, -6, yaw=25, face="laugh", clips=[CW("handUpQuick", 166)]),
          A("eli", 1.5, -5, yaw=-20, face="worried", talk=True),
          A("vera", 5.5, -7, yaw=-35, face="happyArcs")],
  camera=med(0, -5.5), sfx=[{"type": "pop_soft_in", "word": 166}])
S("31_everyone_too", 169, "court",
  actors=[A("eli", 0, -5, yaw=0, face="nervous", talk=True)],
  crowds=[crowd([-20, -18, -8, -4], 20, "water", 40, "cheer", 0.1, 39, 0.25), crowd([8, -18, 20, -4], 20, "fire", -40, "cheer", 0.1, 43, 0.25)],
  camera=wide(0, -5))

# ---------------------------------------------------------------- shots: dusk turn + night disaster
S("32_smoke_evening", 174, "volcDusk",
  actors=[A("eli", 0, 0, yaw=180, face="worried")],
  camera=cam([0, 42, -240], [8, 7, 30], push=0.14),
  vfx=[SMOKE([0, 130, -245], n=22, size=14), STEAM([-30, 60, -180], n=10, size=9, color="#4a3a36", op=0.45)],
  sfx=[{"type": "riser_fear", "at": 0, "lead": 7.15}, {"type": "transition", "at": 0}])
S("33_singers_coughing", 185, "streetDusk",
  actors=[A("vera", -3, -8, yaw=20, face="nervous"), A("baker", 3, -10, yaw=-20, face="worried"),
          A("eli", 0, -4, yaw=0, face="neutralTalk", talk=True)],
  crowds=TOWN(17, "worried", 0.2), camera=med(-1, -7), vfx=[STREET_PROPS(), SMOKE([-6, 12, -30], n=8, size=8)])
S("34_vera_squeak", 192, "courtDusk",
  actors=[A("vera", 0, -5, yaw=0, face="bigHappy", faces=[(197, "nervous"), (199, "hollowShock")], clips=[CW("castUpBoth", 193)]),
          A("eli", 4.5, -4, yaw=-40, face="worried", talk=True)],
  camera=close(0, -5))
S("35_band", 202, "streetNight",
  actors=[A("guard", -4, -10, yaw=20, face="angryTalk", clips=[CW("handUpQuick", 203)]),
          A("baker", 2, -11, yaw=-15, face="nervous", clips=[CW("handUpQuick", 204)]),
          A("eli", 6, -6, yaw=-30, face="worried", talk=True)],
  crowds=TOWN(19, "panic", 0.25), camera=med(-1, -10),
  vfx=[props(*(drum(-4, -7.5) + drum(2, -8.5, "#31556e") + drum(5.5, -7, "#7a5a2e")))],
  sfx=[{"type": "fire", "dur": "shot", "gain": -16}])
S("36_crash", 207, "field",
  actors=[A("guard", -2, -8, yaw=15, face="scream", clips=[CA("armsUp", -4)])],
  camera=close(-2, -8, shake=IMPACT(0)), vfx=[props(*drum(-2, -5.8)), EMBERS((0, 10, -20), n=150, size=0.2)],
  sound="hit", sfx=[{"type": "pop_b", "at": 0}])
S("37_bang", 208, "field",
  actors=[A("baker", 2, -8, yaw=-15, face="scream", clips=[CA("armsUp", -4)])],
  camera=close(2, -8, side=-1.6, shake=IMPACT(0)), vfx=[props(*drum(2, -5.8, "#31556e")), EMBERS((0, 10, -20), n=150, size=0.2)],
  sound="hit", sfx=[{"type": "pop_c", "at": 0}])
S("38_clang", 209, "field",
  actors=[A("eli", 0, -6, yaw=0, face="hollowShock", talk=True)],
  crowds=FIELD_CROWD("panic", 41), camera=wide(0, -8, shake=IMPACT(0)),
  vfx=[EMBERS((0, 12, -24), n=260, size=0.2)], sound="hit")
S("39_mountain_louder", 210, "volcNight",
  actors=[A("eli", 0, 0, yaw=180, face="hollowShock")],
  camera=cam([0, 38, -240], [10, 7, 32], push=0.14, shake=RUMBLE(0, 55)),
  setParams={"lavaGlow": 3, "houses": {"lit": 0.8}, "erupt": True},
  vfx=[EMBERS((0, 50, -190), n=380, size=0.15, gain=1.8), SMOKE([0, 155, -250], n=20, size=14)], sound="hit")
S("40_mayor_sings", 214, "courtNight",
  actors=[A("mayor", 0, -6, yaw=0, face="angryTalk", clips=[CW("castUpBoth", 216)]),
          A("eli", 5, -4.5, yaw=-35, face="worried", talk=True)],
  crowds=[crowd([-20, -18, -9, -4], 14, "fire", 40, "worried", 0.05, 45), crowd([9, -18, 20, -4], 14, "water", -40, "worried", 0.05, 49)],
  camera=med(0, -6), sfx=[{"type": "pop_soft", "word": 216}])
S("41_mayor_coughs", 223, "courtNight",
  actors=[A("mayor", 0, -5, yaw=0, face="nervous", faces=[(224, "disgust")], clips=[CW("shrugOut", 224)])],
  camera=close(0, -5, side=-1.6), sfx=[{"type": "click", "word": 224}])
S("42_bowls_shook", 225, "streetNight",
  actors=[A("eli", -1, -6, yaw=10, face="worried", talk=True)],
  crowds=TOWN(23, "worried", 0.2), camera=med(-1, -6, shake=RUMBLE(4, 45)),
  vfx=[{"type": "flame", "pos": [-7.6, 3.4, -12], "size": 2.6, "light": 7}, STEAM([-7.6, 8.5, -12], n=8, size=5, color="#4a3a36", op=0.4),
       {"type": "flame", "pos": [-7.6, 3.4, -28], "size": 2.6, "light": 7}, STEAM([-7.6, 8.5, -28], n=8, size=5, color="#4a3a36", op=0.4)],
  sfx=[{"type": "fire", "dur": "shot", "gain": -15}])
S("43_embers_roofs", 233, "streetNight",
  actors=[A("eli", -1, -8, yaw=15, face="hollowShock", talk=True, look=[0, -0.05])],
  crowds=TOWN(25, "panic", 0.25), camera=wide(-1, -8, h=10),
  vfx=[EMBERS((0, 16, -30), n=420, size=0.2, gain=1.8)],
  sfx=[{"type": "crowd_panic", "dur": "shot", "gain": -18}])
S("44_everyone_looked", 238, "field",
  actors=[A("eli", 0, -6, yaw=0, face="blank", talk=True, look=[0, -0.05])],
  crowds=FIELD_CROWD("stunned", 51), camera=wide(0, -6))
S("45_mountain_hungry", 243, "volcNight",
  actors=[A("eli", 0, 0, yaw=180, face="hollowShock")],
  camera=cam([0, 30, -240], [-7, 5, 34], push=0.12, shake=DREAD(0, 30)),
  setParams={"lavaGlow": 3, "houses": {"lit": 0.8}, "erupt": True},
  vfx=[EMBERS((0, 50, -190), n=420, size=0.15, gain=2.0), SMOKE([0, 155, -250], n=22, size=15)], sound="hit")
S("46_understood", 247, "field",
  actors=[A("eli", 0, -6, yaw=0, face="blank", faces=[(250, "neutralTalk")], talk=True)],
  camera=close(0, -6, whip=6), sfx=[{"type": "whoosh_quick", "at": 0}])
S("47_not_judging", 252, "field",
  actors=[A("eli", 0, -6, yaw=5, face="neutralTalk", faces=[(259, "smug")], talk=True, clips=[CW("pointUp", 257)])],
  crowds=FIELD_CROWD("stunned", 53), camera=med(0, -6))
S("48_waiting_note", 259, "volcNight",
  actors=[A("eli", 0, 0, yaw=180, face="smug")],
  camera=cam([0, 44, -240], [8, 6, 30], push=0.15),
  vfx=[STEAM([0, 150, -250], n=12, size=12, color="#5a4038", op=0.4), EMBERS((0, 40, -190), n=160, size=0.15, gain=1.2)])
S("49_wrong_note", 266, "field",
  actors=[A("eli", 0, -6, yaw=0, face="smug", faces=[(268, "deadpan")], talk=True)], camera=close(0, -6, side=-1.6))
S("50_flat_low_wobbly", 269, "field",
  actors=[A("eli", 0, -6, yaw=0, face="eyesClosedTalk", faces=[(272, "nervous")], talk=True)], camera=close(0, -6))
S("51_grandma_words", 274, "kitchenN",
  actors=[A("grandma", -5, -4, yaw=35, face="dotSmile"), A("eli", -1.5, -6.5, yaw=-40, face="neutralTalk", talk=True)],
  camera=cam([-3.4, 4.2, -5], [7.5, 4.6, 3.5], push=0.18, fov=40),
  setParams={"chairs": [], "table": {"x": -3.2, "z": -8.8, "length": 5.5, "width": 2.2, "height": 1.5}},
  sfx=[{"type": "transition", "at": 0}])
S("52_pretty_repeat", 280, "kitchenN",
  actors=[A("grandma", -4, -3.5, yaw=25, face="dotSmile", talk=True, clips=[CW("pointUp", 283)]),
          A("eli", 0.5, -6, yaw=-50, face="blank")],
  camera=close(-4, -3.5, side=2.4, dist=8.4), setParams={"chairs": [], "table": {"x": -3.2, "z": -8.8, "length": 5.5, "width": 2.2, "height": 1.5}},
  sfx=[{"type": "bell_pop", "word": 283}])
S("53_meant_repeat", 288, "kitchenN",
  actors=[A("grandma", -4.5, -4, yaw=30, face="dotSmile", talk=True),
          A("eli", -1, -6.2, yaw=-35, face="blank", faces=[(291, "bigHappy")])],
  camera=cam([-2.8, 4.4, -5], [6.8, 4.8, 3.2], push=0.16, fov=40),
  setParams={"chairs": [], "table": {"x": -3, "z": -9, "length": 6, "width": 2.2, "height": 1.4}})
S("54_anyone_could", 293, "courtNightF",
  actors=[A("vera", -4, -6, yaw=20, face="bigHappy", clips=[CW("castUpBoth", 295)]),
          A("choirkid", 0, -7, yaw=0, face="happyArcs"), A("baker", 4, -6, yaw=-20, face="happyArcs"),
          A("eli", 8, -3, yaw=180, face="blank")],
  crowds=[crowd([-20, -18, -9, -8], 12, "fire", 40, "calm", 0.05, 55), crowd([11, -18, 20, -8], 12, "water", -40, "calm", 0.05, 59)],
  camera=wide(0, -6))
S("55_only_i", 299, "field",
  actors=[A("eli", 0, -6, yaw=0, face="angryTalk", faces=[(303, "bigHappy")], talk=True, clips=[CW("pointUp", 301)])],
  camera=close(0, -6, whip=-6), sfx=[{"type": "whoosh_air", "at": 0}, {"type": "riser", "at": 0, "lead": 1.84}])
S("56_ran", 305, "field",
  actors=[A("eli", 2, -2, yaw=None, face="nervous", talk=True, clips=[CA("runLeaning", -10)], to=[2, -20])],
  crowds=[crowd([-24, -44, -7, -14], 18, "water", 60, "stunned", 0, 61), crowd([9, -44, 26, -14], 18, "fire", -60, "stunned", 0, 65)],
  camera=track([2, 4.2, -2], [8, 5, 10], [0, 0, -18]), vfx=[EMBERS((0, 10, -24), n=180, size=0.18)],
  sfx=[{"type": "whoosh_quick", "at": 0}])

# ---------------------------------------------------------------- shots: climax + coda
S("57_voice_shook", 314, "field",
  actors=[A("eli", 0, -14, yaw=0, face="nervous", talk=True)], camera=close(0, -14, side=-1.6))
S("58_first_line", 318, "field",
  actors=[A("eli", 0, -14, yaw=0, face="neutralTalk", faces=[(322, "worried")], talk=True, clips=[CW("castForward", 320)])],
  crowds=FIELD_CROWD("stunned", 71), camera=med(0, -14),
  vfx=[STEAM([-4, 6, -20], n=8, size=6, color="#5a4038", op=0.35)])
S("59_nothing", 324, "field",
  actors=[A("eli", 0, -14, yaw=0, face="deadpan", talk=True)],
  crowds=FIELD_CROWD("stunned", 73), camera=wide(0, -14, dist=34))
S("60_again_louder", 325, "field",
  actors=[A("eli", 0, -14, yaw=0, face="neutralTalk", faces=[(328, "angryTalk")], talk=True, clips=[CW("castUpBoth", 328)])],
  camera=med(0, -14, side=-3.0), sfx=[{"type": "pop_b", "word": 328}])
S("61_crack", 330, "field",
  actors=[A("eli", 0, -14, yaw=0, face="scream", talk=True)],
  camera=close(0, -14, shake=IMPACT(0)), sound="hit", sfx=[{"type": "pop_c", "at": 0}])
S("62_voice_broke", 331, "field",
  actors=[A("eli", 0, -14, yaw=0, face="worried", faces=[(336, "nervous")], talk=True)],
  camera=close(0, -14, side=-1.6))
S("63_dropped_low", 338, "field",
  actors=[A("eli", 0, -14, yaw=0, face="eyesClosedTalk", talk=True, clips=[CW("castForward", 340)])],
  crowds=FIELD_CROWD("stunned", 75), camera=med(0, -14))
S("64_flat2", 342, "field",
  actors=[A("eli", 0, -14, yaw=0, face="deadpan", talk=True)], camera=close(0, -14))
S("65_low2", 343, "field",
  actors=[A("eli", 0, -14, yaw=0, face="eyesClosedTalk", talk=True)], camera=close(0, -14, side=-1.6))
S("66_wobbly2", 344, "field",
  actors=[A("eli", 0, -14, yaw=0, face="nervous", faces=[(344, "smug")], talk=True)], camera=close(0, -14, side=2.0))
S("67_ground_hummed", 345, "field",
  actors=[A("eli", 0, -14, yaw=0, face="neutralTalk", faces=[(349, "blank")], talk=True, look=[0, 0.05])],
  camera=cam([0, 3.4, -14], [5.5, 2.6, -4], push=0.18, shake=RUMBLE(6, 40)),
  vfx=[EMBERS((0, 8, -22), n=160, size=0.18)])
S("68_volcano_hummed", 351, "volcNight",
  actors=[A("eli", 0, 0, yaw=180, face="bigHappy")],
  camera=cam([0, 46, -240], [-8, 6, 30], push=0.15),
  setParams={"lavaGlow": 2.2, "houses": {"lit": 0.85}},
  vfx=[STEAM([0, 150, -250], n=14, size=13, color="#6a4a40", op=0.4), EMBERS((0, 40, -190), n=140, size=0.15, gain=1.1)],
  sfx=[{"type": "riser_burst", "at": 0, "lead": 2.31}])
S("69_town_silent", 356, "field",
  actors=[A("eli", 0, -14, yaw=0, face="blank", talk=True)],
  crowds=FIELD_CROWD("stunned", 81), camera=wide(0, -14, dist=34))
S("70_vera_wrong", 361, "field",
  actors=[A("vera", -3, -14, yaw=20, face="nervous", faces=[(366, "bigHappy")], clips=[CW("handUpQuick", 365)]),
          A("eli", 2.5, -13, yaw=-25, face="bigHappy", talk=True)],
  camera=med(-1, -14), sfx=[{"type": "pop_soft_in", "word": 365}])
S("71_bakers_guards", 369, "field",
  actors=[A("baker", -5, -15, yaw=25, face="bigHappy", clips=[CW("castUpBoth", 371)]),
          A("guard", 5, -15, yaw=-25, face="bigHappy", clips=[CW("castUpBoth", 373)], prop="spear"),
          A("eli", 0, -13, yaw=0, face="bigHappy", talk=True)],
  crowds=FIELD_CROWD("calm", 83), camera=wide(0, -14), sfx=[{"type": "pop_b", "word": 371}])
S("72_terrible_chorus", 377, "field",
  actors=[A("eli", -3, -14, yaw=10, face="bigHappy", talk=True, clips=[CW("cheerLoop", 379)]),
          A("vera", 3, -15, yaw=-15, face="laugh", clips=[CW("cheerLoop", 380)]),
          A("mayor", 8, -16, yaw=-30, face="happyArcs")],
  crowds=FIELD_CROWD("cheer", 85, cheer=0.3), camera=wide(0, -14, h=10),
  vfx=[EMBERS((0, 12, -26), n=240, size=0.18)],
  sfx=[{"type": "crowd_cheer", "dur": "shot", "gain": -14}])
S("73_every_note", 384, "field",
  actors=[A("eli", -2, -14, yaw=15, face="bigHappy", talk=True, clips=[CW("cheerLoop", 386)]),
          A("vera", 3, -14.5, yaw=-20, face="laugh")],
  crowds=FIELD_CROWD("cheer", 87, cheer=0.25), camera=med(0, -14),
  sfx=[{"type": "crowd_cheer", "dur": "shot", "gain": -16}])
S("74_embers_slowed", 392, "volcNight",
  actors=[A("eli", 0, 0, yaw=180, face="happyArcs")],
  camera=cam([0, 44, -240], [8, 6, 30], push=0.14),
  setParams={"lavaGlow": 1.6, "houses": {"lit": 0.9}},
  vfx=[STEAM([0, 150, -250], n=12, size=13, color="#6a4a40", op=0.35), EMBERS((0, 36, -190), n=70, size=0.15, gain=0.8)])
S("75_snore", 399, "volcNight",
  actors=[A("eli", 0, 0, yaw=180, face="happyArcs")],
  camera=cam([0, 52, -240], [-6, 8, 34], push=0.12),
  setParams={"lavaGlow": 1.6, "houses": {"lit": 0.9}},
  vfx=[STEAM([6, 158, -248], n=6, size=17, color="#7a5a50", op=0.45, rise=6)])
S("76_mountain_asleep", 400, "volcNight",
  actors=[A("eli", 0, 0, yaw=180, face="dotSmile", talk=True)],
  camera=cam([0, 48, -240], [7, 6, 30], push=0.13),
  setParams={"lavaGlow": 1.6, "houses": {"lit": 0.9}},
  vfx=[STEAM([0, 150, -250], n=10, size=12, color="#6a4a40", op=0.3)])
S("77_now_town_sings", 404, "streetLate",
  actors=[A("eli", -2, -6, yaw=15, face="bigHappy", talk=True, clips=[CW("handUpQuick", 406)])],
  crowds=TOWN(27, "calm", 0.4), camera=wide(-2, -6), vfx=[STREET_PROPS()],
  sfx=[{"type": "transition", "at": 0}, {"type": "pop_soft", "word": 406}])
S("78_vera_leads", 413, "waterCourt",
  actors=[A("vera", 0, -6, yaw=0, face="bigHappy", clips=[CW("castUpBoth", 415)]),
          A("choirkid", -4.5, -7, yaw=20, face="happyArcs"), A("baker", 4.5, -7, yaw=-20, face="happyArcs")],
  crowds=[crowd([-20, -18, -9, -6], 12, "water", 40, "calm", 0.05, 91), crowd([9, -18, 20, -6], 12, "water", -40, "calm", 0.05, 95)],
  camera=wide(0, -6), sfx=[{"type": "pop_c", "word": 415}])
S("79_eli_leads", 418, "waterCourt",
  actors=[A("eli", 0, -5, yaw=0, face="smug", faces=[(421, "laugh")], talk=True, clips=[CW("pointUp", 420)]),
          A("vera", 4.5, -6, yaw=-30, face="happyArcs")],
  camera=med(0, -5), sfx=[{"type": "click", "word": 420}])
S("80_nobody_calls", 423, "streetLate",
  actors=[A("eli", -1, -6, yaw=10, face="bigHappy", talk=True),
          A("choirkid", 3.5, -7, yaw=-25, face="happyArcs")],
  crowds=TOWN(29, "calm", 0.4), camera=med(-1, -6), vfx=[STREET_PROPS()])
S("81_volcano_that", 429, "volcLate",
  actors=[A("eli", -2, 0, yaw=170, face="laugh", talk=True, look=[0, -0.05]),
          A("vera", 3, -1, yaw=190, face="laugh", clips=[CW("pointUp", 431)])],
  camera=cam([0, 42, -240], [6, 6, 30], push=0.13),
  vfx=[STEAM([0, 150, -250], n=8, size=11, op=0.25)])

# ---------------------------------------------------------------- second-face pass:
# nobody holds one expression for long — a talker (or any lone-faced actor) in a shot of
# 5+ words gets a paired expression swap at about 60% of the shot's word range.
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

story = {"audio": "audio/volcano-songs.wav", "names": ["Eli", "Vera", "Brum", "Sir", "Squeak"],
         "sfx": ["crash", "bang", "clang", "crack"], "endHoldFrames": 32, "shots": shots}
out = os.path.join(HERE, "story.json")
with open(out, "w", encoding="utf-8") as f:
    json.dump(story, f, indent=1)
print(f"wrote {out}: {len(shots)} shots, cues {shots[0]['cue']}..{shots[-1]['cue']}")
# verify the file really saved with the expected shot count (lessons: check a patch saved its file)
back = json.load(open(out, encoding="utf-8"))
assert len(back["shots"]) == len(shots) and back["shots"][10]["id"] == "11_nobody_knows"
print("verified on disk:", len(back["shots"]), "shots")
