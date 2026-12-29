# Nightmare of the Stars — Pre-production Pack

This folder prepares the opening slice while the user creates Leo's two character outfits/models.

## Source of truth

- Full living design document: [../GAME_DESIGN.md](../GAME_DESIGN.md)
- Opening sequence brief: [OPENING_SEQUENCE.md](OPENING_SEQUENCE.md)
- Asset and license register: [ASSET_MANIFEST.md](ASSET_MANIFEST.md)

Do not copy or rewrite the full story canon here. The packaged asset artifact includes the current `GAME_DESIGN.md` directly from this branch so the story and asset pack travel together.

## What this pack is for

Prepare reusable environment assets for:
1. The dream void and brown toy horse.
2. Leo's bedroom and house interior.
3. The isolated forest clearing and cut stump.
4. The short river and fishing hut.
5. The food and household pickup props.

Leo's final character model and both outfits are intentionally excluded: the user is creating those. No placeholder character should be mistaken for Leo's final model.

## Scene architecture

The dream is a **cinematic scene**, not a geographic gameplay region:
- `DreamSequence.tscn`: cinematic sequence controller.
- `DreamEnvironment.tscn`: void, atmosphere, lighting and particles.
- `DreamHorse.tscn`: separate toy-horse prop.
- `OpeningArea.tscn`: playable home/forest/river area.
- `Leo.tscn`: user-supplied character integrated after delivery.

The cinematic scene will be instantiated by the opening flow, then hand off to the bedroom scene. Shared character/prop resources can be reused, but the dream environment remains separate from the world map.

## Download

The workflow `Pre-production Asset Pack` downloads the selected CC0 Poly Haven glTF assets, includes the story document and provenance records, validates archive contents, and uploads a ZIP artifact. The pack is a source library, not a finished level and not an assertion that all props are final art.

## Quality gate

Every imported asset must be reviewed for:
- visual fit with the chosen art direction (still awaiting approval);
- scale, origin, orientation and material correctness;
- polygon/texture cost and LOD suitability for Android;
- license/source record;
- whether it is suitable as a final asset or only as a reference/blockout.

Do not assemble the final scenes until the user has delivered Leo and the visual direction has been agreed.
