# AGENTS.md — Harrison Saito Content Creation One-Stop Shop

This repository is the single source of truth for **any AI editing agent or human editor** (Codex, Claude Code, Cursor, Manus, Gemini, Hyper Frames, or a freelance editor) working on Harrison Saito's **Return to Self** private coaching content.

It unites two curated asset collections:

1. **Approved personal photo & documentary video catalogue (`catalogue.json`)** — 141 real archival photos and documentary videos (father, childhood, dojo, teaching, martial arts, community) with privacy-verified derivatives and direct GitHub Release `downloadUrl` links.
2. **Return to Self reference media library (`reference-library/MANIFEST.json`)** — 10 original zero-attribution Japanese-inflected music tracks (voice-ready beds + full masters), 20 silent face-free somatic B-roll clips (9:16 + 16:9), 8 minimal animation-led motion graphics templates (previews + transparent VP9 alpha overlays), brand tokens, local OFL fonts, `.ass` captions, and a deterministic renderer CLI.

## First two files to read

- Personal archival photos & real documentary B-roll: read [`catalogue.json`](./catalogue.json)
- Brand music, atmospheric B-roll, motion graphics, fonts, and captions: read [`reference-library/MANIFEST.json`](./reference-library/MANIFEST.json) and [`reference-library/AGENTS.md`](./reference-library/AGENTS.md)

## Quick setup for local editing

Clone this repository, then pull the binary media packs for the Return to Self reference library in one command (they unpack into `reference-library/` and stay gitignored):

```bash
./reference-library/download_media.sh
```

Or pull only the packs needed for the current edit (`--music`, `--broll-9x16`, `--broll-16x9`, `--mg`), or fetch any single asset directly using its `download_url` in `reference-library/MANIFEST.json` or `downloadUrl` in `catalogue.json`.

## Non-negotiable brand & editorial guardrails

1. **Preserve privacy and authenticity on personal media (`catalogue.json`).** Always use the exact selected `downloadUrl` file. Never substitute unblurred originals, never fabricate family photos or AI human faces, and ask Harrison if a person's identity or story context is unclear. Do not force B-roll where talking-head presence is stronger.
2. **Less is more on motion graphics (`reference-library/`).** Let Harrison's voice, pacing, and restrained animation carry the meaning. Avoid slide-deck text blocks, bullet boxes, or textbook callouts.
3. **Box-free captions and safe zones.** Use `reference-library/motion-graphics/subtitles/return-to-self-9x16.ass` with local fonts from `reference-library/brand/fonts/`. On `1080x1920` exports, keep key visuals and text inside `y: 220..1560`, `x: 80..930`.
4. **Broad, grounded audience tone.** Return to Self serves both women and men dealing with emotional exhaustion, perfectionism, family patterns, caregiving, anger, and self-trust. Keep tone warm, compassionate, clear, and grounded — no hustle-culture hype and no retired generic-spirituality or Full Moon tropes.
5. **Pair archival photos cleanly.** When placing a verified photo from `catalogue.json` into a reel, use `reference-library/motion-graphics/templates/MG-06_archival-photo-frame.html` (`render_template.py --alpha --query "bg=transparent&img=..."`).
6. **Music defaults.** Under talking-head speech, default to `reference-library/music/voice-ready/*_voice-bed.mp3` (`~-26 LUFS`, vocal-pocket EQ carved at `900 Hz` and `2.4 kHz`) with voice normalized to `-19 LUFS`. No attribution is needed for `MUS-01` through `MUS-10`.

## Full reference & FFmpeg recipes

See [`reference-library/AGENTS.md`](./reference-library/AGENTS.md) for the complete mood-to-asset pairing matrix, copy-paste FFmpeg mixing/compositing/caption commands, and every motion-graphic template parameter.
