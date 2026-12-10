"""Family-aware rail variants (round 4). Rows: (date, label, fam, kind, t_year).
R1 strip label · R2 lanes (no threads) · R3 family tracker · R4 tracker + branched pointer."""
import json, os, re
import paths
from PIL import Image, ImageDraw
from collage import *

# harmonised with the map: B = Byzantine purple, C = Angevin blue, D = Ayyubid gold; A own hue.
# B2 (Opus review Song v2, 2026-12-09): F = hijau Song (34,110,60) — pink lama (176,64,118)
# menyesatkan di sebelah wash Sena; E = umber Kerait/Naiman (150,98,58) — zaitun lama
# (88,110,52) hanya ~12 dE dari hijau F. G = slate.
FAM = {'A': ('THE CRUSADE', 'THE ROAD TO CONSTANTINOPLE', (140, 28, 40)),
       'B': ('BYZANTIUM', 'BYZANTIUM IN PIECES', (122, 52, 132)),
       'C': ('LATIN KINGS', 'KINGS OF LATIN EUROPE', (46, 92, 168)),
       'D': ('ISLAMIC WORLD', 'THE ISLAMIC WORLD', (214, 152, 32)),
       'E': ('STEPPE', 'STORM ON THE STEPPE', (150, 98, 58)),
       'F': ('EAST ASIA', 'EAST AND SOUTH ASIA', (34, 110, 60)),
       'G': ('IDEAS', 'IDEAS AND TRADE', (84, 104, 118)),
       '-': ('', '', (150, 144, 134))}
ORDER = 'ABCDEFG'
# family map of the episode's event inventory (records: tanggal, keluarga A–G or '-', tier 'rel' | 'kolase-narasi' | 'panel …')
_FP = paths.FAMILIES
EV = json.load(open(_FP, encoding='utf-8')) if os.path.exists(_FP) else []   # absent -> tracker draws rows without ticks


def yr(s):
    m = re.search(r'1[12]\d\d', s); y = int(m.group()) if m else 1204
    for i, mo in enumerate(['Jan', 'Feb', 'Mar', 'Apr', 'Mei', 'Jun', 'Jul', 'Agu', 'Sep', 'Okt', 'Nov', 'Des']):
        if re.search(r'\b' + mo, s.split(str(y))[0]): return y + i / 12
    return y + 0.5


def fcol(k): return FAM[k][2]


SX_OFF = 20


def _strip(canvas, y, row, tx, with_family):
    date, label, fam, kind = row[:4]
    hh = 58 if with_family else 46
    strip = Image.new('RGBA', (W - RAIL_X + 6, hh), TERRA + (255,))
    sd = ImageDraw.Draw(strip)
    sd.rectangle([10, 6, 14, hh - 6], fill=fcol(fam))
    yy = 6
    if with_family:
        f = font('sans_b', 10)
        tw = sd.textlength(FAM[fam][0], font=f)
        sd.rectangle([tx - RAIL_X + 4, 6, tx - RAIL_X + 12 + tw, 19], fill=fcol(fam))
        sd.text((tx - RAIL_X + 8, 6), FAM[fam][0], font=f, fill=(252, 246, 232))
        yy = 21
    sd.text((tx - RAIL_X + 6, yy), date.upper(), font=font('elite', 14), fill=(252, 242, 222))
    sd.text((tx - RAIL_X + 6, yy + 19), label, font=font('sans_m', 12), fill=(252, 242, 222))
    p = paper_piece(strip, 77, edge=0, jag=1.6, angle=1.2, edge_col=TERRA)
    canvas.alpha_composite(p, (RAIL_X - 20, int(y - p.height / 2)))
    return p.height


def _ring_node(canvas, kind, x, y, col, big):
    d = ImageDraw.Draw(canvas)
    r = 14 if big else 9
    d.ellipse([x - r, y - r, x + r, y + r], fill=(252, 242, 222) if big else RAIL, outline=col, width=3)
    if kind == 'battle': mk_x(canvas, x, y, 7 if big else 4)
    elif kind == 'city': mk_square(canvas, x, y, 6 if big else 4)
    elif kind == 'capital': mk_star(canvas, x, y, 8 if big else 5)
    elif kind == 'wilayah':   # R6/K8: wilayah = titik krem 4 px (tanpa simbol legenda)
        d.ellipse([x - 2, y - 2, x + 1, y + 1], fill=(252, 242, 222))
    else: d.ellipse([x - 3, y - 3, x + 3, y + 3], fill=TXT if not big else INK)


def header(canvas, t, top=0):
    from mockup3 import phase_bar
    phase_bar(canvas, t)


def tracker(canvas, t, active, y0=60):
    """7 family rows: colour chip + short name + ticks for every directory event up to t (narrated = tall)."""
    d = ImageDraw.Draw(canvas)
    x0, x1 = RAIL_X + 98, W - 12
    rows_y = {}
    for i, k in enumerate(ORDER):
        y = y0 + i * 15
        rows_y[k] = y
        on = k == active
        if on: d.rectangle([RAIL_X + 6, y - 2, W - 6, y + 12], fill=(64, 55, 45))
        d.rectangle([RAIL_X + 10, y, RAIL_X + 18, y + 10], fill=fcol(k))
        d.text((RAIL_X + 23, y - 2), FAM[k][0], font=font('sans_b' if on else 'sans', 10), fill=TXT if on else (196, 182, 160))
        d.line([(x0, y + 5), (x1, y + 5)], fill=(110, 98, 82))
        for e in EV:
            if e['keluarga'] != k: continue
            ty = yr(e['tanggal'])
            if ty > t: continue
            x = x0 + (x1 - x0) * (ty - 1198) / 13
            tall = e['tier'] != 'rel'
            d.line([(x, y + (0 if tall else 3)), (x, y + (10 if tall else 7))], fill=fcol(k) if not on else (252, 242, 222), width=2 if tall else 1)
    xn = x0 + (x1 - x0) * (t - 1198) / 13
    d.line([(xn, y0 - 4), (xn, y0 + 7 * 15)], fill=TERRA, width=2)
    yb = y0 + 7 * 15 + 2
    d.line([(RAIL_X + 16, yb), (W - 16, yb)], fill=(168, 152, 128))
    return rows_y, yb


def rail_fam(canvas, rows, t, variant='R1'):
    lay = Image.new('RGBA', canvas.size, (0, 0, 0, 0))
    ImageDraw.Draw(lay).rectangle([RAIL_X, 0, W, MAP_H], fill=RAIL + (214,))
    canvas.alpha_composite(lay)
    header(canvas, t)
    active = rows[-1][2]
    list_top = 60
    rows_y = None
    if variant in ('R3', 'R4'):
        rows_y, list_top = tracker(canvas, t, active)
        list_top += 8
    lanes = variant == 'R2'
    if lanes:                                         # lane heads: seven coloured letters, no lines between nodes
        d = ImageDraw.Draw(canvas)
        for i, k in enumerate(ORDER):
            x = RAIL_X + 12 + i * 11
            d.rectangle([x - 4, 60, x + 4, 70], fill=fcol(k))
            d.text((x - 3, 71), k, font=font('sans_b', 9), fill=TXT)
        list_top = 88
    bottom_y = 588
    gap = 44
    n_fit = int((bottom_y - 22 - list_top - 10) / gap) + 1
    rows = rows[-n_fit:]
    ys = [bottom_y - 22 - gap * (len(rows) - 1 - i) for i in range(len(rows))]
    d = ImageDraw.Draw(canvas)
    for i, row in enumerate(rows):
        date, label, fam, kind = row[:4]
        y = ys[i]; active_row = i == len(rows) - 1
        if lanes:
            nx = RAIL_X + 12 + ORDER.index(fam) * 11
            tx = RAIL_X + 96
        else:
            nx = RAIL_X + SX_OFF; tx = nx + 18
        if active_row:
            h = _strip(canvas, y, row, tx, with_family=variant in ('R1', 'R3', 'R4'))
            if lanes:
                _ring_node(canvas, kind, nx, y, fcol(fam), True)
            else:
                _ring_node(canvas, kind, nx, y, fcol(fam), True)
            if variant == 'R4' and rows_y:            # branched pointer: elbow from the strip up to its family row
                fy = rows_y[fam] + 5
                bx = RAIL_X + 6
                pts = [(nx - 15, y), (bx, y), (bx, fy), (RAIL_X + 9, fy)]
                ink_path(canvas, pts, width=2, col=(252, 242, 222), dash=(4, 4), seed=5)
                dd = ImageDraw.Draw(canvas); dd.polygon([(RAIL_X + 10, fy - 4), (RAIL_X + 10, fy + 4), (RAIL_X + 15, fy)], fill=(252, 242, 222))
            d = ImageDraw.Draw(canvas)
            continue
        if not lanes:
            d.rectangle([RAIL_X + 4, y - 16, RAIL_X + 7, y + 16], fill=fcol(fam))
        _ring_node(canvas, kind, nx, y, fcol(fam), False)
        d = ImageDraw.Draw(canvas)
        d.text((tx, y - 17), date, font=font('sans_m', 13), fill=TXT)
        d.text((tx, y + 1), label, font=font('sans', 11), fill=TXT)
