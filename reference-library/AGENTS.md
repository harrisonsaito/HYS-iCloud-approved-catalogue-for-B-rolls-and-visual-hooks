# AGENTS.md — Return to Self Reference Media Library

This file is the universal handover guide for **any AI agent or human editor** (Codex, Claude Code, Cursor, Manus, Gemini, Hyper Frames, or a freelance video editor) working on Harrison Saito's **Return to Self** content.

Read `MANIFEST.json` first to look up exact paths, durations, loudness metrics, resolutions, SHA-256 hashes, emotional arcs, tags, and template query parameters without scanning folders or guessing filenames.

## Core brand and visual rules

1. **Less is more.** Let Harrison's voice, pacing, and restrained animation carry the meaning. Never crowd a frame with slide-deck paragraphs, bullet boxes, or textbook callouts.
2. **Signature matchstick-start hooks.** A signature Return to Self hook motif is a warm matchstick strike emerging out of dusk/stillness (`BRO-11` matchstick B-roll + `SFX-01` matchstick ignition Foley + `MG-09` match-strike ignition overlay + `MUS-11` *First Spark*). Keep it tactile, calm, and understated—never flashy CGI fire.
3. **Keep captions box-free.** Use `Nunito` bold off-white (`#FAF7F2`) with terracotta emphasis (`#E2956B`) and a soft drop shadow (`motion-graphics/subtitles/return-to-self-9x16.ass`). Never use opaque black boxes (`BorderStyle 3`) or neon highlights.
4. **Protect mobile safe zones.** On `1080x1920` exports, keep text and key visuals inside `y: 220..1560`, `x: 80..930` so TikTok and Instagram UI overlays never clip content.
5. **Stay grounded and authentic.** No AI-generated human faces, no fabricated family photos, no hustle-culture hype, and no retired generic-spirituality or Full Moon tropes. Pair `MG-06` only with Harrison's verified archival photos (`catalogue.json`).
6. **No audio attribution needed.** All 15 `MUS-01`–`MUS-15` tracks and 4 `SFX-01`–`SFX-04` Foley cues are original zero-attribution assets created for Return to Self.

## Folder map

- `MANIFEST.json` — Structured catalog of every asset (local paths, direct `download_url`, ZIP `bundle_url`, durations, LUFS, resolutions, SHA-256 hashes, emotional arcs, tags, and template parameters).
- `brand/brand-tokens.json` and `brand/fonts/` — Locked colour palette and self-contained local OFL fonts (`Cormorant Garamond`, `Lora`, `Nunito`).
- `music/voice-ready/` — Default choice under talking-head speech (`MUS-01`–`MUS-15`). Mastered to `-25.5` to `-26.5 LUFS` with vocal-pocket EQ carved at `900 Hz` and `2.4 kHz`.
- `music/masters/` — Full-level versions (`~-16 LUFS`) for silent openings, intros/outros, or custom ducking.
- `sfx/masters/` — Four restrained organic Foley stingers (`SFX-01` matchstick strike, `SFX-02` soft bronze rin bell, `SFX-03` cedar wood tap, `SFX-04` archival paper turn).
- `b-roll/9x16/` and `b-roll/16x9/` — Sixteen silent, face-free 8-second visual metaphors (`BRO-01`–`BRO-16`) in both vertical (Reels/TikTok/Shorts) and widescreen (YouTube long-form).
- `motion-graphics/templates/` — Twelve minimal, animation-led HTML/SVG/JS components (`MG-01`–`MG-12`) with deterministic `window.renderAt(timeSec)` and URL query parameters.
- `motion-graphics/previews/` — Ready-to-drop `1080x1920` 30fps H.264 MP4 renders.
- `motion-graphics/alpha/` — Ready-to-drop transparent VP9 WebM (`yuva420p`) overlays (`MG-04`–`MG-12`).
- `motion-graphics/render_template.py` — One-command Playwright + FFmpeg renderer for customizing any template.

## Mood-to-asset pairing matrix

| Emotional Arc / Theme | Music (`voice-ready/`) | B-Roll (`9x16/` or `16x9/`) | Motion Graphic & SFX |
|---|---|---|---|
| **Signature matchstick hook / truth reveal** | `MUS-11` First Spark | `BRO-11` matchstick strike in dusk | `MG-09` match-strike hook + `SFX-01` match strike |
| **Boundaries without guilt / outgrowing patterns** | `MUS-12` Outgrowing the Shell | `BRO-14` bare feet grounding, `BRO-03` unclenching hand | `MG-12` boundary circle + `SFX-03` wood tap |
| **Relational safety / vulnerability / couples** | `MUS-13` Before the Words | `BRO-08` hand on chest, `BRO-04` tea steam | `MG-11` quiet question + `MG-08` breath rings |
| **Contemplative Shingon depth / sacred stillness** | `MUS-14` Cedar and Stillness | `BRO-12` cedar incense smoke, `BRO-16` quiet dojo light | `MG-07` enso outro + `SFX-02` soft rin bell |
| **Archival family/father story / homecoming** | `MUS-15` Home to Yourself | `catalogue.json` verified photos + `BRO-07` timber room | `MG-06` archival photo frame + `SFX-04` paper turn |
| Grief, caregiving, quiet exhaustion | `MUS-01` Rain on the Engawa | `BRO-02` rain window, `BRO-13` sumi ink water bloom | `MG-04` hook + `MG-07` enso outro |
| Family / father wounds, silent endurance | `MUS-02` Weight Carried | `BRO-07` timber sunbeam, `BRO-05` misty dawn | `MG-06` archival photo + `MG-11` quiet question |
| 5-step Return to Self somatic method | `MUS-03` Exhale and Return | `BRO-01` shoji light, `BRO-14` bare feet grounding | `MG-01` 5-step spine + `MG-05` marker |
| Self-compassion, reparenting, perfectionism | `MUS-04` Hand on Chest | `BRO-15` pen pause on journal, `BRO-08` hand on chest | `MG-10` unravelling thread + `MG-03` somatic body |
| Anger, conflict, calm boundaries | `MUS-05` Beneath the Anger | `BRO-13` sumi ink bloom, `BRO-03` unclenching hand | `MG-02` waveform shift + `MG-12` boundary circle |
| Release, relief, post-breakthrough ease | `MUS-06` After the Shift | `BRO-05` misty dawn, `BRO-10` dappled leaves | `MG-10` unravelling thread + `MG-07` enso outro |
| Loosening perfectionism, presence, lightness | `MUS-07` Room to Play | `BRO-10` dappled leaves, `BRO-15` pen pause | `MG-04` hook + `MG-07` enso outro |
| Grounded strength, martial arts composure | `MUS-08` Quiet Discipline | `BRO-16` quiet dojo sunlight, `BRO-03` unclenching hand | `MG-05` chapter marker + `SFX-03` wood tap |
| Burnout, late-night overthinking, stillness | `MUS-09` Late Night Noise | `BRO-09` phone facedown, `BRO-06` ocean ripples | `MG-10` unravelling thread + `MG-08` breath rings |
| YouTube long-form ambient bed | `MUS-10` Morning Shoji (150s) | `16x9/BRO-01`, `BRO-12`, `BRO-16`, `BRO-10` | `MG-07` enso outro + `SFX-02` soft rin bell |

## Copy-paste FFmpeg commands

### Mix speech (`-19 LUFS`) with voice-ready bed + signature matchstick SFX

```bash
ffmpeg -y \
  -i a_roll.mp4 \
  -stream_loop -1 -i music/voice-ready/MUS-11_first-spark_voice-bed.mp3 \
  -i sfx/masters/SFX-01_matchstick-strike-ignition.mp3 \
  -filter_complex "\
    [0:a]loudnorm=I=-19:TP=-2:LRA=9[vox]; \
    [1:a]atrim=0:45,afade=t=in:st=0:d=0.8,afade=t=out:st=42:d=3.0[bed]; \
    [2:a]volume=0.65[sfx]; \
    [vox][bed][sfx]amix=inputs=3:duration=first:normalize=0[aout]" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k output_mixed.mp4
```

### Composite a transparent VP9 alpha overlay onto video

Always place `-c:v libvpx-vp9` **before** `-i` on transparent `.webm` files so FFmpeg preserves the alpha channel.

```bash
ffmpeg -y \
  -i base_1080x1920.mp4 \
  -c:v libvpx-vp9 -i motion-graphics/alpha/MG-09_match-strike-hook_alpha.webm \
  -filter_complex "[0:v][1:v]overlay=0:0:eof_action=pass[vout]" \
  -map "[vout]" -map 0:a? -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy output_hooked.mp4
```

### Burn Return to Self captions using local fonts

```bash
ffmpeg -y -i output_hooked.mp4 \
  -vf "ass=captions.ass:fontsdir=brand/fonts" \
  -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy final_reel.mp4
```

## Customizing motion graphics templates (`MG-01`–`MG-12`)

```bash
python3 motion-graphics/render_template.py \
  motion-graphics/templates/MG-09_match-strike-hook.html \
  --out /tmp/hook.webm --alpha \
  --query "bg=transparent&line1=You don't have to&line2=keep <em>carrying</em> it"
```

- `MG-01_five-step-return-to-self.html` (`9s`, full frame): `words` (5 comma-separated single words), `focus` (`1`–`5`).
- `MG-02_nervous-system-curve.html` (`8s`, full frame): `labels` (`none` for pure wave), `left`, `mid`, `right`.
- `MG-03_somatic-body-map.html` (`8s`, full frame, text-free by default): `whisper` (optional italic line).
- `MG-04_editorial-hook-top.html` (`4.5s`, alpha overlay): `bg` (`transparent`), `line1`, `line2`.
- `MG-05_step-chapter-badge.html` (`4.0s`, alpha overlay): `bg` (`transparent`), `pos` (`top` or `lower`), `num`, `title`.
- `MG-06_archival-photo-frame.html` (`5.5s`, alpha overlay): `bg` (`transparent`), `img` (local photo path), `caption`, `circle` (`show` or `none`).
- `MG-07_closing-reflection-card.html` (`5.0s`, full frame or alpha): `bg` (`dark`, `paper`, or `transparent`), `quote`, `brand`.
- `MG-08_breath-vignette-and-grain.html` (`10.0s` 4s-in/6s-out loop, alpha overlay): `bg` (`transparent`), `cue` (`word` for optional `Inhale`/`Exhale`).
- `MG-09_match-strike-hook.html` (`4.5s`, alpha overlay — signature hook): `bg` (`transparent` or `dark`), `line1`, `line2`, `flare` (`on` or `subtle`).
- `MG-10_tension-to-openness-thread.html` (`7.0s`, full frame or alpha): `bg` (`paper`, `dark`, or `transparent`), `whisper` (optional italic line).
- `MG-11_quiet-question-card.html` (`5.5s`, full frame or alpha): `bg` (`dark`, `paper`, or `transparent`), `q` (supports `<br>` and `<em>`), `sub` (optional short label).
- `MG-12_boundary-self-trust-circle.html` (`8.0s`, full frame or alpha): `bg` (`paper`, `dark`, or `transparent`), `whisper` (optional italic line).
