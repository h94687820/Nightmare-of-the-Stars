# Asset Manifest — Pre-production

## Licensing policy
- Preferred: MIT for assets explicitly licensed MIT, or CC0 for artwork/assets.
- CC0 assets are acceptable for commercial use; preserve the source and license record anyway.
- Any other license requires review and user approval before inclusion.
- Assets with missing or ambiguous licenses are rejected.
- A free download is not automatically an open license.
- Do not merge assets with incompatible art styles into one scene without an intentional art-direction decision.

## Primary source: Poly Haven
Poly Haven states that its models, textures and HDRIs are CC0. Its API provides asset metadata, file URLs, hashes and dependencies. See:
- https://polyhaven.com/en/license
- https://polyhaven.com/models
- https://polyhaven.com/textures
- https://polyhaven.com/our-api
- API: https://api.polyhaven.com

## Selected initial models
| Asset ID | Intended use | Scene |
|---|---|---|
| \`tree_stump_01\` | Detailed stump reference/prop | Forest clearing |
| \`tree_small_02\` | Broadleaf tree source model; LOD review required | Forest |
| \`pine_sapling_small\` | Conifer variant for forest composition | Forest |
| \`dead_tree_trunk_02\` | Fallen wood / forest dressing | Forest |
| \`boulder_01\` | Large natural rock | Forest / riverbank |
| \`armchair_01\` | Interior furniture reference/prop | House |
| \`brass_candleholders\` | Interior lighting prop | House |
| \`brass_pot_01\` | Kitchen prop | House |
| \`book_encyclopedia_set_01\` | Shelf/table dressing | House |
| \`Barrel_01\` | Storage prop; use only if it fits the setting | Fishing hut / exterior |

The model downloader checks the live API and only downloads glTF/glB-compatible entries.

## House PBR texture pack
A dedicated downloader selects relevant materials from the live Poly Haven texture index and downloads available **2K JPG PBR maps**. It scores current metadata against each surface role rather than assuming fixed asset IDs. The report records selected IDs, source pages, authors, license, map filenames, URLs and SHA-256 checksums.

Target material roles:
- exterior stone masonry;
- exterior plaster / stucco;
- structural timber beams;
- terracotta roof tiles;
- interior wooden floor;
- polished interior wood;
- marble / polished stone;
- kitchen ceramic tile;
- painted or weathered door wood;
- iron / brass / metal hardware;
- upholstery fabric / leather;
- interior wall finish.

The live API may not provide a suitable result for every role. Missing roles are recorded in \`house-texture-report.json\`, not silently replaced. All successfully selected Poly Haven assets are CC0.

Texture maps can include Base Color, Normal, Roughness, Ambient Occlusion, Height/Displacement and Metallic, depending on the source material. Not every material has every map. 2K JPG is the starting choice; reserve 4K for selected close-up hero surfaces if justified. Smaller and distant surfaces should use lower resolutions and mipmaps for Android.

## Other PBR texture sources
Poly Haven and ambientCG are preferred CC0 sources:
- https://polyhaven.com/textures
- https://ambientcg.com/

Forest soil, riverbank gravel, wet rocks, bark, moss, foliage and water resources are separate environment tasks, not included in this house-only pass.

## Original assets still required
- Leo's final sleepwear and Forces Team uniform character model (user-created).
- Brown toy horse (custom design/prop).
- Dream void environment and its atmosphere.
- Leo's house architecture and room layout.
- Fishing hut architecture.
- River, terrain, forest composition and foliage set dressing.
- Apples, bread and raw beef pickups if no suitable assets are found.
- Fishing rod and story-specific props.
- Kraydek's final visual model, subject to the user's established classic exterior design.

## Provenance record
For every downloaded item, record source site and asset ID, direct page, author, license, original filename and format, resolution, SHA-256 checksum, and any later conversion or editing. Never claim an asset is final merely because it downloaded successfully.
