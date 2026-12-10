# Daftar skill fondasi redoctrine-video v0.1.0

16 skill (14 fondasi + map-collage-events + orchestrator) yang sudah direview Opus dan diperbaiki. Versi dicatat apa adanya dari berkas VERSION atau header SKILL.md — bila tidak ada, ditulis "tanpa versi" (jangan diasumsikan). Jalur relatif terhadap workspace (bukan di dalam repo ini).

| # | Skill | Versi | Jalur asli | Memiliki (satu baris) |
|---|---|---|---|---|
| 1 | map-timeline | 0.1.0 (DRAFT) | `custom-skills/map-timeline` | Episode dokumenter peta-timeline end-to-end; format v4/v6.4 terkunci; gerbang P0–G5 |
| 1b | map-collage-events | 0.2.0 (DRAFT) | `skills/map-collage-events` (repo ini) | Lapisan event kolase map-timeline (L14): mode panel/kolase, kartu kiri atas, heraldik terbukti, rel V4, zoom out dunia; mesin render Python/PIL + SFX placeholder |
| 2 | script-forge | 2.4.0 | `redoctrine-video-skills/skills/script-forge` (kanonik; `custom-skills/script-forge` = salinan) | Naskah terkunci (header, peta beat, tabel baris, naskah bersih TTS); gerbang G2 |
| 3 | story-and-shots | tanpa versi | `redoctrine-video-skills/skills/story-and-shots` (kanonik; `custom-skills/story-and-shots` = symlink ke sini; upstream `universal-video-skills` = asal, tidak dipakai) | Shot plan (`shot_plan.json`, lint `rencana_cek.py`); pemilik teks rel/panel; gerbang G3, G-teks |
| 4 | video-prompt-craft | tanpa versi | `redoctrine-video-skills/skills/video-prompt-craft` (kanonik; `custom-skills/video-prompt-craft` = symlink ke sini; upstream `universal-video-skills` = asal, tidak dipakai) | Brief/prompt per shot (gramatika 8 slot / JSON); hardening + anti-anakronisme |
| 5 | produksi-vo | 0.4.0 | `custom-skills/produksi-vo` | VO + `vo-manifest.json` v1.0 (penggaris waktu tunggal); gerbang G-VO 7 butir |
| 6 | pencipta-bgm-sfx | tanpa versi | `custom-skills/pencipta-bgm-sfx` | Musik latar + SFX terpilih + audit lisensi; gerbang 0/1/2/3/5 + G-HUMAN |
| 7 | footage-finder | v0.5 (header SKILL.md) | `custom-skills/footage-finder` | Pencarian + pembuktian aset visual per shot; paket + ledger; gerbang G-FOOTAGE |
| 8 | nano-banana-artwork | tanpa versi | `claude-skills/nano-banana-artwork` (kanonik; monorepo = salinan tersanitasi) | Generate artwork/still (Nano Banana Pro = `gemini-3-pro-image-preview`); cek fakta per still |
| 9 | video-creator | tanpa versi | `custom-skills/video-creator` | Produksi video Lane A; gerbang G-SCRIPT-IN → G-FOOTAGE → G-SOUND → G-BIAYA → G-AUTO → G-HUMAN |
| 10 | assembly-and-delivery | tanpa versi | `redoctrine-video-skills/skills/assembly-and-delivery` (kanonik; `custom-skills/assembly-and-delivery` = symlink ke sini; upstream `universal-video-skills` = asal, tidak dipakai) | Penyambungan klip, finishing, ekspor platform, credit card; gerbang pra-rakit |
| 11 | render-video | tanpa versi | `free_stick_man_video_skill/skills/render-video` | Spesifikasi 5 gerbang QC + QC teknis jujur `qc_verifier.py` (gerbang 1/2/4/5 terukur, 3 TIDAK TERUKUR; LOLOS hanya bila semua terukur). **BUKAN renderer** (`chunk_render.py` keluar 2); perakit map-timeline = builder episode. **TETAP di bundel** (Skipper 2026-12-10 19:10, S-4; isi diperbaiki di monorepo 2026-12-10 malam — `custom-skills/render-video` masih symlink ke upstream ini, belum memuat perbaikan) |
| 12 | video-analyzer | 3.9.1 | `custom-skills/video-analyzer` | Bedah video jadi berlapis; salah satu dari tiga lapis G4; mode banding |
| 13 | video-qa | tanpa versi | `redoctrine-video-skills/skills/video-qa` (kanonik; `custom-skills/video-qa` = symlink ke sini; upstream `universal-video-skills` = asal, tidak dipakai) | QC per shot (ship/fix/cut); salah satu dari tiga lapis G4; catatan ≠ lulus |
| 14 | review_kontinuitas | tanpa versi | `custom-skills/review_kontinuitas` | Kewajaran isi frame vs cerita/fakta/shot bersaudara; salah satu dari tiga lapis G4 |

## Catatan

- **Satu-satunya versi terkonfirmasi lewat berkas VERSION:** map-timeline 0.1.0, map-collage-events 0.2.0, script-forge 2.4.0, produksi-vo 0.4.0, video-analyzer 3.9.1, redoctrine-video 0.1.0. footage-finder v0.5 hanya dari header SKILL.md.
- **produksi-vo:** VERSION diselaraskan 0.4.0 (2026-12-10); selisih lama 0.2.0 vs 0.3.0 selesai.
- **Diskrepansi footage-finder:** deskripsi skill masih "v0.4", header SKILL.md berkata v0.5. Pakai header sebagai acuan.
- **Rantai gerbang video-creator di atas adalah rantai skill itu sendiri.** Di pipeline redoctrine-video: **G-HUMAN = G5** (hanya sesudah G4) dan **G-BIAYA menyamping** (wajib sebelum panggilan berbayar pertama di tahap mana pun) — SKILL.md §3.
- **Di luar bundel** (dirujuk rancangan §24, tidak diatur orchestrator ini): `audio-analyzer`, `script-analyzer`, `new-video`, `captions-overlay`. `casting-suara`, `character-consistency`, `muse_agent_video_relay`, dan `stickman-by-richy` kini diatur di tabel §2 SKILL.md (baris 5c–5f).
- **Repo upstream (JANGAN push ke sini):** `universal-video-skills` → `github.com/svenkatreddy/universal-video-skills`; `free_stick_man_video_skill` → `github.com/i-amraj/free_stick_man_video_skill`. Publikasi skill ini dan fondasinya ke `github.com/redoctrine-sys` memakai repo baru per skill, di-scrub — bukan push ke upstream tersebut.
