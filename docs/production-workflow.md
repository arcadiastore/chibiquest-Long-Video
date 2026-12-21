# Production workflow

## Stages and gates

1. **Brief lock** — promise, title candidates, duration, audience, and publication date.
2. **Identity lock** — every speaking/close-up character has an approved canonical pack.
3. **Keyframe lock** — approve stills before image-to-video generation.
4. **Clip generation** — one camera movement per clip; log model, seed, references, and settings.
5. **Rough cut** — story and retention first; no detailed grading yet.
6. **Audio lock** — voiceover, licensed music/SFX, subtitles, loudness.
7. **Publish lock** — thumbnail, metadata, AI/fan-made disclosure, and full QC.
8. **Analytics review** — 24 hours, 72 hours, and 7 days.

## Project creation

Copy `templates/project/` to `projects/<yyyy-mm-arc>/`. Never place the only copy of a character reference inside a project. Projects link to the canonical character ID and version used.

## Naming

- Shot: `S01_hook_luffy_v01.mp4`
- Keyframe: `S01_hook_luffy_key_v01.webp`
- Voiceover: `vo_en_v01.wav`
- Thumbnail: `thumbnail_a_vanished_v01.jpg`
- Export: `sabaody_final_1080p24_v01.mp4`

Use lowercase ASCII, hyphens/underscores, and two-digit versions. Never overwrite an approved asset; create a new version.

## International English script lock

Before clip generation, lock the timed English narration and any original dialogue in `script/narration-en.md`. The script must identify the narrator, dialogue speakers, pauses, pronunciation, and subtitle cues. Character dialogue is sparse and original, never copied official dialogue or an imitation of an official voice.

For an overseas audience, check the hook, title, thumbnail text, subtitles, description, and pinned comment in English before publish lock. See `docs/international-audience.md`.
