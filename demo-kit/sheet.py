# Lays frames out on one sheet to look at. python3 sheet.py out.jpg cols frames...
import sys
from PIL import Image
out, cols, files = sys.argv[1], int(sys.argv[2]), sys.argv[3:]
ims = [Image.open(f).convert('RGB') for f in files]
w = 960 if ims[0].width > ims[0].height else 420
ims = [i.resize((w, round(i.height * w / i.width)), Image.LANCZOS) for i in ims]
rows = -(-len(ims) // cols); h = ims[0].height
sheet = Image.new('RGB', (cols * (w + 8) + 8, rows * (h + 8) + 8), (40, 40, 40))
for n, i in enumerate(ims): sheet.paste(i, (8 + (n % cols) * (w + 8), 8 + (n // cols) * (h + 8)))
sheet.save(out, quality=86); print(sheet.size)
