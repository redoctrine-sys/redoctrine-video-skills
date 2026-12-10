---
name: assembly-and-delivery
description: "Stitch AI clips into a finished video: ffmpeg concat, transitions, title cards, watermarks, subtitles, and platform exports (16:9, 9:16, 1:1). Use when individual clips exist and need to become one video."
---

# Assembly and Delivery

Generated clips are raw material, not a video. Assembly is where it becomes
one: clips joined, paced, titled, subtitled, and exported for wherever it
plays. Do it with ffmpeg and a script, not by hand in an editor. Scripts are
repeatable, and AI video projects re-render constantly.

## The workflow

1. **Verify the clips.** Same codec, resolution, and frame rate before
   joining (`references/stitching.md`). Mismatched clips are the #1 concat
   failure.
2. **Join them.** `scripts/concat.py`: checks, concatenates losslessly, and
   verifies the result. Transitions go between clips that need them, not
   everywhere.
3. **Finish it.** Title cards, watermark, burned-in or sidecar subtitles,
   credits. The small things are what make it look released instead of
   rendered. For map-timeline (World When): subtitles are **burn-in** (locked,
   map-timeline §0 L1) and the closing **credit card is mandatory**, built
   from the ledger (music/SFX per track, footage/photo sources, map credit,
   AI disclosure) — a production without a credit card is an incomplete
   package.
4. **Export per platform.** 16:9 master, then 9:16 and 1:1 crops for social
   (`references/exports.md`). Never upscale; crop or pad.

## Rules that don't bend

- **Master first, always.** One full-quality 16:9 master (H.264 or H.265,
  high bitrate). Every platform export derives from the master. Never
  export a platform cut from another platform cut. Map-timeline master:
  **1280×720**, 16:9, **−16 LUFS** integrated (map-timeline §0 L1) — not
  1080p.
- **Check the joins.** Watch 2 seconds on each side of every cut. AI clips
  drift at their tails; the join is where it shows.
- **Transitions are punctuation.** Cuts for energy, dissolves for time
  passing, fades for beginnings and endings. A transition on every cut is
  the video equivalent of typing in all caps.
- **Audio is part of assembly.** Room tone under everything, fades on the
  master head and tail. (Full mix: `../dialogue-and-audio/references/mix.md` — its "−14 LUFS for
YouTube" does NOT apply to map-timeline, which is locked at −16 LUFS
integrated, map-timeline §0 L1.)
- **Keep the project reproducible.** The concat script, the clip list, the
  subtitle file, the export commands. All in the project folder. When clip
  4 gets regenerated next week, re-running the build should take one command.

## Map-timeline (World When) — target & layout terkunci

Assembly for a map-timeline episode follows map-timeline §0 L1/L12/L13 and
§4 (format episode `format/v<version>.json`, peta v4), not the generic defaults above:

- **Master: 1280×720, 16:9, 30 fps (diputuskan Skipper 2026-12-08), −16 LUFS integrated, subtitles burned in.**
- **Frame layout:** from map-timeline §0 L13/§4 + the episode's `format/v<version>.json`; the event layer from `map-collage-events`. Numbers are not copied here.
- **Subtitle map-timeline (diputuskan Opus 2026-12-08):** burn-in, maks 42 karakter/baris, 2 baris/cue, ≤20 karakter/detik, durasi cue 1,0–7 dtk, jeda antar-cue 2 frame; pecah di batas kalimat/klausa, nama tidak dipotong, baris bawah lebih panjang; timing cue dari kata_ts bila ada, bila tidak estimasi proporsional karakter dalam rentang suara baris. Panel masuk pada onset_s + offset_s − 0,20 dtk (crossfade 400 ms), ditahan menurut amandemen 7c (12 dtk bila event berikutnya ≥16 dtk lagi; selain itu min 6 dtk); panel↔rel↔ticker 0 frame.
- **Full-screen is REVOKED** — event cards are pop-up panels over the map,
  never fullscreen. **Timeline-left is WRONG** for this format.
- **Map v4:** base 3840×2160, olive watercolor wash + SR_50M relief, sea =
  uncolored paper, no piano-key frame, no globe edge line; polity borders
  do NOT appear on the base map (active polity + its direct neighbors only);
  each event region in its own bold colour (8 in the 1204 pilot, incl. Southern Song); M1/M2 hidden by default.
- Do not re-lay-out the frame: the rail, panel, subtitle band, ticker, and
  legend positions are locked.
- **Who assembles.** One-pass frame + audio render by the **episode builder** reading only the shot plan (pilot: `anim_3menit.py` in the map-collage working folder — NOT yet inside any skill; see redoctrine-video §11). It places each VO WAV at `t_mulai_s + jeda_pra_vo_dtk` and builds the SRT from the same times (map-timeline §4 S7 sync gate), then mixes and normalises (see next bullet). **Code status 2026-12-10:** the pilot builder writes the VO track only (`anim_3menit.py` `build_audio`/`mux`); its `loudness()` only MEASURES. Mixing and final loudnorm do not exist in code yet. `peta/render_90s_v4.py` + `build_audio_v4.py` are the OLD 90-second test renderer (timeline left, thumbnails) — never use them. `scripts/concat.py` only joins segment renders that share codec/size/fps/pix_fmt. `render-video` is NOT used (stub). k9_tools/`render.py` is NOT used.
- **Final audio mix (map-timeline; owner = episode builder; tool NOT YET BUILT).** Inputs: the placed VO track (S7 sync), the music placements from `pencipta-bgm-sfx` §12 (7 tracks / 10 placements, bed 18–22 LU under VO, **no ducking**), and an SFX cue list `sfx_cues.json` that the builder WRITES from its own event timeline (one cue per slap, per 2 typed letters, marker stroke, camera move, rail step, peel; map-collage-events §6 levels; identical cues < 3 frames merged, A6), each cue pointing to a licensed file from the pencipta ledger (synthetic placeholders in `map-collage-events/scripts/sfx/` = FAIL for final). Room tone under the whole cut. Then one loudnorm pass `I=-16:TP=-1.5`, encode, re-measure with `ebur128=peak=true`. **Gate:** I = −16 ±0.5 LUFS, TP ≤ −1.0 dBTP (map-timeline §3.10); `sfx_cues.json` and the music placement list exist, with `shot_plan_sha256`; FAIL if the final file has VO only, or any placeholder SFX. Until this exists, a render is an ANIMATIC, not a v1.
- **G-AUTO consequence.** The video-creator checks that need `project.json`
  (`qc_all --project`, `k9_tools coverage`, `qc_aset_ulang.py`) have no
  input on this path. Until an equivalent project file or rewritten checks
  exist, report those checks as NOT MEASURED, never as PASS.
- **Pre-assembly gate (refuse to start if any fails):**
  1. `shot_plan.json` contains none of: "full-screen", "fullscreen",
     "layar penuh", timeline "kiri"/"left", "thumbnail" (map-timeline §8(i)).
     Any hit = the shot plan is stale, so stop and return it to
     story-and-shots.
  2. Every event shot has its panel image approved (review_kontinuitas,
     one Delacroix style, different per event, "AI generated" label on
     generated stills).
  3. A sample of rendered map frames (one per event, plus each pull-back)
     has passed the review_kontinuitas map-timeline checks.
- **Name warning.** `proyek-pilot/peta/tes-90-detik-v4.mp4` is NOT the
  locked map v4 / layout v6.4 (it uses one terracotta for all 7 polities,
  timeline on the left with thumbnails, legend bottom-left). Never use it
  as a layout or map reference.
- **Exports.** For map-timeline the YouTube master carries burned-in
  subtitles; the `.srt`/`.vtt` is a companion file, not the delivery
  method (overrides `references/exports.md`). Never transcode to 1920×1080
  (overrides `references/stitching.md`). No 9:16 / 1:1 derivatives and no
  watermark until Skipper decides (see open questions): a centre crop
  cuts the rail, and every corner is occupied in v6.4.
