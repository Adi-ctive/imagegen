r"""Builds the job files for Dishaara's art. Run: .venv\Scripts\python dishaara_jobs.py
Prompts describe each real landmark's known shape, so the art is stylised but not wrong.
"""
import json

STYLE = "storybook gouache illustration, ink linework, painterly texture, Indian heritage travel poster"
NEG = ("text, letters, watermark, signature, handwriting, scribble, logo, people, crowd, faces, photo, photorealistic, 3d render, "
       "blurry, lowres, jpeg artifacts, deformed, extra towers, modern buildings, cars")

COVERS = {
    "gwalior-fort": "Gwalior Fort, long sandstone fortress walls along the top of a flat rocky hill, the Man Mandir palace with round towers crowned by small domed chhatris and turquoise and yellow tile bands, evening sky from indigo to orange",
    "fort-asi": "Gwalior Fort, long sandstone fortress walls along the top of a flat rocky hill, round bastion towers with domed chhatris, turquoise tile bands, evening sky from indigo to orange",
    "fort-asi-museum": "Hathi Pol, the elephant gate of Gwalior Fort, a massive Rajput sandstone gateway with a pointed arch between two round bastions topped by small domed chhatris, a stone elephant statue, blue tile accents, soft violet sky",
    "fort-gujari": "Gujari Mahal, a rectangular two storey sandstone palace with a long flat facade, rows of arched windows, small domed kiosks on the corners, a tall arched gateway, at the foot of a rocky hill, bright morning",
    "fort-state-palaces": "Man Mandir palace, a long sandstone palace wall with tall round towers crowned by small domed chhatris, bands of turquoise and yellow glazed tiles, on the edge of a cliff, lavender dusk sky",
    "sas-bahu": "a carved sandstone Hindu temple shaped as a stepped pyramid of three storeys of pillared balconies with a flat top, a smaller similar temple beside it, intricate carvings, peach evening sky",
    "teli-ka-mandir": "a very tall narrow rectangular stone Hindu temple tower with a rounded barrel vaulted roof ridge on top like an upturned boat, carved arched niches on the walls, alone on a fort plateau, soft teal sky",
    "gurudwara-data-bandi-chhod": "Gurudwara Data Bandi Chhod in Gwalior, a white marble Sikh gurudwara with a golden dome and small golden domes at the corners, a saffron Nishan Sahib flag, clear pale blue sky, peaceful",
    "jai-vilas": "Jai Vilas Palace, a long white European style palace, three storeys of Italianate columns and arched windows, flat roofline with balustrades, manicured lawn, soft blue sky with pink clouds",
    "tansen-tomb": "the tomb of Tansen, a small Mughal stone tomb with a single dome and slender pillars on a square platform, a large tamarind tree beside it, green garden, fresh morning light",
    "ghaus-tomb": "the tomb of Mohammad Ghaus, a large square Mughal sandstone tomb with a big central dome, hexagonal corner towers topped by small domed kiosks, carved stone lattice screens, purple evening sky",
    "suraj-kund": "Suraj Kund, a rectangular ancient stepped stone water tank, stone steps going down on all four sides to still blue green water, old stone walls around it on a fort plateau, warm sunny sky",
    "sun-temple": "a red sandstone Hindu temple built as a giant stone chariot of the sun god, huge carved stone wheels along its base, carved stone horses at the front pulling it, bright orange sunrise sky",
}

# Things the model adds by habit that the real place does not have.
NOT_THERE = {
    "sas-bahu": "tall spire, shikhara, pointed tower, dome",
    "teli-ka-mandir": "dome, onion dome, minaret, spire, mughal",
    "fort-asi-museum": "conical roof, european castle, spire",
    "fort-gujari": "large central dome",
    "fort-state-palaces": "large central dome",
    "jai-vilas": "dome, pink building",
    "suraj-kund": "river, lake, mountains",
    "sun-temple": "live horses, animals",
}
# Covers that failed the first check: try several seeds plus versions guided by the code art's shape.
REDO = list(NOT_THERE) + ["fort-asi"]

BANNERS = {
    "dusk": "a hilltop sandstone fort silhouette at dusk across a wide horizon, indigo sky fading to orange, birds",
    "marigold": "strings of orange and yellow marigold flowers hanging as a festive toran garland across a cream background, mango leaves",
    "monsoon": "monsoon rain over stone steps of an old water tank, green hills, grey blue clouds, reflections",
    "diwali": "Diwali night with glowing paper lanterns and rows of clay diyas, deep maroon and gold, warm bokeh",
    "peacock": "a peacock with its tail spread in a lush Mughal garden, teal and emerald, ornamental foliage",
    "stars": "a sandstone fort on a hill under a starry indigo night sky, glowing windows, crescent moon",
}

AVATARS = {
    "peacock": "an Indian peacock head and fanned tail feathers",
    "lotus": "a pink lotus flower on a lily pad",
    "diya": "a lit clay diya oil lamp with a warm flame",
    "elephant": "a friendly decorated Indian elephant with painted forehead",
    "tabla": "a pair of tabla drums",
    "kite": "a colourful Indian paper kite flying with its string",
    "tiger": "a friendly Indian tiger face",
    "fort": "a sandstone fort tower with a domed chhatri and a saffron flag",
}


def write(name, jobs, model="dreamshaper-xl"):
    json.dump({"model": model, "style": STYLE, "negative": NEG, "jobs": jobs},
              open(name, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print(name, len(jobs))


# Covers are 2:1 (the app crops them to fit). Drawn from the prompt alone: in the trial these beat the SVG repaints.
covers = []
for pid, p in COVERS.items():
    job = {"out": f"out/covers/{pid}.png", "prompt": p, "w": 1280, "h": 640, "seed": 11}
    if pid in NOT_THERE:
        job["negative"] = NOT_THERE[pid] + ", " + NEG
    covers.append(job)
write("jobs_covers.json", covers)

banners = [{"out": f"out/banners/{k}.png", "prompt": v, "w": 1536, "h": 512, "seed": 5} for k, v in BANNERS.items()]
write("jobs_banners.json", banners)

avatars = [{"out": f"out/avatars/{k}.png", "prompt": f"{v}, centered round avatar icon, simple soft gradient background, bold friendly shapes",
            "w": 1024, "h": 1024, "seed": 3} for k, v in AVATARS.items()]
write("jobs_avatars.json", avatars)

redo = []
for pid in REDO:
    base = {"prompt": COVERS[pid], "w": 1280, "h": 640}
    if pid in NOT_THERE:
        base["negative"] = NOT_THERE[pid] + ", " + NEG
    for seed in (23, 37, 51):
        redo.append({**base, "out": f"out/redo/{pid}__s{seed}.png", "seed": seed})
    redo.append({**base, "out": f"out/redo/{pid}__svg.png", "svg": f"svg/covers/{pid}.svg", "strength": 0.8, "seed": 11})
write("jobs_redo.json", redo)

# Second pass for banners and avatars that failed the check.
FIX_B = {
    "monsoon": ("heavy monsoon rain falling on wide stone ghat steps leading down to a river, small stone shrines on the ghats, green hills, dark grey blue clouds, rain streaks", "sunny, castle"),
    "stars": ("an Indian sandstone hill fort with round bastions and small domed chhatris under a starry indigo night sky, glowing windows, crescent moon", "conical roof, spire, european castle, turret"),
}
FIX_A = {
    "diya": ("a single small clay diya oil lamp with one small teardrop flame, warm glow, centered round avatar icon, simple soft gradient background", "big flame, fire, candle, two flames"),
    "tabla": ("an Indian tabla pair: one small tall wooden drum and one larger round metal bass drum side by side, black circles on the drum heads, centered round avatar icon, simple soft gradient background", "three drums, conga, bongo"),
    "kite": ("a diamond shaped Indian paper patang kite with a small tail flying in a blue sky with its string, bright colours, centered round avatar icon", "hot air balloon, parachute, umbrella"),
}
fix = []
for k, (p, n) in FIX_B.items():
    for seed in (5, 19, 33):
        fix.append({"out": f"out/fix/banner_{k}__s{seed}.png", "prompt": p, "negative": n + ", " + NEG, "w": 1536, "h": 512, "seed": seed})
for k, (p, n) in FIX_A.items():
    for seed in (3, 17, 29):
        fix.append({"out": f"out/fix/avatar_{k}__s{seed}.png", "prompt": p, "negative": n + ", " + NEG, "w": 1024, "h": 1024, "seed": seed})
write("jobs_fix.json", fix)


# Indore covers (23 Oct). Prompts describe each real building; markets allow crowds.
INDORE = {
    "rajwada": ("Rajwada palace in Indore, a tall seven storey Holkar gateway palace facade, lower storeys of stone and upper storeys of wood with rows of small windows and balconies, a huge arched entrance, old city square, warm evening light", None),
    "lal-bagh": ("Lal Bagh Palace in Indore, a grand three storey European renaissance style palace with columns, arched windows and balustrades, ornate iron gates, lawns, soft morning light", "dome, mughal"),
    "central-museum": ("an old colonial era museum building in Indore with an arched verandah facade, ancient carved stone sculptures standing in the garden in front, calm afternoon", None),
    "sarafa": ("Sarafa Bazaar night food market in Indore, a narrow old city lane with closed jewellery shop shutters, rows of street food stalls glowing with warm lamps, steam, silhouettes of visitors, night", "daylight"),
    "kanch-mandir": ("interior of a Jain temple completely covered in mirrors and coloured glass mosaic, glittering reflections, ornate glass ceiling and pillars", None),
    "khajrana": ("a white and saffron Hindu temple with a carved spire, marigold garlands, saffron flags, clay lamps, early morning", None),
    "bada-ganpati": ("an old city Hindu temple with an orange painted facade, a tall arched entrance, saffron flags and marigold garlands, morning", None),
    "annapurna": ("a South Indian style Hindu temple gateway tower with tiers of colourful sculpted figures, four elephant statues at the entrance, bright daylight", None),
    "krishnapura-chhatri": ("Krishnapura Chhatris in Indore, ornate Maratha style stone cenotaphs with tall pointed spires and carved pillared halls on the bank of the Khan river, reflections in the water, evening", "dome"),
    "56-dukan": ("a busy modern food street in Indore lined with many small food shops with bright signboards, evening lights, street food, silhouettes of people", "daylight"),
}
crowd_ok = {"sarafa", "56-dukan"}
indore = []
for pid, (prompt, extra) in INDORE.items():
    neg = NEG.replace("people, crowd, faces, ", "") if pid in crowd_ok else NEG
    for seed in (11, 23, 37):
        indore.append({"out": f"out/indore/{pid}__s{seed}.png", "prompt": prompt, "negative": (extra + ", " if extra else "") + neg, "w": 1280, "h": 640, "seed": seed})
write("jobs_indore.json", indore)


# New non-heritage places (23 Oct) and an Annapurna retry with statues, not live elephants.
EXTRA = {
    "annapurna": ("a South Indian style Hindu temple gateway tower with tiers of colourful sculpted figures, carved stone elephant sculptures standing on pedestals at the entrance, bright daylight", "live elephant, animals, people"),
    "light-sound-show": ("a sandstone hill fort palace at night lit by coloured spotlights in purple and gold, beams of light on the walls, audience silhouettes seated in the foreground, stars", "daylight"),
    "tighra-dam": ("a wide calm reservoir lake behind a stone dam wall, low green hills, small boats, picnic spot, soft afternoon", None),
    "db-city-mall": ("a modern shopping mall building with glass facade and bright signboards, people walking, evening city lights", None),
    "phool-bagh": ("a green city park with flower beds, old trees and walking paths, morning", None),
    "phoenix-citadel": ("a large modern shopping mall with a glass atrium, escalators and bright shop fronts, lively evening", None),
    "treasure-island": ("a modern city shopping mall on a busy road with glass facade and lights, evening traffic", None),
    "meghdoot-garden": ("a landscaped city garden with fountains, lawns and flower beds, families relaxing, evening light", None),
    "mrignayani": ("a handicrafts emporium interior with colourful handwoven saris, Chanderi and Maheshwari fabrics, brass crafts and dolls on shelves", None),
    "gulawat-lotus-valley": ("a lake full of pink lotus flowers and green lotus leaves with a long narrow bridge across the water, morning mist", None),
    "ralamandal": ("a dry deciduous forest on a hill with a winding trekking trail, deer, an old hunting lodge on the hilltop in the distance", None),
    "patalpani": ("a tall waterfall plunging into a deep green gorge, monsoon season, lush cliffs, mist", None),
    "choral-dam": ("a quiet reservoir surrounded by forested hills, calm water, a small dam wall, golden hour", None),
}
people_ok = {"db-city-mall", "phoenix-citadel", "treasure-island", "meghdoot-garden", "light-sound-show"}
extra = []
for pid, (prompt, extra_neg) in EXTRA.items():
    neg = NEG.replace("people, crowd, faces, ", "") if pid in people_ok else NEG
    for seed in (11, 23):
        extra.append({"out": f"out/extra/{pid}__s{seed}.png", "prompt": prompt, "negative": (extra_neg + ", " if extra_neg else "") + neg, "w": 1280, "h": 640, "seed": seed})
write("jobs_extra.json", extra)
