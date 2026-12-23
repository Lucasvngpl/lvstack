"""Render @lvhacks talking-head overlays (allenvert style, see REFERENCE.md "lvhacks talking-head style") as HEVC-alpha .mov files.

Usage: python3 lvhacks.py spec.json
spec = {"out": "<dir under ~/Movies>", "items": [
  {"kind": "icon", "name": "plug", "y": 0.182, "dur": 15.8, "file": "icon.mov"},
  {"kind": "pills", "labels": ["GitHub", "databases"], "at": [0, 0.63], "y": 0.74, "dur": 3.3, "file": "pills.mov"},
  {"kind": "card", "eyebrow": "MY PICK", "title": "Linear MCP", "chips": ["Tasks"], "logo": "logo.png", "y": 0.745, "dur": 6.6, "file": "card.mov"},
  {"kind": "title", "serif": "4 AI Concepts", "script": "before you graduate", "icon": "gradcap", "snow": true, "dur": 2.53, "file": "title.mov"},
  {"kind": "endcard", "eyebrow": "WANT THE RESOURCES?", "lead": "Comment", "word": "links", "card_at": 0.1, "snow": true, "dur": 5.9, "file": "end.mov"}]}
Each file is a full 1080x1920 frame (element centred at y; title and endcard are laid out full frame), so it goes in with addOverlay x 0.5, y 0.5, scale 1.
"""
import json, math, os, random, shutil, subprocess, sys, tempfile
from PIL import Image, ImageDraw, ImageFilter, ImageFont

FPS = 30
SS = 2  # supersample, then downscale
FONTS = os.path.expanduser('~/Movies/reels/lvhacks-style/fonts/')
JAKARTA = FONTS + 'PlusJakartaSans[wght].ttf'
MONO = '/System/Library/Fonts/SFNSMono.ttf'
SERIF, SCRIPT = FONTS + 'InstrumentSerif-Regular.ttf', FONTS + 'Yesteryear-Regular.ttf'
NEWS, NEWS_I = FONTS + 'Newsreader[opsz,wght].ttf', FONTS + 'Newsreader-Italic[opsz,wght].ttf'
TEAL, INK, CHIP = (63, 143, 126, 255), (17, 17, 17, 255), (241, 241, 243, 255)
YELLOW, GREEN, NAVY, PAPER = (252, 228, 0, 255), (38, 112, 91, 255), (27, 31, 42, 255), (248, 248, 244, 255)

# Line icons in a 24-unit box (lucide geometry): ('L', points) or ('A', cx, cy, r, deg0, deg1), drawn in this order.
ICONS = {
    'plug': [('L', [(9, 2), (9, 8)]), ('L', [(15, 2), (15, 8)]),
             ('L', [(6, 8), (18, 8), (18, 13)]), ('A', 14, 13, 4, 0, 90), ('L', [(14, 17), (10, 17)]),
             ('A', 10, 13, 4, 90, 180), ('L', [(6, 13), (6, 8)]), ('L', [(12, 17), (12, 22)])],
    'gradcap': [('L', [(2, 10), (12, 5.5), (22, 10), (12, 14.5), (2, 10)]), ('L', [(22, 10), (22, 16)]),
                ('L', [(6, 12.5), (6, 16)] + [(12 + 6 * math.cos(math.radians(a)), 16 + 3 * math.sin(math.radians(a))) for a in range(180, -1, -15)] + [(18, 12.5)])],
}


def font(path, size, wght=None):
    f = ImageFont.truetype(path, int(size))
    if wght:
        f.set_variation_by_axes([wght])
    return f


def text_tracked(d, xy, s, f, fill, track):
    x, y = xy
    for ch in s:
        d.text((x, y), ch, font=f, fill=fill)
        x += f.getlength(ch) + track
    return x


def tracked_len(s, f, track):
    return sum(f.getlength(c) for c in s) + track * (len(s) - 1)


def soft_shadow(size, box, radius, blur, alpha, dy):
    sh = Image.new('RGBA', size, (0, 0, 0, 0))
    x0, y0, x1, y1 = box
    ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + dy, x1, y1 + dy), radius, fill=(28, 22, 48, alpha))
    return sh.filter(ImageFilter.GaussianBlur(blur))


def pill(label):
    f = font(JAKARTA, 27 * SS, 700)
    w = int(tracked_len(label, f, -0.02 * 27 * SS) + 48 * SS)
    h = 67 * SS
    pad = 24 * SS
    im = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
    im.alpha_composite(soft_shadow(im.size, (pad, pad, pad + w, pad + h), h // 2, 8 * SS, 40, 4 * SS))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((pad, pad, pad + w, pad + h), h // 2, fill=(255, 255, 255, 255))
    cap = f.getbbox('H')
    text_tracked(d, (pad + 24 * SS, pad + (h - (cap[3] - cap[1])) / 2 - cap[1]), label, f, INK, -0.02 * 27 * SS)
    return im.resize((im.width // SS, im.height // SS), Image.LANCZOS), pad // SS


def card(eyebrow, title, chips, logo):
    W, H, m, r = 638 * SS, 248 * SS, 29 * SS, 18 * SS
    pad = 45 * SS
    im = Image.new('RGBA', (W + 2 * pad, H + 2 * pad), (0, 0, 0, 0))
    im.alpha_composite(soft_shadow(im.size, (pad, pad, pad + W, pad + H), r, 18 * SS, 70, 12 * SS))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((pad, pad, pad + W, pad + H), r, fill=(253, 253, 253, 255))
    t = H - 2 * m
    d.rounded_rectangle((pad + m, pad + m, pad + m + t, pad + m + t), 14 * SS, fill=(243, 243, 245, 255))
    if logo:
        lg = Image.open(logo).convert('RGBA')
        if lg.getpixel((0, 0))[3] == 255:  # QuickLook renders SVGs on white: recover alpha from the single brand colour
            rgb = lg.convert('RGB')
            brand = min(rgb.getdata(), key=sum)
            c = max(range(3), key=lambda k: 255 - brand[k])
            a = rgb.getchannel(c).point(lambda v: max(0, min(255, int((255 - v) * 255 / (255 - brand[c])))))
            lg = Image.new('RGBA', lg.size, brand + (255,))
            lg.putalpha(a)
        s = int(t * 0.46)
        lg = lg.resize((s, s), Image.LANCZOS)
        im.alpha_composite(lg, (pad + m + (t - s) // 2, pad + m + (t - s) // 2))
    x = pad + m + t + 34 * SS
    fe = font(MONO, 18 * SS)
    text_tracked(d, (x, pad + 52 * SS), eyebrow, fe, TEAL, 0.2 * 18 * SS)
    ft = font(JAKARTA, 42 * SS, 800)
    text_tracked(d, (x, pad + 82 * SS), title, ft, INK, -0.03 * 42 * SS)
    fc = font(MONO, 17 * SS)
    cx, cy, ch = x, pad + 160 * SS, 34 * SS
    for c in chips:
        w = int(fc.getlength(c) + 26 * SS)
        d.rounded_rectangle((cx, cy, cx + w, cy + ch), ch // 2, fill=CHIP)
        d.text((cx + 13 * SS, cy + ch / 2), c, font=fc, fill=(34, 34, 34, 255), anchor='lm')
        cx += w + 10 * SS
    return im.resize((im.width // SS, im.height // SS), Image.LANCZOS)


def entrance(el, i, n=5):
    """The reference's card/pill/tag entrance: blurred and ~12% small, rising into place, sharp by frame 5 (0.17s)."""
    p = 1 - (1 - min(1, i / n)) ** 3
    if p >= 1:
        return el, 0
    s = 0.88 + 0.12 * p
    e = el.resize((max(1, int(el.width * s)), max(1, int(el.height * s))), Image.LANCZOS)
    e = e.convert('RGBa').filter(ImageFilter.GaussianBlur(10 * (1 - p))).convert('RGBA')
    a = e.split()[3].point(lambda v: int(v * min(1, 0.55 + p)))
    e.putalpha(a)
    return e, int(16 * (1 - p))


def place(canvas, el, cx, cy, dy=0):
    canvas.alpha_composite(el, (int(cx - el.width / 2), int(cy - el.height / 2 + dy)))


def sample(segs, k):
    pts = []
    for s in segs:
        if s[0] == 'L':
            pts.append([(x * k, y * k) for x, y in s[1]])
        else:
            _, cx, cy, r, a0, a1 = s
            pts.append([((cx + r * math.cos(math.radians(a))) * k, (cy + r * math.sin(math.radians(a))) * k) for a in [a0 + (a1 - a0) * j / 12 for j in range(13)]])
    return pts


def draw_icon(d, name, cx, cy, size, progress, width):
    """Draw a line icon centred at (cx, cy) in a `size` box, its strokes revealed in order up to `progress` (0-1)."""
    k = size / 24
    polys = [[(cx + (x - 12) * k, cy + (y - 12) * k) for x, y in p] for p in sample(ICONS[name], 1)]
    lens = [sum(math.dist(p[j], p[j + 1]) for j in range(len(p) - 1)) for p in polys]
    left = sum(lens) * min(1, max(0, progress))
    for p, L in zip(polys, lens):
        if left <= 0:
            break
        q, acc = [p[0]], 0
        for a, b in zip(p, p[1:]):
            seg = math.dist(a, b)
            if acc + seg <= left:
                q.append(b); acc += seg
            else:
                f = (left - acc) / seg if seg else 0
                q.append((a[0] + (b[0] - a[0]) * f, a[1] + (b[1] - a[1]) * f)); acc = left
                break
        left -= L
        if len(q) > 1:
            d.line(q, fill='white', width=int(width), joint='curve')
        for x, y in (q[0], q[-1]):
            d.ellipse((x - width / 2, y - width / 2, x + width / 2, y + width / 2), fill='white')


def sparkle(d, x, y, r, alpha):
    star = [(x, y - r), (x + r * 0.22, y - r * 0.22), (x + r, y), (x + r * 0.22, y + r * 0.22),
            (x, y + r), (x - r * 0.22, y + r * 0.22), (x - r, y), (x - r * 0.22, y - r * 0.22)]
    d.polygon(star, fill=(255, 255, 255, int(255 * alpha)))


def twinkle(t, phase=0.0):
    return 0.5 + 0.5 * math.sin(2 * math.pi * (t / 1.3 + phase))


def snow(d, t, s, n=24, seed=7):
    """The reference's falling snow: small white dots drifting down with a slight sway, over the whole frame."""
    rnd = random.Random(seed)
    for _ in range(n):
        x0, y0 = rnd.uniform(0, 1080), rnd.uniform(0, 1920)
        v, r, amp, f, a = rnd.uniform(45, 100), rnd.uniform(2.2, 5), rnd.uniform(5, 14), rnd.uniform(0.25, 0.6), rnd.uniform(0.6, 0.95)
        y = (y0 + v * t) % 1980 - 30
        x = x0 + amp * math.sin(2 * math.pi * f * t + x0)
        d.ellipse(((x - r) * s, (y - r) * s, (x + r) * s, (y + r) * s), fill=(255, 255, 255, int(255 * a)))


def icon_frames(name, dur):
    W, H = 240, 160
    for i in range(int(round(dur * FPS))):
        t = i / FPS
        im = Image.new('RGBA', (W * SS, H * SS), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        draw_icon(d, name, W * SS / 2, H * SS / 2, 68 * SS, t / 0.4, 3.4 * SS)  # draws in over 0.4s, like his title tree
        a = min(1, max(0, (t - 0.3) / 0.2))  # sparkles twinkle in after the draw
        if a > 0:
            tw = twinkle(t)
            sparkle(d, W * SS / 2 - 58 * SS, H * SS / 2 - 20 * SS, (5 + 4 * tw) * SS, a)
            dx, dyy, dr = W * SS / 2 + 52 * SS, H * SS / 2 + 4 * SS, 3.2 * SS
            d.ellipse((dx - dr, dyy - dr, dx + dr, dyy + dr), fill=(255, 255, 255, int(255 * a * (0.35 + 0.65 * (1 - tw)))))
        yield im.resize((W, H), Image.LANCZOS)


def pixel_serif(text, cap=127.5, block=3.75, squeeze=0.88):
    """His title serif: heavy, pixelated. Instrument Serif drawn 1/block size with a 1px stroke, blown up nearest-neighbour."""
    f = ImageFont.truetype(SERIF, 200)
    hb = f.getbbox('H')
    f = ImageFont.truetype(SERIF, max(1, round(200 * cap / (hb[3] - hb[1]) / block)))
    bb = f.getbbox(text, stroke_width=1)
    im = Image.new('RGBA', (bb[2] - bb[0] + 4, bb[3] - bb[1] + 4), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((2 - bb[0], 2 - bb[1]), text, font=f, fill='white', stroke_width=1, stroke_fill='white')
    baseline = (2 - bb[1] + f.getmetrics()[0]) * block
    return im.resize((round(im.width * block * squeeze), round(im.height * block)), Image.NEAREST), baseline


def script_line(text, max_w):
    """His yellow script (Yesteryear), sized so 'Gifting Guide' would be his 193px tall, shrunk only to fit max_w."""
    f = ImageFont.truetype(SCRIPT, 400)
    bb = f.getbbox('Gifting Guide')
    size = 400 * 193.5 / (bb[3] - bb[1]) * SS
    f = ImageFont.truetype(SCRIPT, int(size))
    bb = f.getbbox(text)
    im = Image.new('RGBA', (bb[2] - bb[0] + 8 * SS, bb[3] - bb[1] + 8 * SS), (0, 0, 0, 0))
    ImageDraw.Draw(im).text((4 * SS - bb[0], 4 * SS - bb[1]), text, font=f, fill=YELLOW)
    s = min(1 / SS, max_w / im.width)
    return im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)


def title_frames(it):
    """Hook title: pixel serif line, yellow script line under it shifted right, a line icon drawing itself above, sparkles, snow."""
    serif, base = pixel_serif(it['serif'])
    sx0 = round(540 - serif.width / 2)
    sy0 = round(386 - base)  # his serif baseline sits at y 0.201
    script = script_line(it['script'], 0.9 * 1080)
    cx = min(647, 1040 - script.width / 2)  # his script is centred at x 0.6, under the serif's right half
    static = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
    static.alpha_composite(serif, (sx0, sy0))
    static.alpha_composite(script, (round(cx - script.width / 2), 381))
    stars = [(sx0 - 40, 330, 13, 0.0), (sx0 + serif.width + 28, 300, 12, 0.35), (cx + script.width / 2 - 40, 560, 14, 0.7), (700, 205, 9, 0.5)]
    for i in range(int(round(it['dur'] * FPS))):
        t = i / FPS
        im = Image.new('RGBA', (1080 * SS, 1920 * SS), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        if it.get('snow', True):
            snow(d, t, SS)
        draw_icon(d, it.get('icon', 'gradcap'), 540 * SS, 215 * SS, 124 * SS, (t - 0.13) / 0.6, 3.4 * SS)
        for x, y, r, ph in stars:
            sparkle(d, x * SS, y * SS, r * SS * (0.55 + 0.45 * twinkle(t, ph)), 0.95)
        im = im.resize((1080, 1920), Image.LANCZOS)
        im.alpha_composite(static)
        yield im


def var_font(path, size, **axes):
    f = ImageFont.truetype(path, int(size))
    f.set_variation_by_axes([axes['opsz' if 'ptical' in str(a['name']) else 'wght'] for a in f.get_variation_axes()])
    return f


def end_card(eyebrow, live, lead, word):
    W, H = 780 * SS, 186 * SS
    bg = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    ImageDraw.Draw(bg).rounded_rectangle((0, 0, W - 1, H - 1), 6 * SS, fill=PAPER)
    tx = Image.new('RGBA', (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(tx)
    fm = ImageFont.truetype(MONO, 23 * SS)
    cap = fm.getbbox('H')
    y0, tr = 31 * SS - cap[1], 0.12 * 23 * SS
    text_tracked(d, (35 * SS, y0), eyebrow, fm, NAVY, tr)
    lx = W - 39 * SS - tracked_len(live, fm, tr)
    text_tracked(d, (lx, y0), live, fm, GREEN, tr)
    dy = 31 * SS + (cap[3] - cap[1]) / 2
    d.ellipse((lx - 24 * SS, dy - 6 * SS, lx - 12 * SS, dy + 6 * SS), fill=GREEN)
    probe = var_font(NEWS, 200, opsz=72, wght=400)
    hb = probe.getbbox('H')
    size = 200 * 60 * SS / (hb[3] - hb[1])
    fn, fi = var_font(NEWS, size, opsz=72, wght=400), var_font(NEWS_I, size, opsz=72, wght=400)
    y = 80 * SS - fn.getbbox('H')[1]
    d.text((35 * SS, y), lead + ' ', font=fn, fill=NAVY)
    d.text((35 * SS + fn.getlength(lead + ' '), y), word, font=fi, fill=GREEN)
    return [im.resize((W // SS, H // SS), Image.LANCZOS) for im in (bg, tx)]


def endcard_frames(it):
    """His CTA: viewfinder brackets and snow appear, then a card wipes open left to right (8 frames) as its text fades in."""
    bg, tx = end_card(it['eyebrow'], it.get('live', 'LIVE'), it['lead'], it['word'])
    at = round(it.get('card_at', 0.1) * FPS)
    for i in range(int(round(it['dur'] * FPS))):
        t = i / FPS
        im = Image.new('RGBA', (1080 * SS, 1920 * SS), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        if it.get('snow', True):
            snow(d, t, SS, seed=11)
        for (x, y, sx, sy) in [(46, 152, 1, 1), (1034, 152, -1, 1), (46, 1498, 1, -1), (1034, 1498, -1, -1)]:
            d.line([(x * SS, (y + 69 * sy) * SS), (x * SS, y * SS), ((x + 69 * sx) * SS, y * SS)], fill='white', width=3 * SS)
        im = im.resize((1080, 1920), Image.LANCZOS)
        k = i - at
        if k >= 0:
            w = max(1, round(bg.width * (1 - (1 - min(1, (k + 1) / 8)) ** 1.6)))
            im.alpha_composite(bg.crop((0, 0, w, bg.height)), (150, 190))
            ta = min(1, max(0, (k - 2) / 4))
            if ta > 0:
                layer = tx.crop((0, 0, w, tx.height))
                layer.putalpha(layer.split()[3].point(lambda v: int(v * ta)))
                im.alpha_composite(layer, (150, 190))
        yield im


def pills_frames(labels, at, dur):
    els = [pill(l) for l in labels]
    gap = 12
    widths = [e.width - 2 * pad for e, pad in els]
    row = sum(widths) + gap * (len(els) - 1)
    W, H = row + 120, 67 + 70
    xs, x = [], 60
    for w in widths:
        xs.append(x + w / 2); x += w + gap
    n = int(round(dur * FPS))
    for i in range(n):
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0))
        for (e, _), cx, t0 in zip(els, xs, at):
            k = i - int(round(t0 * FPS))
            if k >= 0:
                el, dy = entrance(e, k)
                place(im, el, cx, H / 2, dy)
        if i >= n - 3:  # the row fades out over the last 3 frames
            im.putalpha(im.split()[3].point(lambda v: int(v * (n - i - 1) / 3)))
        yield im


def card_frames(item):
    el = card(item['eyebrow'], item['title'], item.get('chips', []), item.get('logo'))
    for i in range(int(round(item['dur'] * FPS))):
        im = Image.new('RGBA', el.size, (0, 0, 0, 0))
        e, dy = entrance(el, i)
        place(im, e, el.width / 2, el.height / 2, dy)
        yield im


def encode(frames, out, y):
    tmp = tempfile.mkdtemp()
    for i, f in enumerate(frames):
        full = Image.new('RGBA', (1080, 1920), (0, 0, 0, 0))
        place(full, f, 540, y * 1920)
        full.save(f'{tmp}/{i:04d}.png')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-framerate', str(FPS), '-i', f'{tmp}/%04d.png', '-c:v', 'hevc_videotoolbox',
                    '-alpha_quality', '0.9', '-tag:v', 'hvc1', '-pix_fmt', 'bgra', out], check=True)
    shutil.rmtree(tmp)
    print(out)


if __name__ == '__main__':
    spec = json.load(open(sys.argv[1]))
    out = os.path.expanduser(spec['out'])
    os.makedirs(out, exist_ok=True)
    for it in spec['items']:
        gen = {'icon': lambda: icon_frames(it['name'], it['dur']),
               'pills': lambda: pills_frames(it['labels'], it['at'], it['dur']),
               'card': lambda: card_frames(it),
               'title': lambda: title_frames(it),
               'endcard': lambda: endcard_frames(it)}[it['kind']]()
        encode(gen, os.path.join(out, it['file']), it.get('y', 0.5))
