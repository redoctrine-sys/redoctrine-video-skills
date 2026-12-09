"""Round 4: prolog roll-call of the seven families + end-of-part memory map in family colours (rail R3)."""
import os
import paths
from PIL import Image, ImageDraw
from collage import *
from mockup import geo, world_cam, label
import mockup3 as m3
import rail2

PROLOG = [  # family, place, screen name — the place where each story 'lives' on the map
    ('A', (45.44, 12.33), 'Venice'), ('B', (41.01, 28.98), 'Constantinople'), ('C', (49.44, 1.10), 'Normandy'),
    ('D', (30.03, 31.23), 'Egypt'), ('E', (48.8, 109.5), 'The steppe'), ('F', (30.25, 120.17), 'Song China'),
    ('G', (43.72, 10.40), 'Pisa')]
OFFS = {'A': [(-150, -40), (-170, -60)], 'B': [(20, 4), (20, 22)], 'C': [(-200, -26), (-190, -50)], 'D': [(-60, 26), (-150, 24)],
        'E': [(16, -30), (16, 8)], 'F': [(16, 6), (-170, 20)], 'G': [(-190, 20), (-200, 40)]}


def pin(c, p, col, big=True):
    d = ImageDraw.Draw(c); r = 11 if big else 5
    d.ellipse([p[0] - r - 3, p[1] - r - 3, p[0] + r + 3, p[1] + r + 3], fill=(252, 246, 232))
    d.ellipse([p[0] - r, p[1] - r, p[0] + r, p[1] + r], fill=col)


def ftag(k, place, seed):
    name, full, col = rail2.FAM[k]
    f1, f2 = font('sans_b', 12), font('elite', 11)
    w = int(max(ImageDraw.Draw(Image.new('RGB', (1, 1))).textlength(full, font=f1), ImageDraw.Draw(Image.new('RGB', (1, 1))).textlength(place.upper(), font=f2))) + 20
    im = Image.new('RGBA', (w, 38), PAPER + (255,)); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 5, 38], fill=col)
    d.text((12, 3), full, font=f1, fill=col); d.text((12, 20), place.upper(), font=f2, fill=INK)
    return paper_piece(im, seed, edge=0, jag=1.2, angle=(seed % 5 - 2) * 0.7, edge_col=PAPER)


def p1():
    cam, c, L = world_cam(); L.block(0, 0, 400, 140)
    pts = {k: cam.to_screen(*geo(*ll)) for k, ll, _ in PROLOG}
    for k, p in pts.items():
        pin(c, p, rail2.fcol(k)); L.block(p[0] - 14, p[1] - 14, p[0] + 14, p[1] + 14)
    for i, (k, ll, place) in enumerate(PROLOG):
        L.place(c, ftag(k, place, 40 + i), pts[k], OFFS[k] + [(16, 16), (-120, 16)], max_dist=200)
    paste_tl(c, m3.card_with_family('1198–1210', ['Three continents.', 'One fall.'], '*', 41), 14, 10)
    rows = [('1198', 'Innocent III elected pope', 'A', 'other')]
    rail2.rail_fam(c, rows, 1198.05, 'R3')
    bottom(c, 'Three continents. One fall.', 'And a map remade.')
    label(c, 'P1 · PROLOG · ROLL-CALL OF THE SEVEN STORIES')
    return c


MEM = [('A', 41.90, 12.50), ('A', 49.40, 3.80), ('A', 45.44, 12.33), ('A', 44.12, 15.23), ('D', 30.05, 31.25), ('C', 45.78, 1.06),
       ('C', 49.10, 1.45), ('C', 48.85, 2.35), ('C', 46.79, 0.19), ('G', 43.72, 10.40), ('G', 30.03, 31.23), ('D', 33.27, 35.20),
       ('D', 34.35, 62.20), ('F', 13.90, 109.0), ('E', 47.5, 105.0), ('C', 49.24, 1.40)]


def p2():
    cam, c, L = world_cam(); L.block(0, 0, 400, 140)
    for k, la, lo in MEM:
        p = cam.to_screen(*geo(la, lo)); pin(c, p, rail2.fcol(k), big=False)
    a = cam.to_screen(*geo(41.01, 28.98)); m3.anchor(c, L, cam, 'intact', label_on=False)
    # cluster captions: one per family, placed at the family's centre of mass
    for k in 'ACDEFG':
        ps = [cam.to_screen(*geo(la, lo)) for kk, la, lo in MEM if kk == k]
        cx, cy = sum(p[0] for p in ps) / len(ps), sum(p[1] for p in ps) / len(ps)
        name, full, col = rail2.FAM[k]
        L.place(c, tag(f'{name}', 50 + ord(k), 11, bg=col, angle=-1), (cx, cy), [(-40, 18), (16, -30), (-120, -30), (16, 14)], max_dist=150)
    paste_tl(c, m3.card_with_family('1198 – MAR 1204', ['Before the fall:', 'six stories already moving.'], '*', 43), 14, 10)
    rows = [('13 Mar 1203', 'Ghiyath dies at Herat', 'D', 'other'), ('1203', 'Khmer annex Champa', 'F', 'other'),
            ('Autumn 1203', 'Temujin destroys the Kereit', 'E', 'battle'), ('6 Mar 1204', 'Château Gaillard falls', 'C', 'battle')]
    rail2.rail_fam(c, rows, 1204.2, 'R3')
    bottom(c, 'By March 1204, the bargain was dead —', 'and the city had still not fallen.')
    label(c, 'P2 · END OF PART I · MEMORY MAP IN FAMILY COLOURS')
    return c


if __name__ == '__main__':
    for n, fn in (('p1', p1), ('p2', p2)):
        os.makedirs(paths.OUT, exist_ok=True); pth = paths.out(f'mockup4_{n}.png'); fn().convert('RGB').save(pth); print(pth)
