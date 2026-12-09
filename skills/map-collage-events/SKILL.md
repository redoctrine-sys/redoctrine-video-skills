---
name: map-collage-events
description: Render the event layer of a map-timeline episode as paper collage on the locked v4 watercolour map and v6.4 frame — two event modes (wide torn panel for main windows, pinned collage for sub-events), merged date+narration card typed top-left, attested heraldry and code-drawn props, factual marker notes, ransom letters only for real big numbers, rail pointer V4, world zoom-out for long jumps and chapter ends, story families (anchor pin, phase bar + family tracker, synchronic slice, prolog roll-call). Use when building, animating or QC-ing event transitions for map-timeline.
---

# Event kolase di atas peta — DRAFT v0.2.0

Skill ini memiliki **lapisan event** episode `map-timeline`: apa yang muncul di layar saat sebuah event terjadi, bagaimana ia masuk dan keluar, dan di mana ia ditempatkan. Peta dasar (v4), bingkai (v6.4: rel kanan, legenda, band subtitle), kamera, dan doktrin fakta tetap milik `map-timeline` — skill ini tidak mengubahnya, kecuali butir yang disebut eksplisit di §1.

Sumber sintesis: kerangka `map-timeline` (redoctrine) + bahasa visual kolase dari skill gratis **map-story-collage** (Bruce, "Map Story Kit") — hanya idenya (kartu judul yang diketik, potongan kertas bergunting, tag, kliping, huruf ransom, slap). Tidak ada kode, aset, atau teks dari skill itu yang dipakai; palet, font, dan nada di sini milik seri ini.

**Status: DRAFT — HIPOTESIS.** Diputuskan Skipper 2026-12-09 dari mockup still putaran 1–2 dan tes animasi 27 detik (tanpa VO); K10–K13 dari mockup putaran 3–4 (anchor, phase bar, irisan, rel keluarga R3, prolog, peta ingatan). Naik ke v1.0.0 sesudah dipakai di pilot dan lolos G4/G5.

Kode: `scripts/` (lihat `scripts/README.md`). Spesifikasi gerak dan angka: `references/spesifikasi.md`.

## 0. Urutan kebenaran

1. Keputusan terkunci `map-timeline` §0 (L1–L16) + amandemen di §1 bawah ini.
2. Skill ini.
3. `references/spesifikasi.md`.
4. `shot_plan.json` episode (pemilik teks panel/rel/tag tetap `story-and-shots`).

## 1. Keputusan Skipper 2026-12-09 (mengubah map-timeline — dicatat juga di sana)

- **K1 Dua mode event.** (a) **Mode panel** untuk jendela utama (6 jendela tulang punggung): lukisan berwarna bertepi sobek + lembar fakta, ditempel di sisi yang tidak menutupi lokasi, garis titik ke lokasi, lalu panel **mengecil menjadi kliping yang dipin** di dekat lokasi. (b) **Mode kolase** untuk sub-event (sisa inventaris): tanpa panel; kartu kiri atas + tag lokasi + marker + ikon prop / heraldik / anotasi spidol / huruf ransom yang dipin ke lon/lat. Panel CK 830×467 penuh di tengah layar **tidak dipakai lagi**.
- **K2 Gambar = lukisan berwarna, sobek.** Gambar event (aturan satu gaya L7: Delacroix asli + AI ala Delacroix) tampil berwarna asli, tepi gunting putih 6 px tidak rata, bayangan lembut, miring ±1–4°. Tidak di-halftone. Panel artefak (map-timeline §5) tetap bentuknya sendiri.
- **K3 "Logo" = tiga hal.** (1) **Ikon prop** digambar dengan kode (kapal cog, mahkota, koin, …) sebagai potongan kertas; (2) **heraldik hanya yang terbukti** untuk periode itu, dengan tag sumber di layar (mis. tiga singa: "ARMS OF RICHARD I · SEAL OF 1198"); polity tanpa lambang tercatat (Bizantium 1204, Khwarezmid, Jin, Ayyubid) memakai ikon prop netral — **tidak boleh lambang belakangan atau rekonstruksi**; (3) **marker lokasi** simbol legenda (bintang emas ibu kota, kotak biru kota, X merah pertempuran) yang di-slap saat event.
- **K4 Nada sedang.** Huruf ransom **hanya** untuk angka/tahun besar yang benar dan bersumber (mis. "85,000 MARKS" — Perjanjian Venesia 1201). Spidol **hanya** anotasi faktual: lingkaran wilayah, panah/rute, X, jarak lingkaran besar ("270 KM", "ABOUT 6,000 KM"), fakta pendek dari kartu fakta ("LOOTED: 3 DAYS"). **Tanpa lelucon** ("DIBS?", "OOPS." dilarang).
- **K5 Kartu kiri atas = ticker + narasi digabung.** Menggantikan ticker v6.4. Kertas krem bertepi sobek 380 px, tag tanggal terakota (Special Elite, huruf besar: "APRIL 1204"), judul 1–2 baris Alegreya 30 yang **diketik 1 huruf/frame** dengan kursor terakota. Ticker tetap wajib mengikuti event aktif (aturan lama tetap berlaku untuk kartu ini).
- **K6 Gerak: slap tanpa getar.** Elemen kolase masuk dengan slap (skala 1,12 → 0,97 → 1,0 dalam 4 frame, alpha 0,35 → 1) + SFX tempel kertas; keluar dengan peel (skala 1 → 0,85, alpha 1 → 0 dalam 5 frame). **Tidak ada boil/getar** dan tidak animasi on-twos. Kamera, rel, dan Ken Burns tetap halus (map-timeline §4).
- **K7 Aksen terakota.** Tag, kursor, highlighter, dan strip rel aktif memakai terakota UI (178,74,32) — **bukan kuning** (kuning bentrok dengan Ayyubid oker dan Champa kadmium).
- **K8 Pointer rel V4, tanpa spine.** Node tiap baris = simbol legenda jenis event (★ ibu kota, ■ kota, ✕ pertempuran; event tanpa simbol legenda = titik krem 4 px). **Tidak ada garis penghubung** antar-node. Event aktif = strip kertas terakota bertepi sobek yang di-slap 3 frame sesudah langkah list dimulai, sedikit menonjol 20 px ke atas peta, simbolnya membesar di cakram krem 28 px. Strip warna wilayah 4 px tetap. Langkah list 44 px / 400 ms tetap (map-timeline §4).
- **K9 Zoom out dunia.** Z1 = mengisi tinggi area peta (zoom 1,049 untuk base 3840×2160 di area 1056×623 — tanpa bilah hitam). (a) **Lompatan jauh**: event yang jauh dari event sebelumnya dilewati lewat Z1 (2,0 dtk), dengan busur tinta putus-putus dari lokasi lama ke lokasi baru + jarak lingkaran besar dibulatkan ("ABOUT 6,000 KM"). (b) **Akhir bab / peta ingatan**: kamera mundur penuh, semua marker jadi titik 5 px, kartu kiri atas = ringkasan bab, tanpa elemen kolase lain, tahan ≥2 dtk.

### Keputusan Skipper 2026-12-09 (putaran 3–4: keluarga cerita)

- **K10 Keluarga cerita = lapisan makna di atas kronologi.** Tiap event inventaris masuk tepat satu dari 7 keluarga (A Jalan ke Konstantinopel · B Pecahan Bizantium · C Raja-raja Eropa Latin · D Dunia Islam · E Badai di stepa · F Asia Timur dan Selatan · G Ide dan perdagangan) atau yatim (`-`). Data per episode: `peta-keluarga.json` (kolom `keluarga`, `tier`, `fase`, `relasi`, `tautan`), path lewat `MC_FAMILIES`. Nama di layar berbahasa Inggris (THE ROAD TO CONSTANTINOPLE, BYZANTIUM IN PIECES, KINGS OF LATIN EUROPE, THE ISLAMIC WORLD, STORM ON THE STEPPE, EAST AND SOUTH ASIA, IDEAS AND TRADE; label pendek rel: THE CRUSADE, BYZANTIUM, LATIN KINGS, ISLAMIC WORLD, STEPPE, EAST ASIA, IDEAS). **Palet diselaraskan dengan peta:** B = ungu Bizantium (122,52,132), C = biru Angevin (46,92,168), D = emas Ayyubiyah (214,152,32), F = hijau Song (34,110,60); tanpa wilayah tunggal: A (140,28,40), E (150,98,58), G (84,104,118); yatim abu-abu (150,144,134). Warna keluarga **tidak boleh** mendekati terakota UI (K7). (B2, diputuskan Skipper 2026-12-09: F lama (176,64,118) pink menyerupai isian Sena (ΔE2000 ≈ 8) diganti hijau Song; E lama (88,110,52) zaitun hanya ≈ 12 ΔE dari F baru, dipindah ke umber zona Kerait/Naiman (150,98,58).) Keluarga tampil di: strip keluarga di bawah kartu kiri atas (warna + nama; irisan sinkron = tujuh warna "ALL SEVEN STORIES"), cincin node + strip 4 px rel (menggantikan warna wilayah, lihat map-timeline L15), tag lokasi berwarna keluarga, pelacak keluarga (K12).
- **K11 Anchor pin.** Kota poros episode (pilot: Konstantinopel) ditandai di **setiap** adegan. Di layar: cakram krem + cincin warna keluarga A + bintang sebelum peristiwa poros; sesudahnya cincin pecah (tiga busur) + X. Di luar layar: panah di tepi peta yang menunjuk ke anchor + tag "CONSTANTINOPLE · 7,700 KM" (jarak lingkaran besar dari pusat kamera, dibulatkan ke 100 km) — **tidak pernah di bawah kartu kiri atas** (geser turun di tepi kiri). **Kode relasi terhadap anchor:** sebab = garis tinta MASUK ke anchor; akibat = panah KELUAR dari anchor; sejajar = tanpa garis (cukup panah tepi + jarak); ironi = busur di tampilan dunia (K9a). Garis hanya untuk tautan yang bersumber (L6) — tautan bertanda [perlu sumber] tidak digambar.
- **K12 Kepala rel = phase bar + pelacak keluarga (varian R3).** (a) **Phase bar** di kepala rel: BEFORE · 1204 · AFTER (segmen poros lebih pendek tapi menonjol, terakota bila aktif), kursor segitiga = tanggal beat aktif. (b) **Pelacak keluarga** di bawahnya: 7 baris (chip warna + label pendek + garis waktu 1198–1210); tiap event direktori sampai tanggal kini = satu detak (tinggi = dinarasikan/panel, pendek = rel saja); garis kini terakota vertikal; baris keluarga aktif menyala. (c) **Strip aktif** membawa label keluarga (kotak warna keluarga, huruf kecil kapital) di atas tanggal. **Varian R1, R2 (lajur), R4 (pointer bercabang) DITOLAK** — tidak ada garis dari strip ke pelacak. Daftar rel di bawah pelacak tetap langkah 44 px / 400 ms; jumlah baris menyesuaikan sisa tinggi. **Batas C:** maksimal 2 event keluarga C per tahun di daftar rel (yang dinarasikan selalu menang, sisanya bobot tertinggi); ikon subkelompok C ditunda.
- **K13 Pola tiga bagian (naskah v3.3).** (a) **Prolog = perkenalan pemain:** tiap baris prolog memunculkan satu pin keluarga di tempat cerita itu "tinggal" + tag nama keluarga + tempat; di akhir prolog ketujuh pin menyala (tampilan dunia). (b) **Irisan sinkron** di bagian poros diberi label tahun saja ("1204"), bukan bulan; tag lokasi memakai bulan hanya bila direktori mencatatnya, sisanya tahun; tanpa garis antar-lokasi. (c) **Peta ingatan akhir tiap bagian** (K9b) diwarnai per keluarga, satu tag nama per kelompok, tanpa angka hitungan kecuali dihitung dari data. (d) Celah keluarga yang tidak dinarasikan ditambal dengan **tag visual tanpa VO** (pilot: F #27 Kaixi musim semi 1204; G #106/#66 1209). (e) Yatim = node abu-abu di rel, tanpa tag peta.
- **K14 Proyeksi satu sumber (aturan Opus, konsultasi pin Song China 2026-12-09; ditempel 2026-12-09).** "Semua konversi lon/lat → piksel base WAJIB memakai fungsi proyeksi skrip render yang menghasilkan base itu (impor, atau parameter dari sidecar `<base>.proj.json`: W, H, cx, cy, kx, ky, tabel Robinson, md5 base). Fit manual dari titik jangkar DILARANG." **Gerbang:** cek otomatis `cek_proyeksi` (`scripts/cek_proyeksi.py`), jalan saat skrip render atau mockup mulai. Cek ini membandingkan `geo()` dengan `proj1()` pada 15 titik kontrol (graticule lon −150…150 dan lat −40…60, ditambah titik jangkar label base), lalu mencocokkan md5 base dengan sidecar. **Bila gagal:** deviasi > 1 px base atau md5 berbeda = **GAGAL**, skrip berhenti. Ditambah cek mata sekali per base: graticule hasil `geo()` ditumpuk di atas graticule base harus berimpit. (Akar masalah pin Song China 2026-12-09: `geo()` lama fit manual K=630/CX=1919/CY=1117 — skala horizontal 8% terlalu besar, pin Asia Timur tergambar ~27 px terlalu ke timur, jatuh di laut. `geo()` kini salinan persis `proj()` render script; sidecar `img/base4k.proj.json`.)
- **K16 Pin berdekatan (Opus review ulang shot plan B3, 2026-12-09).** Pasangan pin yang jarak pusatnya < 1,5 r (r luar = inti 7 + cincin 3 di zoom ≤ 1,2): TAMPILAN pin yang lebih belakang (G terhadap A di Venesia/Pisa) digeser 14 px layar ke arah 225° (barat daya, mendekati tag "NUMBERS · PISA"); titik koordinat benar digambar sebagai titik tinta r=2 + tangkai 1 px ke cakram. Koordinat TIDAK berubah (jadi tanpa uji point-in-polygon baru). Berlaku di peta ingatan Z1 dan setiap pasangan pin; implementasi `mockup4.pin_separation()` + `mockup4.pin_stem()`, dipakai `anim_keluarga.py`. Label dinamis animatic dibaca dari manifest per (shot, polity), tidak lagi menghitung tabrakan sendiri (algoritma lama menggeser label keluar polity).

## 2. Lapisan per frame (urutan gambar, bawah → atas — B3, review Opus revisi Song v2 2026-12-09, diputuskan Skipper 2026-12-09: tanpa-label → wash/border → pin/anchor/leader → label → tag/panel/rel)

1. Peta (kamera v6.4, crop base 4K, maks zoom 3,5).
2. Marker event (aktif 22 px + cincin denyut sekali 0,8 dtk; lampau 14 px; ≥6 event lalu atau bab sebelumnya = titik 5 px).
3. Tinta (rute, lingkaran, busur jarak, garis titik panel → lokasi) — digambar di ruang layar dari titik terproyeksi tiap frame, terungkap sepanjang jalurnya.
4. Anchor pin / panah tepi anchor (K11) — di atas marker dan tinta, di bawah label.
5. Lapisan label (B3): label base + label dinamis L16 (tinta miring, halo krem, tinggi huruf kapital ≥ 13 px @1080p di semua zoom) — di atas pin/anchor/leader, di bawah tag/panel/rel. Render script mengeluarkan `peta-dunia-1204-label-v4.png` (RGBA, hanya label + halo); syarat lolos: komposit dengan `tanpa-label` sama dengan `event-v4` (selisih maks ≤ 2 LSB).
6. Potongan yang dipin (tag, prop, heraldik, spidol, kliping) + garis penuntun. **Aturan garis penuntun (leader; cacat f1650, 2026-12-09):** berujung di tepi cakram TAMPIL (bukan titik benar yang digeser B3) dan di kotak TAMPAK tag (alpha ≥ 200, bukan batas gambar yang berbantalan transparan); tutup bulat di kedua ujung; tidak digambar bila tepi-ke-tepi < 3 px. Gerbang: `scripts/cek_leader.py` (piksel frame; jarak ≤ 2 px ke tag dan ke dot).
7. Huruf ransom + highlighter.
8. Panel (mode panel) / kliping hasil mengecil.
9. Kartu kiri atas.
10. Rel kanan: phase bar + pelacak keluarga (K12) + daftar V4 + legenda + band subtitle.

## 3. Penempatan — wajib lewat `Layout`

Tidak ada koordinat potongan yang ditulis tangan di frame final. Semua potongan ditempatkan oleh `Layout.place()` (`scripts/collage.py`):

- Area terlarang: kartu kiri atas (430×150), rel, band subtitle, **kotak label yang terbakar di base** (`scripts/deteksi_label.py`), marker dan rute shot itu, dan potongan yang sudah ditempatkan.
- Kandidat: daftar preferensi per potongan (arah yang benar secara geografis/makna), lalu spiral 20–320 px. `max_dist` membatasi seberapa jauh potongan boleh lari dari titiknya — potongan yang terlalu jauh akan terbaca sebagai milik wilayah lain (kasus nyata: kapal Venesia terdorong ke Inggris; perisai Angevin melayang di Jerman).
- Bila jarak tepi potongan ke titiknya >40 px, gambar **garis penuntun** tinta putus-putus.
- Posisi dihitung sekali di kamera yang sudah diam untuk shot itu, disimpan sebagai **lon/lat + offset piksel**, lalu dipakai tiap frame (potongan ikut gerak kamera, ukuran layar konstan).
- Urutan penempatan: potongan besar dulu (panel, ransom, heraldik, kliping), lalu spidol, lalu tag.
- Peringatan `overlap kept` dari `Layout` = GAGAL QC sampai kandidat diperbaiki.
- **Proyeksi satu sumber (K14).** Semua konversi lon/lat → piksel base memakai `geo()` di `mockup.py` — salinan persis `proj1()` render script; parameternya di sidecar `img/base4k.proj.json`. Jalankan `scripts/cek_proyeksi.py` di awal tiap skrip render/mockup; GAGAL = berhenti, jangan render.

## 4. Gambar, prop, heraldik — aturan isi

- Gambar panel/kliping mengikuti L7 + §5 map-timeline (asli dulu, satu gaya, generate berlabel "AI generated"). Kredit di lembar fakta panel ("Delacroix, 1840 · Public domain").
- Ikon prop digambar kode; tidak boleh menyiratkan fakta palsu (mahkota untuk Mongol 1206 = salah — Mongol tidak memakai mahkota; pakai busur/tenda/kuda atau tanpa prop).
- Heraldik: hanya lambang yang tercatat untuk orang/polity itu **pada atau sebelum** tahun event; tag sumber wajib. Tanpa sumber = tanpa lambang.
- Angka ransom dan jarak spidol: dari lembar fakta, dibulatkan jujur; jarak dihitung lingkaran besar, bukan ditebak. Lokasi perkiraan (mis. kurultai di Onon) → angka "ABOUT".
- Event yang lokasinya tidak pasti (mis. kekalahan Kerait 1203) tampil di rel **tanpa** marker peta, atau dengan label "approx." — tidak pernah titik presisi palsu.

## 5. Struktur event (default)

**Mode kolase (sub-event, ±4–6 dtk):** kartu slap + ketik (t+0,2) → marker lokasi sebelumnya/rute digambar (t+0,9, 0,5 dtk) → marker event slap + cincin denyut + langkah rel (onset kata kunci) → tag lokasi (t+0,2) → prop/heraldik/spidol (bergiliran 0,2–0,3 dtk) → ransom 1 huruf/3 frame bila ada angka besar → highlighter (0,4 dtk) → peel semua potongan 0,3 dtk sebelum kamera pindah; marker tetap.

**Mode panel (jendela utama):** kamera tiba → kartu slap + ketik → lukisan slap → lembar fakta slap (+0,2) → tag tanggal (+0,2) → garis titik panel → lokasi (0,35 dtk) → marker + cincin + langkah rel → tahan (aturan 7c map-timeline: 12 dtk bila event berikutnya ≥16 dtk) → lembar fakta pudar 0,35 dtk sementara lukisan mengecil ke 0,42× dan pindah ke offset kliping (1,0 dtk, sine in-out) bersamaan kamera turun ke Z3 → garis titik kliping → lokasi → tag lokasi + spidol faktual.

**Lompatan jauh / akhir bab:** lihat K9.

Angka lengkap (frame, durasi, ukuran, warna, font): `references/spesifikasi.md`.

## 6. Audio

Tiap slap, ketikan (setiap 2 huruf), coretan spidol, pindah kamera, langkah rel, dan peel punya SFX (`scripts/sfx/`). SFX di repo ini **sintetis, placeholder** untuk tes — pilihan final tetap lewat `pencipta-bgm-sfx` (lisensi + ledger). Level default duduk di bawah VO: slap −10, ketik −20, spidol −14, whoosh −16, ketuk rel −14, peel −14 dB sebelum mix; room tone di bawah seluruh cut. Loudness final −16 LUFS tetap urusan perakitan (map-timeline L1).

## 7. QC (tambahan untuk G4)

- Tidak ada potongan yang menimpa label polity, marker, atau potongan lain (cek `overlap kept` = 0 + mata).
- Setiap potongan terbaca milik titik yang benar (garis penuntun bila >40 px; tidak di atas wilayah polity lain).
- Kartu kiri atas = event aktif (tanggal dan judul).
- Rel: strip aktif = event yang sedang berlangsung; simbol node = jenis event yang sama dengan marker peta.
- Setiap angka/tanggal/nama/lambang di layar ada di lembar fakta dengan sumber.
- Anchor (K11) terlihat di setiap frame: di layar, atau panah tepi dengan jarak yang benar; status utuh/pecah sesuai tanggal beat.
- Kursor phase bar dan garis kini pelacak = tanggal beat aktif; baris pelacak yang menyala = keluarga strip aktif = warna strip keluarga di kartu.
- Warna keluarga di kartu, tag, cincin node, dan strip rel konsisten dengan `peta-keluarga.json`; tidak ada garis relasi untuk tautan [perlu sumber].
- Tidak ada frame di mana semua diam (drift kamera 0,5 %/dtk menjamin ini).
- **K16 Polity yang disebut harus terlabel (L16 map-timeline §0, rev. 2026-12-09 — menggantikan aturan per-pointer 60 px di bawah ini).** Label wajib PER FRAME: polity wajib berlabel bila (a) ada di `polity_aktif` shot itu, atau (b) pointer/marker/tag/kartu di frame itu menamainya atau berada di wilayahnya. Label base (polity event, baked) permanen; polity lain dilabel di **lapisan label dinamis** (tinta miring, halo krem, ≥ 13 px @1080p, fade-in bersama border/pointer, padam 0,5 dtk setelahnya). 19 tetap wajib, 7 dibebaskan — lihat L16. **Gerbang:** cek otomatis `cek_label_polity` (`scripts/cek_label_polity.py`), dijalankan per shot; bila ada polity wajib yang belum berlabel = **GAGAL**. (Aturan lama, DIGANTI rev. 2026-12-09: "untuk setiap pointer yang tag atau VO-nya menamai polity X: label X harus terlihat di frame itu, dan label terdekat ke pointer harus label X. Bila X tidak berlabel, label asing terdekat harus ≥ 60 px [T]" — ambang 60 px itu kini tertunda bersama K15, lihat §8.)

## 8. Celah yang diketahui (jujur)

1. **Base tanpa label belum dipakai.** Base yang ada membawa label polity terbakar; inpainting dicoba dan GAGAL (noda luntur melintasi batas wilayah berwarna). Penghindaran label lewat `deteksi_label.py` + `Layout` adalah tambalan. Perbaikan tuntas: render dari `peta-dunia-1204-event-v4-tanpa-label.png` + lapisan label sendiri berukuran layar konstan.
2. **Resolusi zoom.** Base 4K ±11 px/derajat; zoom dikunci 3,5. Event setingkat kota (Venesia–Zara ±25 px di base) hanya terbaca lewat tag + garis penuntun. Zoom kota butuh base regional beresolusi lebih tinggi.
3. **Label samudra** (warna terang) belum ikut dideteksi `deteksi_label.py`.
4. **Gambar singa** heraldik masih sederhana; versi produksi perlu digambar lebih rapi atau diganti vektor yang digambar sesuai blazon.
5. **Poligon Cliopatria vs titik.** Titik Onon (48,8°U 109,5°T) jatuh di tepi utara poligon Great Jin 1204 — bisa terbaca sebagai wilayah Jin. Cek setiap titik terhadap poligon polity sebelum render; geser + "approx." bila perlu.
6. **Belum diuji dengan VO.** Tes 27 dtk memakai jadwal tetap, bukan onset kata dari `vo-manifest.json`.
7. **Anchor vs zoom.** Pada zoom maks 3,5 (skala benua) event ±200 km dari anchor (Adrianopel) bertumpuk dengan anchor. Perlu base regional resolusi tinggi atau inset lokal Thrace; sementara tag + garis penuntun.
8. **Lokasi tak pasti** (Chakirmaut) ditulis sebagai wilayah ("STEPPE · 1204"), bukan titik bernama.
9. **Garis penuntun panjang di irisan dunia** (Trebizond, Andkhud) masih saling silang — perlu kandidat posisi per tag.
10. **Biaya render:** 27 dtk (810 frame) = ±95 dtk dinding di 4 core (±0,16 detik CPU/frame). Episode 40 mnt (72.000 frame) diperkirakan ±2,3 jam di 4 core **[T]** — belum diukur.

### Aturan pencegahan Opus yang TERTUNDA (belum ditempel — menunggu keputusan Skipper)

Dari konsultasi pin Song China 2026-12-09 (`~/workspace/konsultasi-opus-pin-song-china-20261209.md` §3). Teks persis ada di sana; jangan tempel sebelum keputusan di bawah ini dijawab, karena tiap aturan mengunci ambang/perilaku yang masih terbuka.

- **K15 — Uji kebenaran pointer.** Setiap pointer menyatakan `polity_harap` + `darat|laut`; lulus hanya bila pusatnya di polity yang benar + di darat, celah tepi-jejak ke polity asing ≥ 8 px layar, ke kotak label asing ≥ 8 px, dan jejak tidak menutupi huruf label mana pun. Gerbang: cek `cek_pointer` di `build()` sebelum render → `out/cek_pointer.csv`. **Menunggu:** keputusan butir 4 (pin menutupi label sendiri/label Angevin di zoom dunia — diterima, atau pin dikecilkan di Z1?) dan kalibrasi ambang [T] (celah 8 px) dengan mata Skipper.
- **K17 — Tag mengikuti kata VO.** Tag nama tempat/polity (dan baris rel yang sama) di-slap pada onset kata itu dalam VO (jendela −0,1…+0,3 dtk, timestamp kata dari forced alignment — bukan onset baris/proporsi karakter); teks tag WAJIB memuat kata yang diucapkan. Gerbang: cek `cek_tag_vo` (butuh vo-manifest dengan timestamp per kata; bila belum ada, cek ini sendiri GAGAL). **Menunggu:** keputusan butir 3 (ketidakcocokan prolog S008/S009/S010/S012 — ubah teks tag, ubah naskah, atau jadikan F tambalan tanpa VO?) dan timestamp per kata (belum tersedia — `assets.json` hanya punya onset per baris).
- **K18 — Warna keluarga vs isian peta (catatan, bukan GAGAL).** ΔE2000 warna keluarga terhadap setiap isian polity ≥ 15 [T]; bila kurang, catat dan minta mata Skipper. **DIPUTUSKAN Skipper 2026-12-09 (B2, review Opus revisi Song v2):** F → hijau Song (34,110,60), E → umber Kerait/Naiman (150,98,58) — menggantikan F lama (176,64,118) yang hampir sama dengan isian Sena (204,62,108). K18 tetap berlaku sebagai catatan untuk warna baru.
