"""Crop captures, draw red arrows/boxes, and make old-vs-new pictures.

Usage: python3 -I annotate.py spec.json CAPTURE_DIR OLD_DIR OUT_DIR
spec.json: {"gs-4.png": {"capture": "menu.jpg", "crop": [x0,y0,x1,y1],
            "arrows": [[x0,y0,x1,y1]], "boxes": [[x0,y0,x1,y1]]}}
All positions are pixels in the capture, before cropping. An arrow points at x1,y1.
Writes OUT_DIR/new/NAME and OUT_DIR/side-by-side/NAME. OLD_DIR is only read.
"""
import json, math, os, sys
from PIL import Image, ImageDraw

RED, K = (235, 62, 38), 4  # K: draw at 4x, then shrink, for smooth edges


def draw(im, arrows, boxes):
    mask = Image.new("L", (im.width * K, im.height * K), 0)
    d = ImageDraw.Draw(mask)
    for x0, y0, x1, y1 in arrows:
        a = math.atan2(y1 - y0, x1 - x0)
        bx, by = x1 - 22 * math.cos(a), y1 - 22 * math.sin(a)
        d.line([x0 * K, y0 * K, bx * K, by * K], fill=255, width=4 * K)
        d.polygon([(x1 * K, y1 * K)] + [
            ((bx + s * 10 * math.sin(a)) * K, (by - s * 10 * math.cos(a)) * K)
            for s in (1, -1)], fill=255)
    for b in boxes:
        d.rounded_rectangle([v * K for v in b], 8 * K, outline=255, width=4 * K)
    im.paste(RED, (0, 0), mask.resize(im.size, Image.LANCZOS))
    return im


def pair(old, new):
    w, g = 1000, 30
    a, b = [i.resize((w, round(i.height * w / i.width)), Image.LANCZOS) for i in (old, new)]
    c = Image.new("RGB", (w + 2 * g, a.height + b.height + 5 * g), "white")
    d, y = ImageDraw.Draw(c), g
    for i, colour in ((a, (170, 30, 20)), (b, (20, 120, 50))):  # red = old, green = new
        d.rectangle((g - 4, y - 4, g + w + 3, y + i.height + 3), outline=colour, width=4)
        c.paste(i, (g, y))
        y += i.height + 2 * g
    return c


def main(spec, captures, old, out):
    for sub in ("new", "side-by-side"):
        os.makedirs(os.path.join(out, sub), exist_ok=True)
    for name, s in json.load(open(spec)).items():
        im = Image.open(os.path.join(captures, s["capture"])).convert("RGB")
        x0, y0, x1, y1 = s["crop"]
        if not (0 <= x0 < x1 <= im.width and 0 <= y0 < y1 <= im.height):
            sys.exit(f"{name}: crop {s['crop']} is outside the {im.size} capture")
        im = draw(im, s.get("arrows", []), s.get("boxes", [])).crop((x0, y0, x1, y1))
        im.save(os.path.join(out, "new", name))
        pair(Image.open(os.path.join(old, name)).convert("RGB"), im).save(
            os.path.join(out, "side-by-side", name))
        print(name, im.size)


if __name__ == "__main__":
    if len(sys.argv) != 5:
        sys.exit(__doc__)
    main(*sys.argv[1:])
