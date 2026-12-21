# ChibiQuest Long Video

Production repository for ChibiQuest ID long-form, fan-made AI tribute videos.

## Start here

1. Read `blueprint-v2.md` for the current Sabaody relaunch plan.
2. Read `docs/character-consistency.md` before generating any character.
3. Use only approved references from `characters/<character>/references/canonical/`.
4. Create each new video under `projects/<yyyy-mm-arc>/` from `templates/project/`.
5. Record every generation in the project `generation-log.csv`.
6. Do not publish until `docs/publishing-qc.md` is complete.

## Repository map

- `characters/` — canonical identity, wardrobe, expression, and reference packs shared across videos.
- `shared/` — reusable locations, props, visual style, audio, and prompt fragments.
- `projects/` — one folder per video; project assets must not redefine a character face.
- `templates/` — project, shot, generation-log, and QC templates.
- `docs/` — production, consistency, publishing, and analytics rules.
- `tools/` — validation scripts.

## Non-negotiable identity rule

A character face is defined once in `characters/registry.json` and its canonical reference pack. A project may change costume, age presentation only when the story requires it, lighting, expression, and camera angle. It may not silently replace the actor/face. Any intentional face change creates a new character version and requires owner approval.

## International audience

ChibiQuest long-form videos target international English-speaking viewers first. Read `docs/international-audience.md` before writing narration, dialogue, subtitles, or publishing metadata.
