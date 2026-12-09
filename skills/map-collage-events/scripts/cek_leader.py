#!/usr/bin/env python3
"""Gerbang leader (2026-12-09, cacat Skipper f1650): tiap leader tag keluarga HARUS menyentuh
dot (cakram pin / anchor) DAN tag-nya, diukur dari PIKSEL frame hasil render — bukan dari
rumus geometri yang sama dengan penggambarnya.

Metode (per frame, per keluarga yang sudah tampil >= 0,5 dtk):
  1. render frame penuh; render ulang dengan leader dimatikan  -> selisih = piksel leader SEMUA;
  2. render ulang dengan HANYA leader keluarga itu               -> mask_f (piksel leader terlihat);
  3. render ulang tanpa gambar tag keluarga / tanpa gambar dot  -> jejak tag, jejak dot (selisih > 40);
  4. jarak terdekat mask_f -> jejak tag dan -> jejak dot harus <= TOL (2 px).
  Bila tidak ada leader (tag sudah menempel), jarak jejak tag -> jejak dot harus <= 3 px.
Exit 1 bila ada keluarga gagal. Jalankan dengan env render yang sama seperti anim_keluarga.py
(MC_WORK, MC_PROLOG_BASE, dst):
    python3 cek_leader.py [--frames 1650,900] [--simpan DIR]
"""
import os, sys
import numpy as np
from scipy.ndimage import distance_transform_edt
from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
_argv = sys.argv[:]; sys.argv = sys.argv[:1]
import anim_keluarga as A
sys.argv = _argv

TOL, TOL_NOLEADER, THR = 2.0, 3.0, 40
SEED = {f: 11 + 'ABCDEFG'.index(f) for f in 'ABCDEFG'}


def arr(im): return np.asarray(im.convert('RGB')).astype(np.int16)


def mask_diff(a, b): return (np.abs(a - b).max(axis=2) > THR)


def render(fi, only_seed=None, off_leader=False, skip_img=None):
    orig_leader, orig_paste = A.leader, A.paste_env
    def lead(c, dot, r, tag_xy, img, s, a, seed):
        if off_leader or (only_seed is not None and seed != only_seed): return None
        return orig_leader(c, dot, r, tag_xy, img, s, a, seed)
    def paste(c, img, x, y, s, a):
        if skip_img is not None and img is skip_img: return
        return orig_paste(c, img, x, y, s, a)
    A.leader, A.paste_env = lead, paste
    try: return A.frame(fi)
    finally: A.leader, A.paste_env = orig_leader, orig_paste


def dmin(mask, foot):
    if not mask.any() or not foot.any(): return float('inf')
    dt = distance_transform_edt(~foot)
    return float(dt[mask].min())


def cek_frame(fi, simpan=None):
    t = fi / A.FPS
    full = render(fi); base = arr(render(fi, off_leader=True))
    rows, fails = [], 0
    if simpan: full.save(os.path.join(simpan, f'leader_f{fi:04d}_penuh.png'))
    for fam in 'ABCDEFG':
        d = A.TILES[fam]
        t_in = A.ANCHOR_IN if fam == 'B' else d['t_in']
        if t < t_in + 0.5 or (fam != 'B' and d.get('t_out') is not None and t >= d['t_out']): continue
        dot_img = A.ANCHOR['intact'] if fam == 'B' else d['img']
        foot_tag = mask_diff(arr(render(fi, off_leader=True, skip_img=d['tag'])), base)
        foot_dot = mask_diff(arr(render(fi, off_leader=True, skip_img=dot_img)), base)
        m = mask_diff(arr(render(fi, only_seed=SEED[fam])), base)
        d_tag, d_dot = dmin(m, foot_tag), dmin(m, foot_dot)
        if m.sum() == 0:
            gap = dmin(foot_tag, foot_dot)
            ok = gap <= TOL_NOLEADER
            rows.append((fam, 'TANPA LEADER', 0, gap, gap, ok))
        else:
            ok = d_tag <= TOL and d_dot <= TOL
            rows.append((fam, 'leader', int(m.sum()), d_tag, d_dot, ok))
        fails += (not ok)
        if simpan:
            ov = np.asarray(full.convert('RGB')).copy(); ov[m] = (255, 0, 255)
            Image.fromarray(ov).save(os.path.join(simpan, f'leader_f{fi:04d}_{fam}_mask.png'))
    print(f'== frame {fi} (t={t:.2f}) ==')
    for fam, kind, n, dt_, dd_, ok in rows:
        print(f'  {fam}: {kind:12s} piksel={n:4d}  jarak->tag={dt_:5.2f}px  jarak->dot={dd_:5.2f}px  {"LOLOS" if ok else "GAGAL"}')
    return fails, len(rows)


if __name__ == '__main__':
    A.build()
    frames = [1650]
    if '--frames' in _argv: frames = [int(x) for x in _argv[_argv.index('--frames') + 1].split(',')]
    simpan = _argv[_argv.index('--simpan') + 1] if '--simpan' in _argv else None
    if simpan: os.makedirs(simpan, exist_ok=True)
    tf = tn = 0
    for fi in frames:
        f, n = cek_frame(fi, simpan); tf += f; tn += n
    print(f'LEADER: {"GAGAL" if tf else "LOLOS"} — {tn - tf}/{tn} keluarga menyentuh dot dan tag')
    sys.exit(1 if tf else 0)
