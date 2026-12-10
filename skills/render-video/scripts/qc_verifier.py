"""
qc_verifier.py — render-video: pengukur QC teknis berkas final (JUJUR, bukan stempel lulus).

Perbaikan S-4 (Skipper 2026-12-10 19:10: render-video TETAP di bundel, isinya diperbaiki).
Versi lama mencetak "[PASS] Pixel format and codec verification passed" dan
"ALL CRITICAL CHECKS PASSED" tanpa mengukur apa pun selain durasi (RIWAYAT). Versi ini:
  - hanya menulis LOLOS untuk gerbang yang BENAR-BENAR diukur;
  - menulis TIDAK TERUKUR untuk gerbang yang tidak bisa diukur skrip ini
    (zona aman / rel / subtitle = tata letak, butuh pemeriksa layout episode);
  - vonis akhir LOLOS hanya bila SEMUA gerbang terukur dan lolos.

Gerbang (SKILL.md §4):
  1. durasi video vs audio master  : |selisih| <= 0,05 dtk  (tanpa --audio: TIDAK TERUKUR)
  2. frame hitam / putih           : ffmpeg blackdetect + frame putih (signalstats YAVG >= 235)
                                     -> GAGAL bila ada
  3. zona aman / rel / subtitle    : TIDAK TERUKUR di sini (map-timeline: gerbang
                                     map-collage-events §7 + review_kontinuitas)
  4. loudness (ebur128 peak=true)  : profil umum I = -14 +-1 LUFS; profil map-timeline
                                     I = -16 +-0,5 LUFS (map-timeline §3.10); TP <= -1,0 dBTP
  5. warna / format                : pix_fmt yuv420p + color_primaries bt709
                                     (primaries tak ditandai = GAGAL, bukan diam-diam lolos)

Perintah:
    python3 qc_verifier.py --video final.mp4 [--audio master.wav] [--profil umum|map-timeline] [--json hasil.json]
Keluar: 0 LOLOS (semua gerbang terukur + lolos), 1 GAGAL, 2 TIDAK LENGKAP (ada gerbang tak terukur
atau alat tidak ada). Ini BUKAN pengganti QC tiga lapis map-timeline (G4) — hanya lapisan teknis berkas.
"""

import argparse
import json
import os
import re
import subprocess
import sys

PROFIL = {
    'umum': dict(I=-14.0, tol=1.0, TP=-1.0),
    'map-timeline': dict(I=-16.0, tol=0.5, TP=-1.0),
}


def _jalan(cmd):
    try:
        return subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
    except FileNotFoundError:
        return None


def durasi(path):
    r = _jalan(['ffprobe', '-v', 'error', '-show_entries', 'format=duration',
                '-of', 'default=noprint_wrappers=1:nokey=1', path])
    if r is None or r.returncode != 0:
        return None
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


def stream_video(path):
    r = _jalan(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries',
                'stream=pix_fmt,color_primaries,codec_name,width,height,r_frame_rate',
                '-of', 'json', path])
    if r is None or r.returncode != 0:
        return None
    s = json.loads(r.stdout or '{}').get('streams') or []
    return s[0] if s else None


def ada_audio(path):
    r = _jalan(['ffprobe', '-v', 'error', '-select_streams', 'a', '-show_entries',
                'stream=index', '-of', 'csv=p=0', path])
    return bool(r and r.returncode == 0 and r.stdout.strip())


def loudness(path):
    r = _jalan(['ffmpeg', '-nostats', '-hide_banner', '-i', path, '-filter_complex',
                'ebur128=peak=true', '-f', 'null', '-'])
    if r is None:
        return None
    txt = r.stderr
    blok = txt[txt.rfind('Summary:'):] if 'Summary:' in txt else ''
    mi = re.search(r'I:\s*(-?[\d.]+|-inf)\s*LUFS', blok)
    mp = re.search(r'Peak:\s*(-?[\d.]+|-inf)\s*dBFS', blok)
    if not mi or not mp:
        return None
    f = lambda s: float('-inf') if s == '-inf' else float(s)
    return f(mi.group(1)), f(mp.group(1))


def frame_hitam_putih(path):
    """(jumlah segmen hitam, jumlah frame putih) atau None bila ffmpeg / statistik tidak ada."""
    r = _jalan(['ffmpeg', '-nostats', '-hide_banner', '-i', path, '-vf',
                'blackdetect=d=0:pix_th=0.10,signalstats,metadata=print:key=lavfi.signalstats.YAVG',
                '-an', '-f', 'null', '-'])
    if r is None:
        return None
    hitam = len(re.findall(r'black_start:', r.stderr))
    yavg = [float(x) for x in re.findall(r'lavfi\.signalstats\.YAVG=([\d.]+)', r.stderr)]
    if not yavg:
        return None
    return hitam, sum(1 for y in yavg if y >= 235)


def run_qc(video_path, audio_path=None, profil='umum'):
    hasil = []          # (gerbang, status, rincian); status in LOLOS/GAGAL/TIDAK TERUKUR

    def catat(g, st, rinci):
        hasil.append((g, st, rinci))
        print(f'[{st}] {g}: {rinci}')

    print(f'[*] QC teknis: {video_path} (profil {profil})')
    if not os.path.exists(video_path):
        catat('0 berkas', 'GAGAL', 'berkas video tidak ada')
        return hasil
    v_dur = durasi(video_path)
    if v_dur is None:
        catat('0 berkas', 'TIDAK TERUKUR', 'ffprobe tidak ada / berkas tak terbaca')
        return hasil

    # 1. durasi
    if audio_path:
        a_dur = durasi(audio_path) if os.path.exists(audio_path) else None
        if a_dur is None:
            catat('1 durasi A/V', 'TIDAK TERUKUR', f'audio master tak terbaca: {audio_path}')
        else:
            d = abs(v_dur - a_dur)
            catat('1 durasi A/V', 'LOLOS' if d <= 0.05 else 'GAGAL',
                  f'video {v_dur:.3f} dtk, audio {a_dur:.3f} dtk, selisih {d:.3f} dtk (ambang 0,05)')
    else:
        catat('1 durasi A/V', 'TIDAK TERUKUR', f'tanpa --audio (durasi video {v_dur:.3f} dtk)')

    # 2. frame hitam / putih
    hp = frame_hitam_putih(video_path)
    if hp is None:
        catat('2 frame hitam/putih', 'TIDAK TERUKUR', 'ffmpeg tidak ada / tanpa statistik frame')
    else:
        catat('2 frame hitam/putih', 'LOLOS' if hp == (0, 0) else 'GAGAL',
              f'{hp[0]} segmen hitam (blackdetect), {hp[1]} frame putih (YAVG >= 235)')

    # 3. zona aman / tata letak
    catat('3 zona aman/rel/subtitle', 'TIDAK TERUKUR',
          'tata letak tidak bisa diukur skrip ini; map-timeline: gerbang map-collage-events §7 '
          '(cek_rel, cek_terpotong, cek_label_ai, ...) + review_kontinuitas')

    # 4. loudness
    if not ada_audio(video_path):
        catat('4 loudness', 'GAGAL', 'berkas final tanpa trek audio')
    else:
        lu = loudness(video_path)
        p = PROFIL[profil]
        if lu is None:
            catat('4 loudness', 'TIDAK TERUKUR', 'ebur128 tidak menghasilkan ringkasan')
        else:
            I, TP = lu
            ok = abs(I - p['I']) <= p['tol'] and TP <= p['TP']
            catat('4 loudness', 'LOLOS' if ok else 'GAGAL',
                  f'I {I:.2f} LUFS (target {p["I"]} ±{p["tol"]}), TP {TP:.2f} dBTP (<= {p["TP"]})')

    # 5. warna / format
    s = stream_video(video_path)
    if s is None:
        catat('5 warna/format', 'TIDAK TERUKUR', 'tanpa stream video')
    else:
        pf, cp = s.get('pix_fmt'), s.get('color_primaries')
        ok = pf == 'yuv420p' and cp == 'bt709'
        catat('5 warna/format', 'LOLOS' if ok else 'GAGAL',
              f'pix_fmt={pf}, color_primaries={cp or "tidak ditandai"} (harap yuv420p + bt709); '
              f'{s.get("codec_name")} {s.get("width")}x{s.get("height")} @ {s.get("r_frame_rate")}')
    return hasil


def vonis(hasil):
    st = [h[1] for h in hasil]
    if 'GAGAL' in st:
        return 'GAGAL', 1
    if 'TIDAK TERUKUR' in st or not st:
        return 'TIDAK LENGKAP', 2
    return 'LOLOS', 0


if __name__ == '__main__':
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument('--video', required=True, help='berkas video final')
    ap.add_argument('--audio', default=None, help='audio master (gerbang 1)')
    ap.add_argument('--profil', choices=sorted(PROFIL), default='umum')
    ap.add_argument('--json', default=None, help='tulis hasil ke berkas JSON')
    a = ap.parse_args()
    h = run_qc(a.video, a.audio, a.profil)
    v, kode = vonis(h)
    print(f'[*] Vonis QC teknis: {v} — LOLOS hanya bila semua gerbang terukur dan lolos; '
          f'gerbang TIDAK TERUKUR harus diperiksa alat lain sebelum berkas disebut lulus.')
    if a.json:
        with open(a.json, 'w', encoding='utf-8') as f:
            json.dump(dict(video=a.video, profil=a.profil, vonis=v,
                           gerbang=[dict(gerbang=g, status=s, rincian=r) for g, s, r in h]),
                      f, ensure_ascii=False, indent=2)
    sys.exit(kode)
