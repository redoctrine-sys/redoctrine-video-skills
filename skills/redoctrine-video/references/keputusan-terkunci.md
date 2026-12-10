# Keputusan terkunci yang dirujuk skill ini

Ringkasan keputusan Skipper bertanggal yang dirujuk SKILL.md sebagai
"rancangan #nn" atau "Opus 5–9 #n". Berkas ini dibuat supaya rujukan itu
tidak menggantung di repo publik. Sumber: kertas kerja rancangan skill
end-to-end (wawancara 2026-12-06), konsultasi Opus engine 2026-12-08, dan
keputusan Opus 5–9 yang disetujui Skipper 2026-12-09.

## 2026-12-06 — wawancara & keputusan rancangan

- **Urutan pipeline TERKUNCI:** (1) analisis video — niche dulu, lalu referensi;
  (2) script & dialog dari niche; (3) template dipilih SESUDAH script;
  (4) pilihan tool diatur LIMIT + KONSISTENSI.
- **#7 — template dari story-and-shots:** story-and-shots dulu, baru template
  terkunci dari hasilnya.
- **#8 — template lahir otomatis** dari rantai hulu (niche → referensi →
  script → story-and-shots); bukan dirancang dari pool lalu diuji.
- **#10 — limit controlling SEBELUM delegasi:** cek panel Flow dan hitung
  muat/tidak sebelum tugas didelegasikan; tool tanpa panel memakai laju
  backtest. Berlaku untuk SELURUH pool (video + voice). Model lokal BUKAN
  opsi; Kling dikecualikan (tidak ada kredit).
- **#12 — satu tokoh, satu suara** dari awal sampai akhir. Narator terkunci
  per seri: Helio (Shortwave TTS).
- **#13 — QC v1:** generate tiap shot sekali → rakit v1 apa adanya → Kowalski
  cek + catat TANPA regenerate → Skipper cek berbekal catatan → revisi
  tertarget. Catatan QC ≠ LULUS.
- **#15 — nama:** "Redoctrine video skill" (id: `redoctrine-video`).
- **#17 — gerbang still:** semua still master dibuat dulu, diperiksa sekaligus
  satu paket, baru video digenerate. **Diratifikasi Skipper 2026-12-09.**
- **#18 — story-and-shots mengeluarkan saran template** dari literatur dan
  analisis referensi.
- **#19 — [USUL, menunggu ratifikasi]** doktrin konsistensi: master frame
  image-first sebagai default; satu model per kelompok tokoh.
- **#20 — still master di Nano Banana, disebar antar akun** bila menghantam
  limit; skala prop adalah butir QC tahap still.
- **#21 — SATU VIDEO = SATU MODEL:** Gemini dan Muse memproses judul berbeda;
  hybrid hanya di tingkat slate/portofolio, tidak pernah di dalam satu film.
- **#22 — protokol estafet antar akun:** still master yang disetujui adalah
  jangkar; setelan identik; blok prompt verbatim; QC melawan master terkunci.
- **#23 — peninjauan v1 memakai video-analyzer** (diamendemen Skipper).
- **#24 — peta rakitan:** skill fondasi per tahap; `muse-google-veo-web`
  USANG — orchestrator membawa referensi Flow/Omni baru.
- **#25 — keluaran analisis niche:** daftar pendek niche berperingkat (Skor
  Peluang + hitung target RPM + status risiko kebijakan) WAJIB disertai daftar
  referensi akun/video per niche. Bentuk skor: modul niche v2 membuang Skor
  Peluang tunggal, ganti gerbang gugur + peringkat 4 dimensi.
- **9c — rute I2V:** gambar membawa identitas; prompt hanya gerak/kamera/aksi.
  Kling DITOLAK (tidak ada kredit).
- **9d — spesifikasi gambar konsistensi:** plat terpisah per sudut; still
  master adegan (tokoh sudah di dalam adegan); identitas diverifikasi di still
  sebelum belanja gerak.

## 2026-12-08 — engine & format map-timeline

- **Konsultasi Opus engine:** bangun engine hibrida — kode merakit piksel +
  audio; agen menulis/mengedit data + membaca laporan QC. Sumber kebenaran:
  `project.json` / `shot_plan.json` / `assets.json` + `format/v6.4.json`.
- **Opus keputusan 1–4:** gerak panel Ken Burns bervariasi; rel melangkah per
  event (44 px/400 ms), tanpa thumbnail, event masa depan disembunyikan;
  story-and-shots pemilik teks rel/panel; sinkron jangkar per baris dari onset
  suara terukur.
- **Map v4 + layout v6.4 terkunci; fps 30;** warna = penjelas border, BUKAN
  legenda; tokoh BERNAMA tanpa potret kontemporer tampil dari belakang/jauh/siluet (dipersempit 2026-12-09 K1=A: figur anonim boleh berwajah dengan 3 syarat);
  generate TANPA API.

## 2026-12-09 — keputusan Opus 5–9 (disetujui Skipper)

- **#3 — marker lampau:** 22/14/5 px, ambang 6 event, reset tiap bab;
  k = 1 / 0,45 / 0.
- **#6 — loudness map-timeline:** −16 LUFS ±0,5, true peak ≤−1,0 dBTP
  (target sebelum encode −1,5).
- **#7 — transisi:** kilasan lokasi 0,6 dtk DITOLAK; panel geser + cincin
  denyut DISETUJUI; panel ditahan 12 dtk (jangkar 16 dtk) bila gap ≥16 dtk.
- **#8 — teks panel:** kartu fakta ≤120 karakter, rel tanggal+nama 1 baris
  (≤176 px pada rel 224; v6.5: ≤116 px textlength), judul panel = label rel.
- **#9.6 — artefak boleh berwajah** (potret Temujin 1278); aturan tanpa-wajah
  hanya untuk gambar AI.
- **#10 — legenda 3 baris** (capital/city/battle); entri "Approx. border"
  DIHAPUS; kata "approximate" pindah ke label di peta.
- **Panel artefak:** hanya bila narasi menyebut objek sebagai bukti;
  SH149–151, SH168–169, SH228–230 digabung; SH252 jadi AI still.

## 2026-12-09 (sore–malam) dan 2026-12-10 — VO, wajah, format v6.5

- **VO map-timeline:** Helio EN `speed` 92, `target_pace` 2,20 kata/dtk basis
  teks_tts, pita ±5% (Skipper 2026-12-09). Terukur 2,241 (355 baris).
- **K1=A:** larangan wajah gambar AI hanya untuk tokoh BERNAMA, termasuk profil
  dan tiga perempat (Skipper 2026-12-09 20:31–20:32).
- **Subtitle wajib, burn-in** (map-timeline L1).
- **Label "AI generated":** 22 px, isi hitam (52,40,28), border putih
  (252,246,232), stroke 1 px, kiri bawah di dalam potongan (Skipper 2026-12-10).
- **Format v6.5:** rel 160 px; area peta 1120×623; Z1 0,989, batas 3,43;
  marker panel (800,311); rel dua mode, ambang 4,0 dtk; slot aktif varian D;
  kepala zoom in sans_b 14 dua baris: "PRE FALL · 1198–1204" / "THE FALL · 1204"
  / "POST FALL · 1205–1210" + nama arc (Skipper 2026-12-10 18:39); masker
  gradien DIHAPUS; penanda kilas balik = label fase dari tanggal entri itu
  sendiri, "PRE FALL" / "THE FALL" / "POST FALL" (Skipper 2026-12-10 19:10,
  N1 = A; menggantikan "PRE FALL" konstan 18:39, map-timeline §4); keterangan
  bar zoom out memakai kosakata yang sama, bukan BEFORE/AFTER (N16, 19:10);
  opasitas rel 80% (R6, 19:10).
- **S7:** jeda napas pra-VO 1,2 dtk bila wash pertama telat; panel tidak
  digeser; WAV ikut digeser (2026-12-09/10).
- **K17:** tag mengikuti kata VO, `kata_ts` per kata, render final hanya
  `asr`/`dengar` (Skipper 2026-12-10).
- **Durasi:** boleh panjang asal penonton paham (kejelasan > durasi).
- **Metode v2 + batas usaha:** target min $1.000/bln; 4 video/bln; maks 10 video
  sebelum bukti monetisasi; G0 sebelum naskah/VO.

## 2026-12-10 malam — pengecualian yang disetujui atas keputusan terkunci (uji 30 dtk butir 6a/6b)

Keduanya PENGECUALIAN sempit yang disetujui Skipper dengan sadar, bukan pencabutan
keputusan asal. Di luar cakupannya, keputusan asal tetap berlaku.

- **6a — opsi A (Skipper 2026-12-10 20:58, "6a. Setuju saran opus"):** shot dunia
  (zoom plan ≤ 1,1) yang memuat panel memakai zoom 1,1 (tetap mode rel zoom out,
  K12a) dan kamera dijepit ke tepi base, target sedekat mungkin ke (800,311):
  Konstantinopel x ≈ 703, ±60 px bersih dari panel. Menyimpang dari **Z1 = 0,989**
  dan **marker panel (800,311)** (Skipper 2026-12-10 14:44) hanya untuk shot dunia
  ber-panel. Opsi B–E ditolak. Rincian: map-collage-events §7; map-timeline §4
  "Kamera saat panel penuh".
- **6b — pengecualian shot pendek (Skipper 2026-12-10 20:58, "6b. Izinkan"):**
  "panel mengikuti durasi shot bila shot < 6 dtk" — panel milik shot < 6,0 dtk boleh
  tampil < 6 dtk tanpa menunggu, asal panel berikutnya masuk tidak lebih awal dari
  akhir shot itu − 0,40 dtk. Pengecualian atas **min 6 dtk** (Opus keputusan 1–4 (c),
  "panel kedua menunggu atau digabung"); shot ≥ 6 dtk tetap memakai menunggu/gabung.
  Gerbang: `rencana_cek.py panel6` / `lint` (`cek_panel_min6`). Rincian: map-timeline §4.
