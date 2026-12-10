# AGENTS.md — Return to Self Reference Media Library

This file is the universal handover guide for **any AI agent or human editor** (Codex, Claude Code, Cursor, Manus, Gemini, Hyper Frames, or a freelance video editor) working on Harrison Saito's **Return to Self** content.

Read `MANIFEST.json` first to look up exact local paths, direct GitHub Release `download_url` links, durations, loudness metrics, resolutions, SHA-256 hashes, emotional arcs, tags, and template query parameters without scanning folders or guessing filenames.

## Quick start (fetch binary media)

Lightweight files (docs, JSON manifests, brand tokens, local OFL fonts, HTML/SVG motion-graphics templates, `.ass` captions, `render_template.py`, and the browser gallery) are committed directly in Git.

Binary media files (`music/`, `b-roll/`, `motion-graphics/previews/`, `motion-graphics/alpha/`) are hosted in GitHub Release [`v1.0-return-to-self-library`](https://github.com/harrisonsaito/HYS-iCloud-approved-catalogue-for-B-rolls-and-visual-hooks/releases/tag/v1.0-return-to-self-library).

Fetch everything locally in one command (unpacked paths match `MANIFEST.json` and are gitignored automatically):

```bash
./reference-library/download_media.sh
```

Or fetch only the packs you need:

```bash
./reference-library/download_media.sh --music --broll-9x16 --mg
```

To fetch a single file without downloading a full ZIP, read its `download_url` directly from `MANIFEST.json` and run `curl -fSL <download_url> -o <path>`.

## Core brand and visual rules

1. **Less is more.** Let the spoken voice, pacing, and motion carry the meaning. Never crowd a frame with slide-deck paragraphs, bullet boxes, or textbook callouts.
2. **Keep captions box-free.** Use `Nunito` bold off-white (`#FAF7F2`) with terracotta emphasis (`#E2956B`) and a soft drop shadow (`motion-graphics/subtitles/return-to-self-9x16.ass`). Never use opaque black boxes (`BorderStyle 3`) or neon highlights.
3. **Protect mobile safe zones.** On `1080x1920` exports, keep text and key visuals inside `y: 220..1560`, `x: 80..930` so TikTok and Instagram UI overlays never clip content.
4. **Stay grounded and authentic.** No AI-generated human faces, no fabricated family photos, no hustle-culture hype, and no retired generic-spirituality or Full Moon workshop tropes. Pair `MG-06` only with Harrison's verified archival photos from the repository root (`catalogue.json`).
5. **No music attribution needed.** All ten `MUS-01` to `MUS-10` tracks are original assets created for Return to Self.

## Folder map

- `MANIFEST.json` — Structured catalog of every asset (local paths, direct `download_url`, ZIP `bundle_url`, durations, LUFS, resolutions, SHA-256 hashes, emotional arcs, tags, and template parameters).
- `download_media.sh` — One-command fetcher for the four release ZIP bundles (`music`, `broll-9x16`, `broll-16x9`, `mg`).
- `SHA256SUMS.txt` — Full SHA-256 checksums for all 53 media files and 4 release ZIP bundles.
- `brand/brand-tokens.json` — Locked colour palette, local font paths, safe zones, motion easing, and audio loudness targets.
- `brand/fonts/` — Self-contained OFL fonts (`Cormorant Garamond`, `Lora`, `Nunito`). Always render locally without fetching remote fonts.
- `music/voice-ready/` — Default choice under talking-head speech. Mastered to `-25.5` to `-26.5 LUFS` with vocal-pocket EQ carved at `900 Hz` and `2.4 kHz`.
- `music/masters/` — Full-level versions (`~-16.3 LUFS`) for silent openings, intros/outros, or custom ducking.
- `b-roll/9x16/` and `b-roll/16x9/` — Ten silent 8-second face-free clips (`BRO-01` to `BRO-10`) in both vertical (Reels/TikTok/Shorts) and widescreen (YouTube long-form).
- `motion-graphics/templates/` — Eight minimal, animation-led HTML/SVG/JS components (`MG-01` to `MG-08`) with deterministic `window.renderAt(timeSec)` and URL query parameters.
- `motion-graphics/previews/` — Ready-to-drop `1080x1920` 30fps H.264 MP4 renders.
- `motion-graphics/alpha/` — Ready-to-drop transparent VP9 WebM (`yuva420p`) overlays for `MG-04` through `MG-08`.
- `motion-graphics/render_template.py` — One-command Playwright + FFmpeg renderer for customizing any template.
- `review/index.html` — Interactive gallery (streams live from GitHub Release URLs on GitHub Pages, or plays local files after `download_media.sh`).

## Mood-to-asset pairing matrix

Choose assets by emotional arc across both women's and men's coaching themes.

| Emotional Arc / Theme | Music (`voice-ready/`) | B-Roll (`9x16/` or `16x9/`) | Motion Graphic (`MG-XX`) |
|---|---|---|---|
| Grief, caregiving, quiet exhaustion | `MUS-01` Rain on the Engawa | `BRO-02` rain window, `BRO-04` tea steam | `MG-04` hook + `MG-07` enso outro |
| Family / father wounds, silent endurance | `MUS-02` Weight Carried | `BRO-07` timber sunbeam, `BRO-05` misty dawn | `MG-06` archival photo + `MG-04` hook |
| 5-step Return to Self somatic method | `MUS-03` Exhale and Return | `BRO-01` shoji light, `BRO-08` hand on chest | `MG-01` 5-step spine + `MG-05` marker |
| Self-compassion, reparenting, perfectionism | `MUS-04` Hand on Chest | `BRO-08` hand on chest, `BRO-04` tea steam | `MG-03` somatic body + `MG-08` breath rings |
| Anger, conflict, calm boundaries | `MUS-05` Beneath the Anger | `BRO-03` unclenching hand, `BRO-06` ocean ripples | `MG-02` waveform shift + `MG-05` marker |
| Release, relief, post-breakthrough ease | `MUS-06` After the Shift | `BRO-05` misty dawn, `BRO-10` dappled leaves | `MG-07` enso outro |
| Loosening perfectionism, presence, lightness | `MUS-07` Room to Play | `BRO-10` dappled leaves, `BRO-01` shoji light | `MG-04` hook + `MG-07` enso outro |
| Grounded strength, martial arts composure | `MUS-08` Quiet Discipline | `BRO-03` unclenching hand, `BRO-01` shoji light | `MG-05` chapter marker |
| Burnout, late-night overthinking, stillness | `MUS-09` Late Night Noise | `BRO-09` phone facedown, `BRO-06` ocean ripples | `MG-02` waveform shift + `MG-08` breath rings |
| YouTube long-form bed / meditative reflection | `MUS-10` Morning Shoji (150s) | `16x9/BRO-01`, `BRO-04`, `BRO-05`, `BRO-10` | `MG-07` enso outro |

## Copy-paste FFmpeg commands

Run from inside `reference-library/` (or prefix paths with `reference-library/`).

### Mix speech (`-19 LUFS`) with a voice-ready music bed

```bash
ffmpeg -y \
  -i a_roll.mp4 \
  -stream_loop -1 -i music/voice-ready/MUS-03_exhale-and-return_voice-bed.mp3 \
  -filter_complex "\
    [0:a]loudnorm=I=-19:TP=-2:LRA=9[vox]; \
    [1:a]atrim=0:45,afade=t=in:st=0:d=0.8,afade=t=out:st=42:d=3.0[bed]; \
    [vox][bed]amix=inputs=2:duration=first:normalize=0[aout]" \
  -map 0:v -map "[aout]" -c:v copy -c:a aac -b:a 192k output_mixed.mp4
```

### Composite a transparent VP9 alpha overlay onto video

Always place `-c:v libvpx-vp9` **before** `-i` on transparent `.webm` files so FFmpeg preserves the alpha channel.

```bash
ffmpeg -y \
  -i base_1080x1920.mp4 \
  -c:v libvpx-vp9 -i motion-graphics/alpha/MG-04_editorial-hook-top_alpha.webm \
  -filter_complex "[0:v][1:v]overlay=0:0:eof_action=pass[vout]" \
  -map "[vout]" -map 0:a? -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy output_hooked.mp4
```

### Burn Return to Self captions using local fonts

```bash
ffmpeg -y -i output_hooked.mp4 \
  -vf "ass=captions.ass:fontsdir=brand/fonts" \
  -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy final_reel.mp4
```

## Customizing motion graphics templates

All templates are minimal by default so animation does the storytelling. Override optional text or photo inputs via `--query`:

```bash
python3 motion-graphics/render_template.py \
  motion-graphics/templates/MG-05_step-chapter-badge.html \
  --out /tmp/step2.webm --alpha \
  --query "bg=transparent&num=02&title=Recognise"
```

- `MG-01_five-step-return-to-self.html` (`9s`, full frame): `words` (5 comma-separated single words), `focus` (`1`–`5`).
- `MG-02_nervous-system-curve.html` (`8s`, full frame): `labels` (`none` for pure wave with zero text), `left`, `mid`, `right`.
- `MG-03_somatic-body-map.html` (`8s`, full frame, text-free by default): `whisper` (optional short italic line at bottom).
- `MG-04_editorial-hook-top.html` (`4.5s`, alpha overlay): `bg` (`transparent`), `line1`, `line2`.
- `MG-05_step-chapter-badge.html` (`4.0s`, alpha overlay): `bg` (`transparent`), `pos` (`top` or `lower`), `num`, `title`.
- `MG-06_archival-photo-frame.html` (`5.5s`, alpha overlay): `bg` (`transparent`), `img` (local photo path), `caption` (optional short whisper), `circle` (`show` or `none`).
- `MG-07_closing-reflection-card.html` (`5.0s`, full frame or alpha): `bg` (`dark`, `paper`, or `transparent`), `quote`, `brand` (empty to hide).
- `MG-08_breath-vignette-and-grain.html` (`10.0s` 4s-in/6s-out loop, alpha overlay, text-free by default): `bg` (`transparent`), `cue` (`word` to add soft `Inhale`/`Exhale` whisper).
