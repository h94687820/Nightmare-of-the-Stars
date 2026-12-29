# Nightmare of the Stars — Pre-production Pack

This folder prepares reusable assets for the opening slice while the user creates Leo's two character outfits/models.

## Source of truth
- Full living design document: [../GAME_DESIGN.md](../GAME_DESIGN.md)
- Opening sequence brief: [OPENING_SEQUENCE.md](OPENING_SEQUENCE.md)
- Asset and license register: [ASSET_MANIFEST.md](ASSET_MANIFEST.md)

The packaged artifact includes the current \`GAME_DESIGN.md\` from this branch.

## What this pack is for
Prepare reusable assets for the dream void and toy horse, Leo's bedroom and house interior, the forest clearing, river and fishing hut, food and household props, and the manor's architectural/interior PBR material library.

Leo's final character model and both outfits are intentionally excluded: the user is creating those.

## House texture library
The pack downloads a curated set of CC0 Poly Haven 2K JPG PBR maps for stone masonry, plaster, timber, roof tiles, interior floors, polished wood, marble/stone, kitchen tiles, door wood, metal hardware, upholstery and wall finishes. Exact source assets and available map files are listed in \`house-texture-report.json\`.

This is a source material library, not a finished shader setup. UV scale, map assignment, roughness balance, normal strength and Android import settings still need review once the manor model is chosen.

## Scene architecture
- \`DreamSequence.tscn\`: cinematic sequence controller.
- \`DreamEnvironment.tscn\`: void, atmosphere, lighting and particles.
- \`DreamHorse.tscn\`: separate toy-horse prop.
- \`OpeningArea.tscn\`: playable home/forest/river area.
- \`Leo.tscn\`: user-supplied character integrated after delivery.

Do not assemble final scenes until Leo is delivered and the visual direction is agreed.

## Download
The \`Pre-production Asset Pack\` workflow downloads selected CC0 Poly Haven models, curated house PBR maps, the current story document and provenance records. It validates and uploads a ZIP artifact.

## Quality gate
Review art-style fit, scale, orientation, UV scale, material correctness, Android texture/polygon cost, licensing and whether each asset is final art or only a reference. No downloaded asset is automatically considered final.
