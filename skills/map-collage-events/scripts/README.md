# map-collage-events: skrip

Animasi kolase peta untuk event sejarah (1280x720, 30 fps, ~27 s). Tidak ada aset biner di repo; semua diunduh atau disediakan di folder kerja.

## Isi
- `paths.py`: satu-satunya tempat path aset (dibaca dari environment variable).
- `collage.py`: pustaka gambar (kertas, spidol, panel, rail, dll).
- `mockup.py`: geo Robinson + mockup still; memuat base map saat di-import.
- `anim.py`: animasi tes 27 detik; render lewat ffmpeg di 4 proses.
- `rail2.py`: rel keluarga — phase bar + pelacak keluarga (R3, terkunci K12); varian R1/R2/R4 ada untuk perbandingan saja. Palet keluarga ada di sini.
- `mockup3.py`: still anchor pin (utuh/pecah/panah tepi), irisan sinkron 1204, relasi akibat → `out/mockup3_g1..g4.png`.
- `mockup4.py`: prolog perkenalan tujuh keluarga + peta ingatan berwarna keluarga → `out/mockup4_p1..p2.png`.
- `rail_sheet_keluarga.py`: lembar perbandingan R0–R4 → `out/rail_family_variants.png`.
- `deteksi_label.py`: membuat `label_boxes.json` dari base map (deteksi teks label gelap).
- `ambil_aset.sh`: unduh font (google/fonts) dan lukisan Delacroix (Wikimedia, lebar 1600).
- `sfx/make_sfx.py`: membuat SFX prosedural (.wav) di folder `sfx/` itu sendiri.
- `sfx/mix.py`: mixer SFX dari `events.json`; mencari .wav relatif terhadap dirinya sendiri.

## Environment variable
| Variabel | Default |
|---|---|
| `MC_WORK` | direktori kerja saat ini |
| (fonts) | `$MC_WORK/fonts` |
| `MC_BASE` | `$MC_WORK/img/base4k.png` (3840x2160, disediakan pengguna) |
| `MC_PAINT` | `$MC_WORK/img/delacroix.jpg` |
| `MC_LABELS` | `$MC_WORK/img/label_boxes.json` |
| `MC_FAMILIES` | `$MC_WORK/keluarga/peta-keluarga.json` (opsional; tanpa file, pelacak tanpa detak) |
| `MC_OUT` | `$MC_WORK/out` |

## Setup (sekali per folder kerja)
```bash
export MC_WORK=/path/kerja && mkdir -p $MC_WORK && cd $MC_WORK
S=/path/ke/skills/map-collage-events/scripts
bash $S/ambil_aset.sh                 # font + lukisan (idempotent)
cp /path/base4k.png img/              # base map: sediakan sendiri
python3 $S/deteksi_label.py img/base4k.png img/label_boxes.json   # harus menghasilkan 8 kotak untuk base bawaan
```

## Pakai (jalankan dari $MC_WORK)
```bash
python3 $S/mockup.py                    # still mockup -> out/mockup2_*.png, out/rail_variants.png
python3 $S/anim.py --frames 262,520     # frame QC -> out/qc_XXXX.png
python3 $S/anim.py                      # render penuh -> out/anim_silent.mp4 + out/events.json
python3 $S/sfx/make_sfx.py              # sekali saja: buat .wav di folder sfx/
python3 $S/sfx/mix.py out/events.json 27 out/sfx_mix.wav
ffmpeg -i out/anim_silent.mp4 -i out/sfx_mix.wav -c:v copy -c:a aac -b:a 192k -shortest out/anim_test.mp4
```

## Catatan
- File `.wav` hasil `make_sfx.py` ditulis di samping skripnya (`sfx/`) dan JANGAN di-commit; `.gitignore` di folder ini mengabaikan `*.wav`, `*.mp4`, `*.png`, `out/`, `__pycache__/`. Jika skill terpasang di lokasi read-only, salin folder `sfx/` ke tempat yang bisa ditulis.
- Jangan commit font, base map, lukisan, atau video.
