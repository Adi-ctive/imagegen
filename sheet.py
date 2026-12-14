"""Contact sheet: sheet.py out.png file1 file2 ... (2 columns, labelled)."""
import sys
from PIL import Image, ImageDraw
out, files = sys.argv[1], sys.argv[2:]
W = 640
ims = [Image.open(f).convert("RGB") for f in files]
ims = [i.resize((W, int(i.height * W / i.width))) for i in ims]
rows = [ims[k:k + 2] for k in range(0, len(ims), 2)]
H = sum(max(i.height for i in r) + 22 for r in rows)
sheet = Image.new("RGB", (W * 2 + 10, H), "white")
y, n = 0, 0
d = ImageDraw.Draw(sheet)
for r in rows:
    for c, im in enumerate(r):
        sheet.paste(im, (c * (W + 10), y + 20))
        d.text((c * (W + 10) + 4, y + 4), files[n].split("/")[-1], fill="black")
        n += 1
    y += max(i.height for i in r) + 22
sheet.save(out)
