# Harrison Saito — Content Creation Asset Library

One-stop-shop repository for Harrison Saito's **Return to Self** content creation. Combines his approved personal photo & documentary video catalogue with the Return to Self reference media library (original music, organic Foley SFX, somatic B-roll, minimal motion graphics, brand tokens, fonts, and AI handover docs).

## Start here (for any AI agent or editor)

- [Unified AI handover guide (`AGENTS.md`)](./AGENTS.md) — Instructions for Codex, Claude Code, Cursor, Manus, Gemini, Hyper Frames, or human editors.
- [Personal photo & video catalogue (`catalogue.json`)](./catalogue.json) — 152 approved personal photos and documentary videos.
- [Return to Self media manifest (`reference-library/MANIFEST.json`)](./reference-library/MANIFEST.json) — Original music, organic Foley SFX, atmospheric B-roll (9:16 & 16:9), minimal motion graphics, brand tokens, local fonts, and `.ass` subtitles.

---

## 1. Approved personal photo and video library

152 selected assets: 115 photos and 37 videos. Updated 18 December 2026.

- [Browse and search the photo & video gallery](https://harrisonsaito.github.io/HYS-iCloud-approved-catalogue-for-B-rolls-and-visual-hooks/)
- [Download original collection: 118 assets](https://github.com/harrisonsaito/HYS-iCloud-approved-catalogue-for-B-rolls-and-visual-hooks/releases/download/catalogue-2026-11-22/harrison-media-library.zip)
- [Download additions: 23 assets](https://github.com/harrisonsaito/HYS-iCloud-approved-catalogue-for-B-rolls-and-visual-hooks/releases/download/catalogue-2026-12-10/harrison-media-additions-2026-12-10.zip)
- [Machine-readable catalogue](./catalogue.json)

The two ZIPs cover the collection through 10 December. The [training B-roll release](https://github.com/harrisonsaito/HYS-iCloud-approved-catalogue-for-B-rolls-and-visual-hooks/releases/tag/training-broll-2026-12-16) contains five training clips. The [Seizanji B-roll release](https://github.com/harrisonsaito/HYS-iCloud-approved-catalogue-for-B-rolls-and-visual-hooks/releases/tag/seizanji-broll-2026-12-18) contains four silent, full-resolution documentary excerpts from the 13 September 2026 shoot. The [Seizanji conversation release](https://github.com/harrisonsaito/HYS-iCloud-approved-catalogue-for-B-rolls-and-visual-hooks/releases/tag/seizanji-conversation-2026-12-18) contains two additional silent interaction clips featuring Harrison and the Coco Oneness Studio team. Every catalogue entry has a direct `downloadUrl`, media type, title, narrative uses and SHA256 checksum. Download links supply the selected source file, or the required privacy derivative. Video previews are smaller muted viewing copies and may show only the first 30 seconds. Download links supply full catalogue media. Preserve the supplied privacy edits.

---

## 2. Return to Self reference media library (`reference-library/`, v1.2)

Original Japanese-inflected minimalist music, organic Foley SFX (including Harrison's signature matchstick open/close motif), face-free atmospheric B-roll, and minimal visual-first motion graphics built for Return to Self.

- [Browse and audition the Return to Self gallery](https://harrisonsaito.github.io/HYS-iCloud-approved-catalogue-for-B-rolls-and-visual-hooks/reference-library/review/)
- [Detailed Return to Self handover (`reference-library/AGENTS.md`)](./reference-library/AGENTS.md)
- [Machine-readable manifest (`reference-library/MANIFEST.json`)](./reference-library/MANIFEST.json)
- [Release `v1.2-return-to-self-library`](https://github.com/harrisonsaito/HYS-iCloud-approved-catalogue-for-B-rolls-and-visual-hooks/releases/tag/v1.2-return-to-self-library) — Download all packs locally with `./reference-library/download_media.sh`, or download individual ZIP packs:
  - [Music pack (20 voice-ready beds + 20 masters)](https://github.com/harrisonsaito/HYS-iCloud-approved-catalogue-for-B-rolls-and-visual-hooks/releases/download/v1.2-return-to-self-library/return-to-self-music.zip)
  - [Foley SFX pack (8 organic stingers)](https://github.com/harrisonsaito/HYS-iCloud-approved-catalogue-for-B-rolls-and-visual-hooks/releases/download/v1.2-return-to-self-library/return-to-self-sfx.zip)
  - [B-roll 9:16 pack (22 vertical clips)](https://github.com/harrisonsaito/HYS-iCloud-approved-catalogue-for-B-rolls-and-visual-hooks/releases/download/v1.2-return-to-self-library/return-to-self-broll-9x16.zip)
  - [B-roll 16:9 pack (22 widescreen clips)](https://github.com/harrisonsaito/HYS-iCloud-approved-catalogue-for-B-rolls-and-visual-hooks/releases/download/v1.2-return-to-self-library/return-to-self-broll-16x9.zip)
  - [Motion graphics pack (16 previews + 13 transparent VP9 alpha overlays)](https://github.com/harrisonsaito/HYS-iCloud-approved-catalogue-for-B-rolls-and-visual-hooks/releases/download/v1.2-return-to-self-library/return-to-self-motion-graphics.zip)

---

## Using with AI agents (Codex, Manus, Claude, Cursor)

Read [`AGENTS.md`](./AGENTS.md), then query [`catalogue.json`](./catalogue.json) and [`reference-library/MANIFEST.json`](./reference-library/MANIFEST.json). If using a local clone, refresh with `git pull --ff-only && ./reference-library/download_media.sh`. Select assets for narrative relevance, emotional resonance, authenticity and visual quality, then retrieve the exact `downloadUrl` / `download_url`. Use the exact selected file. Do not substitute unblurred originals. Ask Harrison if identity or context is unclear. Do not force B-roll. Asset availability is for content preparation and does not itself authorise publishing or grant copyright, likeness or endorsement rights.

This shared package contains the approved curated catalogue and reference library. New unreviewed iCloud files and automatic Google Drive draft intake are not automatically published here.
