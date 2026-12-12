# AGENTS.md — Return to Self Reference Media Library

This file is the universal handover guide for **any AI agent or human editor** (Codex, Claude Code, Cursor, Manus, Gemini, Hyper Frames, or a freelance video editor) working on Harrison Saito's **Return to Self** content.

Read `MANIFEST.json` first to look up exact paths, durations, loudness metrics, resolutions, SHA-256 hashes, emotional arcs, tags, and template query parameters without scanning folders or guessing filenames.

## Core brand and visual rules

1. **Less is more.** Let Harrison's voice, pacing, and restrained animation carry the meaning. Never crowd a frame with slide-deck paragraphs, bullet boxes, or textbook callouts.
2. **Signature matchstick motif (Open + Close).** Open hooks with a warm matchstick strike emerging out of dusk (`BRO-11` + `SFX-01` + `MG-09` + `MUS-11`), and close reflective arcs with the poetic bookend — a steady flame gently blown out into a silver smoke wisp (`BRO-17` + `SFX-05`). Keep it tactile, calm, and understated — never flashy CGI fire.
3. **Keep captions box-free.** Use `Nunito` bold off-white (`#FAF7F2`) with terracotta emphasis (`#E2956B`) and a soft drop shadow (`motion-graphics/subtitles/return-to-self-9x16.ass`). Never use opaque black boxes (`BorderStyle 3`) or neon highlights.
4. **Protect mobile safe zones.** On `1080x1920` exports, keep text and key visuals inside `y: 220..1560`, `x: 80..930` so TikTok and Instagram UI overlays never clip content.
5. **Stay grounded and authentic.** No AI-generated human faces, no fabricated family photos, no hustle-culture hype, and no retired generic-spirituality or Full Moon tropes. Pair `MG-06` only with Harrison's verified archival photos (`catalogue.json`).
6. **No audio attribution needed.** All 20 `MUS-01`–`MUS-20` tracks and 8 `SFX-01`–`SFX-08` Foley cues are original zero-attribution assets created for Return to Self.

## Folder map

- `MANIFEST.json` — Structured catalog of every asset (local paths, direct `download_url`, ZIP `bundle_url`, durations, LUFS, resolutions, SHA-256 hashes, emotional arcs, tags, and template parameters).
- `brand/brand-tokens.json` and `brand/fonts/` — Locked colour palette and self-contained local OFL fonts (`Cormorant Garamond`, `Lora`, `Nunito`).
- `music/voice-ready/` — Default choice under talking-head speech (`MUS-01`–`MUS-20`). Mastered to `-25.5` to `-26.5 LUFS` with vocal-pocket EQ carved at `900 Hz` and `2.4 kHz`.
- `music/masters/` — Full-level versions (`~-16 LUFS`) for silent openings, intros/outros, or custom ducking.
- `sfx/masters/` — Eight restrained organic Foley stingers (`SFX-01` matchstick strike, `SFX-02` soft bronze rin bell, `SFX-03` cedar wood tap, `SFX-04` archival paper turn, `SFX-05` match flame blow-out, `SFX-06` warm tea pour, `SFX-07` slow somatic exhale, `SFX-08` shoji screen slide).
- `b-roll/9x16/` and `b-roll/16x9/` — Twenty-two silent, face-free 8-second visual metaphors (`BRO-01`–`BRO-22`) in both vertical (Reels/TikTok/Shorts) and widescreen (YouTube long-form).
- `motion-graphics/templates/` — Sixteen minimal, animation-led HTML/SVG/JS components (`MG-01`–`MG-16`) with deterministic `window.renderAt(timeSec)` and URL query parameters.
- `motion-graphics/previews/` — Ready-to-drop `1080x1920` 30fps H.264 MP4 renders.
- `motion-graphics/alpha/` — Ready-to-drop transparent VP9 WebM (`yuva420p`) overlays (`MG-04`–`MG-16`, 13 overlays).
- `motion-graphics/render_template.py` — One-command Playwright + FFmpeg renderer for customizing any template.

## Mood-to-asset pairing matrix

| Emotional Arc / Theme | Music (`voice-ready/`) | B-Roll (`9x16/` or `16x9/`) | Motion Graphic & SFX |
|---|---|---|---|
| **Generational healing / breaking inherited cycles** | `MUS-16` Ends With Me | `BRO-18` kintsugi gold seam, `BRO-07` timber room | `MG-14` generational shift + `SFX-04` paper turn |
| **Relational repair / co-regulation / couples** | `MUS-17` Open Hands, Steady Heart | `BRO-19` two hands on linen, `BRO-08` hand on chest | `MG-15` two-circle co-regulation + `SFX-07` exhale |
| **The somatic pause before reacting / calm authority** | `MUS-18` Before You React | `BRO-22` river stone in clear water, `BRO-03` unclenching hand | `MG-13` the pause gap + `SFX-07` slow exhale |
| **Ordinary peace / sunlit ease after healing** | `MUS-19` Ordinary Morning | `BRO-21` morning linen curtains, `BRO-20` slow tea pour | `MG-16` series opener + `SFX-06` warm tea pour |
| **Extended YouTube long-form dusk reflection** | `MUS-20` Still Water, Deep Roots (150s) | `16x9/BRO-22`, `BRO-18`, `BRO-16`, `BRO-12` | `MG-16` chapter opener + `SFX-08` shoji slide |
| **Signature matchstick hook opener / close** | `MUS-11` First Spark | `BRO-11` match strike (open) / `BRO-17` smoke wisp (close) | `MG-09` match hook + `SFX-01` strike / `SFX-05` blow-out |
| **Boundaries without guilt / outgrowing patterns** | `MUS-12` Outgrowing the Shell | `BRO-14` bare feet grounding, `BRO-03` unclenching hand | `MG-12` boundary circle + `SFX-03` wood tap |
| **Relational safety / vulnerability** | `MUS-13` Before the Words | `BRO-19` two hands on linen, `BRO-04` tea steam | `MG-11` quiet question + `MG-08` breath rings |
| **Contemplative Shingon depth / sacred stillness** | `MUS-14` Cedar and Stillness | `BRO-12` cedar incense smoke, `BRO-16` quiet dojo light | `MG-07` enso outro + `SFX-02` soft rin bell |
| **Archival family/father story / homecoming** | `MUS-15` Home to Yourself | `catalogue.json` verified photos + `BRO-18` kintsugi | `MG-06` archival photo frame + `SFX-04` paper turn |
| Grief, caregiving, quiet exhaustion | `MUS-01` Rain on the Engawa | `BRO-02` rain window, `BRO-13` sumi ink water bloom | `MG-04` hook + `MG-07` enso outro |
| Family / father wounds, silent endurance | `MUS-02` Weight Carried | `BRO-07` timber sunbeam, `BRO-05` misty dawn | `MG-06` archival photo + `MG-14` generational shift |
| 5-step Return to Self somatic method | `MUS-03` Exhale and Return | `BRO-01` shoji light, `BRO-14` bare feet grounding | `MG-01` 5-step spine + `MG-05` marker |
| Self-compassion, reparenting, perfectionism | `MUS-04` Hand on Chest | `BRO-15` pen pause on journal, `BRO-08` hand on chest | `MG-10` unravelling thread + `MG-03` somatic body |
| Anger, conflict, calm boundaries | `MUS-05` Beneath the Anger | `BRO-13` sumi ink bloom, `BRO-22` river stone | `MG-13` pause gap + `MG-12` boundary circle |
| Release, relief, post-breakthrough ease | `MUS-06` After the Shift | `BRO-21` linen curtains, `BRO-05` misty dawn | `MG-10` unravelling thread + `SFX-05` match blow-out |
| Loosening perfectionism, presence, lightness | `MUS-07` Room to Play | `BRO-10` dappled leaves, `BRO-20` slow tea pour | `MG-04` hook + `MG-07` enso outro |
| Grounded strength, martial arts composure | `MUS-08` Quiet Discipline | `BRO-16` quiet dojo sunlight, `BRO-03` unclenching hand | `MG-05` chapter marker + `SFX-03` wood tap |
| Burnout, late-night overthinking, stillness | `MUS-09` Late Night Noise | `BRO-09` phone facedown, `BRO-06` ocean ripples | `MG-10` unravelling thread + `MG-08` breath rings |
| YouTube long-form dawn ambient bed | `MUS-10` Morning Shoji (150s) | `16x9/BRO-01`, `BRO-21`, `BRO-20`, `BRO-10` | `MG-16` chapter opener + `SFX-02` soft rin bell |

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
  -c:v libvpx-vp9 -i motion-graphics/alpha/MG-16_minimal-series-opener_alpha.webm \
  -filter_complex "[0:v][1:v]overlay=0:0:eof_action=pass[vout]" \
  -map "[vout]" -map 0:a? -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy output_titled.mp4
```

### Burn Return to Self captions using local fonts

```bash
ffmpeg -y -i output_titled.mp4 \
  -vf "ass=captions.ass:fontsdir=brand/fonts" \
  -c:v libx264 -crf 18 -pix_fmt yuv420p -c:a copy final_reel.mp4
```

## Customizing motion graphics templates (`MG-01`–`MG-16`)

```bash
python3 motion-graphics/render_template.py \
  motion-graphics/templates/MG-16_minimal-series-opener.html \
  --out /tmp/chapter.webm --alpha \
  --query "bg=transparent&eyebrow=RETURN TO SELF&title=It Ends <em>With Me</em>"
```

- `MG-01`–`MG-08` (Wave 1): Five-step spine, nervous-system curve, somatic body map, editorial top hook, step chapter badge, archival photo frame, closing enso reflection card, 4s/6s breath vignette.
- `MG-09`–`MG-12` (Wave 2): Match-strike ignition hook (`bg`, `line1`, `line2`, `flare`), tension-to-openness thread (`bg`, `whisper`), quiet coaching question card (`bg`, `q`, `sub`), boundary & self-trust circle (`bg`, `whisper`).
- `MG-13_the-pause-gap.html` (`7.5s`, full frame or alpha): `bg` (`paper`, `dark`, `transparent`), `whisper` (optional italic line).
- `MG-14_generational-pattern-shift.html` (`8.0s`, full frame or alpha): `bg` (`paper`, `dark`, `transparent`), `whisper` (optional italic line).
- `MG-15_two-circle-co-regulation.html` (`8.0s`, full frame or alpha): `bg` (`paper`, `dark`, `transparent`), `whisper` (optional italic line).
- `MG-16_minimal-series-opener.html` (`4.5s`, full frame or alpha): `bg` (`dark`, `paper`, `transparent`), `eyebrow` (optional series label), `title` (supports `<em>`).
