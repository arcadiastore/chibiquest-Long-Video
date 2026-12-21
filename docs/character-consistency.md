# Character consistency system

The goal is for the same fictional live-action actor to be recognisable across every ChibiQuest video. Text prompts alone cannot guarantee this. Consistency comes from approved reference images, controlled generation settings, and rejection of drifted outputs.

## Canonical identity pack

Each close-up character must have:

- `reference-sheet.webp` — front, three-quarter left/right, profile, expressions, full body.
- `face-front.webp`
- `face-three-quarter-left.webp`
- `face-three-quarter-right.webp`
- `face-profile.webp`
- `expression-neutral.webp`
- `expression-determined.webp`
- `expression-shocked.webp`
- `full-body.webp`
- `character.md` — immutable facial traits, hair, body, wardrobe variants, and forbidden changes.
- SHA-256 hashes in `characters/registry.json` so accidental replacement is detected.

Candidate sheets are not canonical until the owner approves them. After approval, set `status: approved`, freeze the version, and do not edit the files in place.

## Generation rules

1. Always attach the canonical sheet plus the closest matching face angle.
2. For image-to-video, start from an approved keyframe, not directly from a text prompt.
3. Use the same model family and identity/reference strength throughout a project when possible.
4. Record model, version, seed, reference files, reference strength, aspect ratio, and prompt in `generation-log.csv`.
5. Generate close-ups separately. Maximum two detailed faces in one shot.
6. Keep one camera movement and one emotional change per clip.
7. Reject a clip if the jaw, nose, eye spacing, hairline, age, scar side, earring side, or hair part changes.
8. Do not use a drifted frame as the reference for the next shot; return to the canonical pack.
9. Thumbnail faces must come from the same canonical identity.
10. Costume changes are wardrobe variants, not new faces.

## Change control

- `v1.0` is the first approved face.
- Lighting, dirt, rain, injuries, and costume changes do not create a new identity version.
- A new actor/face is `v2.0`, needs owner approval, and must be documented with the reason and first project using it.
- Never mix v1 and v2 faces of the same character in one video unless the story explicitly requires a transformation.

## Known candidate corrections before approval

- Zoro candidate currently shows a post-timeskip-style eye scar and chest scar. For pre-timeskip Sabaody, regenerate or edit those out before approval.
- Sanji candidate makes the spiral eyebrow look like a forehead mark. Keep the eyebrow subtle and attached to the brow line.
- Robin candidate wardrobe is a candidate only; lock one Sabaody outfit before keyframes.
- Luffy candidate is the strongest identity anchor; preserve scar under the left eye and straw-hat proportions.
