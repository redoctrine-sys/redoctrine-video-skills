"""
chunk_render.py — render-video: BELUM ADA renderer chunk. Skrip ini TIDAK merender apa pun.

Perbaikan S-4 (Skipper 2026-12-10 19:10: render-video tetap di bundel, isinya dibuat jujur).
Versi lama mencetak "Chunk boundaries calculated. Render pipeline initialized." lalu keluar 0
tanpa menghitung chunk, tanpa menangkap frame, dan tanpa menulis berkas — terbaca seperti
render berhasil (RIWAYAT). Versi ini menolak dengan jelas dan keluar 2.

Perakit nyata:
  - Episode map-timeline: builder episode (pilot `anim_3menit.py` di folder kerja map-collage,
    memakai `map-collage-events/scripts/{rail2,collage,mockup3}.py`; belum masuk skill —
    redoctrine-video §11.12). Ikuti assembly-and-delivery blok map-timeline + map-timeline §3.10.
  - Menyambung segmen yang sudah dirender: `assembly-and-delivery/scripts/concat.py`
    (codec/ukuran/fps/pix_fmt harus sama).
"""

import argparse
import sys

PESAN = ('[TIDAK DIRENDER] chunk_render.py belum punya renderer: tidak ada frame yang ditangkap dan '
         'tidak ada berkas yang ditulis. Episode map-timeline: pakai builder episode '
         '(pilot anim_3menit.py + map-collage-events) menurut assembly-and-delivery blok map-timeline. '
         'Lihat render-video SKILL.md §2.')

if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--project', default='./')
    ap.add_argument('--output', default='final_master.mp4')
    ap.add_argument('--preset', default=None)
    ap.add_argument('--fps', type=int, default=30)
    ap.add_argument('--width', type=int, default=1080)
    ap.add_argument('--height', type=int, default=1920)
    ap.add_argument('--scale', type=float, default=1.0)
    ap.add_argument('--crf', type=int, default=18)
    ap.parse_args()
    print(PESAN, file=sys.stderr)
    sys.exit(2)
