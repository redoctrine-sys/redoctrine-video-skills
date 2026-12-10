---
name: render-video
description: >-
  QC teknis jujur untuk berkas video final (durasi A/V, frame hitam/putih, loudness ebur128,
  pix_fmt/primaries) + spesifikasi 5 gerbang QC dan rancangan render chunk. BUKAN renderer:
  chunk_render.py tidak merender apa pun (keluar 2). Episode map-timeline dirakit builder episode
  (pilot anim_3menit.py + map-collage-events) menurut assembly-and-delivery blok map-timeline.
---

# Video Rendering & QC Engine (`render-video`)

**Status (S-4, diperbaiki 2026-12-10 malam; Skipper 19:10: render-video TETAP di bundel, isinya dibuat jujur):**
- **Bukan renderer.** `scripts/chunk_render.py` tidak merender, tidak menangkap frame, dan tidak menulis berkas; ia menolak dengan pesan `[TIDAK DIRENDER]` dan keluar 2. Arsitektur chunk + headless browser di §1/§3 adalah RANCANGAN untuk mesin berbasis browser (GSAP), belum dibangun.
- **QC teknis nyata, terbatas.** `scripts/qc_verifier.py` mengukur gerbang 1, 2, 4, 5 (§4) dengan ffprobe/ffmpeg dan menulis **TIDAK TERUKUR** untuk gerbang 3 (tata letak). Vonis LOLOS hanya bila semua gerbang terukur dan lolos; kode keluar 0 LOLOS / 1 GAGAL / 2 TIDAK LENGKAP. RIWAYAT: versi sebelum 2026-12-10 malam mencetak "ALL CRITICAL CHECKS PASSED" tanpa mengukur — keluaran lama itu bukan bukti QC dan tidak boleh dikutip.
- **Perakit nyata episode map-timeline:** builder episode yang merender frame + audio satu pass dari shot plan (pilot `anim_3menit.py` di folder kerja map-collage, memakai `map-collage-events/scripts/{rail2,collage,mockup3}.py`; belum masuk skill, redoctrine-video §11.12). Ikuti assembly-and-delivery blok map-timeline dan map-timeline §3.10. Gerbang lapisan event: map-collage-events §7. Menyambung segmen: `assembly-and-delivery/scripts/concat.py`.
- **Peran skill ini di map-timeline:** sesudah builder + mix (assembly-and-delivery) menghasilkan berkas final, `qc_verifier.py --profil map-timeline` boleh dipakai sebagai lapisan teknis tambahan (loudness −16 ±0,5 LUFS, TP ≤ −1,0, yuv420p + bt709, tanpa frame hitam/putih). Ia tidak menggantikan G-AUTO video-creator §3 maupun QC tiga lapis G4.

---

## 1. Chunked Rendering Architecture (RANCANGAN — belum dibangun)

Rather than rendering a 60-second video as a single monolithic browser session (which risks memory leaks and browser GPU crashes), the design divides the timeline into **independent scene chunks**. Not implemented: `chunk_render.py` exits 2 without rendering.

```mermaid
flowchart TD
    A["Master Timeline (e.g. 45s / 1350 frames @ 30fps)"] --> B["Split into Scene Chunks"]
    B --> C["Chunk 1: Frames 0–300 (Scene 1)"]
    B --> D["Chunk 2: Frames 301–750 (Scene 2)"]
    B --> E["Chunk 3: Frames 751–1350 (Scene 3)"]
    C & D & E --> F["Headless Browser Frame Capture (Virtual Clock)"]
    F --> G["Parallel FFmpeg Video Part Encoding"]
    G --> H["Lossless Concat + Master Audio Mux"]
    H --> I["Automated QC Verification Gate"]
```

---

## 2. Rendering Commands

**Tidak ada perintah render yang berfungsi di skill ini.** `python3 scripts/chunk_render.py ...` hanya mencetak `[TIDAK DIRENDER]` dan keluar 2 (argumen lama `--preset/--fps/--width/--height/--scale/--crf` diterima supaya pemanggil lama gagal dengan pesan jelas, bukan error argumen). Contoh perintah preview/production 1080×1920 yang dulu tertulis di sini adalah RIWAYAT dan tidak pernah merender.

### Map-timeline (World When) — render lewat builder episode, BUKAN skill ini
Arsitektur headless browser + virtual clock GSAP bertentangan dengan map-timeline §3.7 (renderer PIL, tanpa headless Chromium). Untuk episode map-timeline: frame + audio dirender builder episode (lihat Status di atas dan assembly-and-delivery blok map-timeline), campuran audio final mengikuti butir "Final audio mix" assembly-and-delivery (alat BELUM ADA — sampai ada, hasil render = animatic), lalu G-AUTO memakai perangkat QC video-creator §3 pada berkas final. `qc_verifier.py --profil map-timeline` boleh dijalankan sebagai lapisan teknis; gerbang yang ditulisnya TIDAK TERUKUR wajib ditutup alat lain.

---

## 3. Headless Virtual Clock Capture Loop

To guarantee deterministic animation without frame drops, animations use a virtual tick counter (`window.advanceToFrame(n)`):

```javascript
// Virtual clock hooked into GSAP
window.seekVirtualFrame = function(frameNumber, fps = 30) {
  const targetTime = frameNumber / fps;
  if (window.mainTimeline) {
    window.mainTimeline.time(targetTime);
  }
};
```

---

## 4. Automated QC (Quality Control) Checks

Run the technical QC before final delivery:
```bash
python3 scripts/qc_verifier.py --video output/final_master.mp4 --audio audio/master.wav [--profil umum|map-timeline] [--json qc.json]
```

### The 5 QC Gates:
What `scripts/qc_verifier.py` measures (rev. 2026-12-10 malam): gate 1 (FAIL > 0.05 s; without `--audio` = TIDAK TERUKUR), gate 2 (ffmpeg `blackdetect` + white frames via `signalstats` YAVG ≥ 235), gate 4 (`ebur128=peak=true`; profile `umum` −14 ±1 LUFS, profile `map-timeline` −16 ±0.5 LUFS; TP ≤ −1.0 dBTP; a file without an audio track = FAIL), gate 5 (`pix_fmt` yuv420p AND `color_primaries` bt709; untagged primaries = FAIL). Gate 3 (safe zones / rail / subtitle) is NOT measured by the script — it always prints TIDAK TERUKUR; for map-timeline it is closed by map-collage-events §7 gates + review_kontinuitas. Verified 2026-12-10 malam on a synthetic 2 s clip: gates 1/2 LOLOS, gate 4 GAGAL (−21.8 LUFS), gate 5 GAGAL on the untagged clip and LOLOS on the same clip tagged bt709 (`h264_metadata`); exit 1 (GAGAL).
1. **Audio-Video Length Match**: Video duration and master audio duration must match within **±0.05 seconds**.
2. **Zero Black/White Flash**: Detects any single frame drop or opacity gap at scene seams.
3. **9:16 Vertical Safe Zones**:
   - Top 15% (1080x288): Avoid key text (header/search UI).
   - Bottom 20% (1080x384): Avoid captions collision with YouTube Shorts description / audio pill.
   - Right 12% (130px): Avoid like/comment/share icon overlays.
   - **Map-timeline variant (episode format, replaces the 9:16 zones above):**
     right rail (width from `format/v<version>.json`; v6.5: 160 px, full height) — no map label, image, or
     panel text may sit under it; the subtitle band stops AT the rail
     (it does not run under it); subtitle band 97 px at the
     bottom, edge-to-edge, cut off at the rail; date ticker top-left;
     legend below the rail. Panel text overlapping the footer, or subtitle
     text running under the rail, is a FAIL.
4. **Loudness Standards**: Integrated audio must measure **-14.0 LUFS (±1.0 LUFS)** with true peak `< -1.0 dBTP`. **Map-timeline exception: −16 LUFS integrated** (map-timeline §0 L1) — the −14.0 LUFS default does NOT apply to map-timeline episodes.
5. **Color Range**: Output encoded with `bt709` color primaries and `yuv420p` pixel format for universal mobile playback.

