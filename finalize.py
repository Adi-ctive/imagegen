"""Copies the checked picks into the app as small WebP files. Run: .venv\\Scripts\\python finalize.py
Every pick here was looked at against the real place (or object) before it was listed.
"""
import os

from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
APP = r"C:\projects\Argus\app\public\art"

COVERS = {
    "gwalior-fort": "out/covers/gwalior-fort.png",
    "fort-asi": "out/redo/fort-asi__s23.png",
    "fort-asi-museum": "out/redo/fort-asi-museum__s37.png",
    "fort-gujari": "out/redo/fort-gujari__s37.png",
    "fort-state-palaces": "out/redo/fort-state-palaces__s23.png",
    "sas-bahu": "out/redo/sas-bahu__s37.png",
    "teli-ka-mandir": "out/redo/teli-ka-mandir__s37.png",
    "gurudwara-data-bandi-chhod": "out/covers/gurudwara-data-bandi-chhod.png",
    "jai-vilas": "out/redo/jai-vilas__s37.png",
    "tansen-tomb": "out/covers/tansen-tomb.png",
    "ghaus-tomb": "out/covers/ghaus-tomb.png",
    "suraj-kund": "out/redo/suraj-kund__s23.png",
    "sun-temple": "out/redo/sun-temple__svg.png",
    # Indore (23 Oct)
    "rajwada": "out/indore/rajwada__s37.png",
    "lal-bagh": "out/indore/lal-bagh__s23.png",
    "central-museum": "out/indore/central-museum__s23.png",
    "sarafa": "out/indore/sarafa__s11.png",
    "kanch-mandir": "out/indore/kanch-mandir__s11.png",
    "khajrana": "out/indore/khajrana__s11.png",
    "bada-ganpati": "out/indore/bada-ganpati__s23.png",
    "krishnapura-chhatri": "out/indore/krishnapura-chhatri__s11.png",
    "56-dukan": "out/indore/56-dukan__s11.png",
    # Beyond heritage (23 Oct). Not used: annapurna (live elephants, not statues), choral-dam (Himalayan pines).
    "light-sound-show": "out/extra/light-sound-show__s11.png",
    "tighra-dam": "out/extra/tighra-dam__s23.png",
    "db-city-mall": "out/extra/db-city-mall__s23.png",
    "phool-bagh": "out/extra/phool-bagh__s11.png",
    "phoenix-citadel": "out/extra/phoenix-citadel__s23.png",
    "treasure-island": "out/extra/treasure-island__s11.png",
    "meghdoot-garden": "out/extra/meghdoot-garden__s11.png",
    "mrignayani": "out/extra/mrignayani__s11.png",
    "gulawat-lotus-valley": "out/extra/gulawat-lotus-valley__s23.png",
    "ralamandal": "out/extra/ralamandal__s23.png",
    "patalpani": "out/extra/patalpani__s23.png",
    # Stamps for every remaining place (28 Oct), each checked by eye. Annapurna s23 has no live elephants.
    "abul-fazal-tomb": "out/stamps/abul-fazal-tomb__s11.png",
    "annapurna": "out/stamps/annapurna__s23.png",
    "assi-khamba-bawri": "out/stamps/assi-khamba-bawri__s11.png",
    "bateshwar": "out/stamps/bateshwar__s11.png",
    "bhim-janmabhoomi": "out/stamps/bhim-janmabhoomi__s23.png",
    "bijasan-mata": "out/stamps/bijasan-mata__s11.png",
    "chaturbhuj-temple": "out/stamps/chaturbhuj-temple__s23.png",
    "choral-dam": "out/stamps/choral-dam__s23.png",
    "gandhi-hall": "out/stamps/gandhi-hall__s23.png",
    "geoscience-museum": "out/stamps/geoscience-museum__s23.png",
    "ghatigaon": "out/stamps/ghatigaon__s11.png",
    "gohad-fort": "out/stamps/gohad-fort__s23.png",
    "gommatgiri": "out/stamps/gommatgiri__s11.png",
    "gopachal": "out/stamps/gopachal__s23.png",
    "gwalior-zoo": "out/stamps/gwalior-zoo__s23.png",
    "indore-zoo": "out/stamps/indore-zoo__s23.png",
    "italian-garden": "out/stamps/italian-garden__s37.png",
    "jam-gate": "out/stamps/jam-gate__s23.png",
    "maharaj-bada": "out/stamps/maharaj-bada__s23.png",
    "mitaoli": "out/stamps/mitaoli__s37.png",
    "moti-mahal": "out/stamps/moti-mahal__s23.png",
    "pitra-parvat": "out/stamps/pitra-parvat__s11.png",
    "rani-samadhi": "out/stamps/rani-samadhi__s23.png",
    "regional-park": "out/stamps/regional-park__s11.png",
    "sarafa-gwalior": "out/stamps/sarafa-gwalior__s11.png",
    "scindia-chhatris": "out/stamps/scindia-chhatris__s23.png",
    "sirpur-lake": "out/stamps/sirpur-lake__s23.png",
    "padavali": "out/stamps/padavali__s61.png",  # no animals: earlier tries drew live elephants
    "sarod-ghar": "out/stamps/sarod-ghar__s73.png",
    "baija-taal": "out/stamps/baija-taal__s23.png",  # added after the 28 Oct field visit  # the building: every try at a sarod drew a guitar
}
BANNERS = {
    "dusk": "out/banners/dusk.png",
    "marigold": "out/banners/marigold.png",
    "monsoon": "out/fix/banner_monsoon__s5.png",
    "diwali": "out/banners/diwali.png",
    "peacock": "out/banners/peacock.png",
    "stars": "out/fix/banner_stars__s19.png",
}
# No tabla: every try drew western drums, so the app keeps the drawn one.
AVATARS = {
    "peacock": "out/avatars/peacock.png",
    "lotus": "out/avatars/lotus.png",
    "diya": "out/fix/avatar_diya__s17.png",
    "elephant": "out/avatars/elephant.png",
    "kite": "out/fix/avatar_kite__s17.png",
    "tiger": "out/avatars/tiger.png",
    "fort": "out/avatars/fort.png",
}


def save(group, name, src, width, trim):
    im = Image.open(os.path.join(HERE, src)).convert("RGB")
    # The model sometimes scribbles a fake signature along the bottom edge.
    im = im.crop((0, 0, im.width, int(im.height * (1 - trim))))
    im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    os.makedirs(os.path.join(APP, group), exist_ok=True)
    out = os.path.join(APP, group, name + ".webp")
    im.save(out, "WEBP", quality=80, method=6)
    return os.path.getsize(out)


total = 0
for k, v in COVERS.items():
    total += save("covers", k, v, 1024, 0.06)
for k, v in BANNERS.items():
    total += save("banners", k, v, 1200, 0.04)
for k, v in AVATARS.items():
    total += save("avatars", k, v, 384, 0)
print(f"{len(COVERS)} covers, {len(BANNERS)} banners, {len(AVATARS)} avatars, {total / 1e6:.2f} MB")
