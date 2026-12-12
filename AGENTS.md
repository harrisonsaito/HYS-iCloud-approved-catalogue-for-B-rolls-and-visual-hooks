# AGENTS.md — Harrison Saito Content Creation One-Stop Shop

This repository is the single source of truth for **any AI editing agent or human editor** (Codex, Claude Code, Cursor, Manus, Gemini, Hyper Frames, or a freelance editor) working on Harrison Saito's **Return to Self** private coaching content.

It unites two curated asset collections:

1. **Approved personal photo & documentary video catalogue (`catalogue.json`)** — 141 real archival photos and documentary videos (father, childhood, dojo, teaching, martial arts, community) with privacy-verified derivatives and direct GitHub Release `downloadUrl` links.
2. **Return to Self reference media library (`reference-library/MANIFEST.json`, v1.2)** — 20 original zero-attribution Japanese-inflected music tracks (voice-ready beds + full masters, incl. two 150s YouTube long-form beds), 8 organic Foley SFX stingers (incl. matchstick strike ignition & gentle blow-out bookend), 44 silent face-free somatic B-roll clips (22 concepts in 9:16 + 16:9), 16 minimal animation-led motion graphics templates (previews + 13 transparent VP9 alpha overlays), brand tokens, local OFL fonts, `.ass` captions, and a deterministic renderer CLI.

## First two files to read

- Personal archival photos & real documentary B-roll: read [`catalogue.json`](./catalogue.json)
- Brand music, Foley SFX, atmospheric B-roll, motion graphics, fonts, and captions: read [`reference-library/MANIFEST.json`](./reference-library/MANIFEST.json) and [`reference-library/AGENTS.md`](./reference-library/AGENTS.md)

## Quick setup & refreshing local cache

Clone this repository (or run `git pull --ff-only` if you already have a local clone), then pull the binary media packs for the Return to Self reference library in one command (they unpack into `reference-library/` and stay gitignored):

```bash
git pull --ff-only
./reference-library/download_media.sh
```

Or pull only the packs needed for the current edit (`--music`, `--sfx`, `--broll-9x16`, `--broll-16x9`, `--mg`), or fetch any single asset directly using its `download_url` in `reference-library/MANIFEST.json` or `downloadUrl` in `catalogue.json`.

## Non-negotiable brand & editorial guardrails

1. **Preserve privacy and authenticity on personal media (`catalogue.json`).** Always use the exact selected `downloadUrl` file. Never substitute unblurred originals, never fabricate family photos or AI human faces, and ask Harrison if a person's identity or story context is unclear. Do not force B-roll where talking-head presence is stronger.
2. **Signature matchstick motif (Open + Close).** Open hooks with a warm matchstick strike emerging out of dusk (`BRO-11` + `SFX-01` + `MG-09` + `MUS-11`), and close reflective arcs with the poetic bookend — a steady flame gently blown out into a silver smoke wisp (`BRO-17` + `SFX-05`). Keep it tactile, calm, and understated — never flashy CGI fire.
3. **Less is more on motion graphics (`reference-library/`).** Let Harrison's voice, pacing, and restrained animation carry the meaning. Avoid slide-deck text blocks, bullet boxes, or textbook callouts.
4. **Box-free captions and safe zones.** Use `reference-library/motion-graphics/subtitles/return-to-self-9x16.ass` with local fonts from `reference-library/brand/fonts/`. On `1080x1920` exports, keep key visuals and text inside `y: 220..1560`, `x: 80..930`.
5. **Broad, grounded audience tone.** Return to Self serves both women and men navigating emotional exhaustion, perfectionism, generational family patterns, caregiving, co-regulation, anger, and self-trust. Keep tone warm, compassionate, clear, and grounded — no hustle-culture hype and no retired generic-spirituality or Full Moon tropes.
6. **Pair archival photos cleanly.** When placing a verified photo from `catalogue.json` into a reel, use `reference-library/motion-graphics/templates/MG-06_archival-photo-frame.html` (`render_template.py --alpha --query "bg=transparent&img=..."`) and optionally pair with `SFX-04` (archival paper turn) and `MUS-15` (*Home to Yourself*) or `MUS-16` (*Ends With Me*).
7. **Music & SFX defaults.** Under talking-head speech, default to `reference-library/music/voice-ready/*_voice-bed.mp3` (`~-26 LUFS`, vocal-pocket EQ carved at `900 Hz` and `2.4 kHz`) with voice normalized to `-19 LUFS`. No attribution is needed for `MUS-01`–`MUS-20` or `SFX-01`–`SFX-08`.

## Full reference & FFmpeg recipes

See [`reference-library/AGENTS.md`](./reference-library/AGENTS.md) for the complete mood-to-asset pairing matrix, copy-paste FFmpeg mixing/compositing/caption commands, and every motion-graphic template parameter.
