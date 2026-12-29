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
- https://polyhaven.com/our-api
- API: https://api.polyhaven.com

### Selected initial models

The workflow attempts to retrieve glTF-compatible files for these exact Poly Haven model IDs:

| Asset ID | Intended use | Scene |
|---|---|---|
| `tree_stump_01` | Detailed stump reference/prop | Forest clearing |
| `tree_small_02` | Broadleaf tree source model; LOD review required | Forest |
| `pine_sapling_small` | Conifer variant for forest composition | Forest |
| `dead_tree_trunk_02` | Fallen wood / forest dressing | Forest |
| `boulder_01` | Large natural rock | Forest / riverbank |
| `armchair_01` | Interior furniture reference/prop | House |
| `brass_candleholders` | Interior lighting prop | House |
| `brass_pot_01` | Kitchen prop | House |
| `book_encyclopedia_set_01` | Shelf/table dressing | House |
| `Barrel_01` | Storage prop; use only if it fits the setting | Fishing hut / exterior |

The download script checks the live API and only downloads glTF/glB-compatible entries. If an ID or format is unavailable, it records the reason instead of silently substituting a different asset.

## PBR texture source

Use Poly Haven and ambientCG for individual PBR materials, not as a requirement to use complete ready-made models:
- https://polyhaven.com/textures
- https://ambientcg.com/

Priority material families:
- weathered timber / wood grain;
- forest soil, leaf litter and mud;
- stone, riverbank gravel and rock;
- plaster, aged masonry and roof materials;
- fabric and leather for household props;
- metal with controlled roughness for hardware.

Texture maps should be downloaded at a resolution appropriate to their camera distance. 2K is the default starting point for close environment assets; 1K/512 can be used for small or distant props. Higher resolution is not automatically better for Android.

## Optional secondary source

Kenney Nature Kit is CC0 and useful for simple placeholder/distant dressing, but it is deliberately **not** the primary visual-quality source because its flat low-poly style may not match the final art direction:
- https://kenney.nl/assets/nature-kit
- License/reference: https://kenney.nl/support

Do not mix it into final close-up scenes unless the art direction explicitly supports that style.

## Original assets still required

These are not expected to be solved by downloading third-party models:
- Leo's final sleepwear and Forces Team uniform character model (user-created).
- Brown toy horse (custom design/prop).
- Dream void environment and its atmosphere.
- Leo's house architecture and room layout.
- Fishing hut architecture.
- River, terrain, forest composition and foliage set dressing.
- Apples, bread and raw beef pickups if no suitable assets are found.
- Fishing rod and any story-specific props.
- Kraydek's final visual model, subject to the user's established classic exterior design.

## Provenance record

For every downloaded item, record:
- source site and asset ID;
- direct asset page;
- author where available;
- license;
- original filename and format;
- downloaded resolution;
- SHA-256 checksum;
- any conversion, material edit, mesh edit or LOD generation.

Never claim an asset is final merely because it downloaded successfully.
