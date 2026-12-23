"""Turn an archify SVG export into a post exhibit: keep archify's native GitHub style by default
(JetBrains Mono must be installed), crop to the diagram and add an action title, subtitle and note
in Inter, matching style/exhibits.py. --recolor maps it to the AI Playbooks palette instead.
DECISION: recolor by hue family and keep each color's lightness, so archify's layout and
contrast survive while the palette becomes ours (blue = main path, amber = decision gate,
neutral greys = context)."""
import colorsys, re, sys, io, argparse
import cairosvg
from PIL import Image, ImageDraw, ImageFont

BLUE_H, AMBER_H = 216/360, 36/360
INK, SUB = (26, 26, 26), (95, 99, 104)

def remap(hexstr: str) -> str:
    r, g, b = (int(hexstr[i:i+2], 16)/255 for i in (1, 3, 5))
    h, l, s = colorsys.rgb_to_hls(r, g, b)
    deg = h*360
    if s < 0.18 or l < 0.15:                       # neutrals and near-black text
        if l < 0.2: return "#1A1A1A"
        if l > 0.93: return "#FFFFFF"                # page and lane fills become white
        return "#%02X%02X%02X" % tuple(int(v*255) for v in colorsys.hls_to_rgb(45/360, l, 0.06))
    if deg >= 330 or deg < 20:                     # red, rose: decision gate
        nh, ns = AMBER_H, min(s, 0.75)
    else:                                          # green, cyan, purple, orange: main path
        nh, ns = BLUE_H, min(s, 0.72)
    return "#%02X%02X%02X" % tuple(int(v*255) for v in colorsys.hls_to_rgb(nh, l, ns))

def restyle(svg: str, bg: str = "#FFFFFF") -> str:
    svg = re.sub(r"#[0-9A-Fa-f]{6}\b", lambda m: remap(m.group(0)), svg)
    svg = re.sub(r"font-family\s*:\s*[^;\"]+", "font-family: Inter", svg)
    svg = re.sub(r'font-family="[^"]+"', 'font-family="Inter"', svg)
    return svg

def font(w: str, size: int) -> ImageFont.FreeTypeFont:
    return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf", size)

def compose(svg_path: str, out: str, title: str, subtitle: str, note: str, width: int = 2000, native: bool = True) -> None:
    svg = open(svg_path, encoding="utf-8").read()
    if not native: svg = restyle(svg)
    png = cairosvg.svg2png(bytestring=svg.encode(), output_width=width-160, background_color="white")
    body = Image.open(io.BytesIO(png)).convert("RGB")
    from PIL import ImageChops
    bg = body.getpixel((2, 2))
    box = ImageChops.difference(body, Image.new("RGB", body.size, bg)).getbbox()
    pad = 40
    if box: body = body.crop((max(box[0]-pad, 0), max(box[1]-pad, 0), min(box[2]+pad, body.width), min(box[3]+pad, body.height)))
    top, bottom = 210, 90
    canvas = Image.new("RGB", (width, body.height+top+bottom), "white")
    d = ImageDraw.Draw(canvas)
    d.text((80, 70), title, font=font("SemiBold", 46), fill=INK)
    d.text((80, 140), subtitle, font=font("Regular", 30), fill=SUB)
    canvas.paste(body, (80, top))
    d.text((80, body.height+top+30), note, font=font("Regular", 24), fill=SUB)
    canvas.save(out)

if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("svg"); a.add_argument("out"); a.add_argument("--title"); a.add_argument("--subtitle", default="")
    a.add_argument("--note", default=""); a.add_argument("--recolor", action="store_true", help="map to the AI Playbooks palette instead of archify native style")
    x = a.parse_args(); compose(x.svg, x.out, x.title, x.subtitle, x.note, native=not x.recolor)
