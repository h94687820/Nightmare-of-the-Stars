# Nightmare of the Stars
## Game Design Document

> Living design document. Update this file whenever a game feature, asset standard, technical decision, or design detail is added or changed.
> Last updated: 2026-12-25
> Status: Pre-production / planning

---

## 1. Project Overview

**Game title:** Nightmare of the Stars  
**Target platform:** Android  
**Genre:** 3D action RPG  
**Setting:** Science fiction (Sci-Fi)  
**Combat style:** Soulslike  
**Camera:** Third-person  
**World structure:** Linear, chapter- and area-based; not open world  
**Initial mode:** Single-player  
**Future direction:** Keep the architecture extensible for possible multiplayer, but do not implement networking in the initial development.

The project is intended to be a substantial, long-term RPG. The current document records agreed direction and proposals; unapproved story, balance, and content details remain provisional.

## 2. Core Creative Direction

The proposed setting features fallen advanced civilizations, abandoned facilities, lost colonies, hostile machines and creatures, energy weapons, and advanced combat technology.

The world is planned as a sequence of connected chapters and explorable areas rather than one enormous open world.

### 2.1 Provisional chapter names

These are working ideas only and are **not yet final story decisions**:

1. Chapter 01 — The Awakening
2. Chapter 02 — The Lost Colony
3. Chapter 03 — The Machine Graveyard
4. Chapter 04 — The Forbidden Sector
5. Final Chapter — The Core

The plot, protagonist, factions, characters, lore, and ending have not yet been finalized.

## 3. Gameplay Systems

### 3.1 Player controller

Planned player states:

- Idle
- Moving
- Sprinting
- Dodging
- Attacking
- Blocking
- Staggered
- Dead

Planned capabilities include movement, sprinting, jumping, dodging, combat input, and mobile touch controls.

### 3.2 Soulslike combat

Planned combat systems:

- Light and heavy attacks
- Hit detection and damage calculation
- Dodge controller
- Blocking and parrying
- Lock-on targeting
- Poise and stagger reactions
- Animation events to define precise attack and hit windows
- Weapon- and attribute-based damage

Final combat timings, costs, damage values, and balance are not yet decided.

### 3.3 Stamina

Planned behavior:

- Dodges, attacks, and blocks consume stamina.
- Stamina regenerates after a configurable delay.
- Actions requiring stamina should be rejected when insufficient stamina is available.
- Maximum stamina, consumption values, regeneration rate, and delay will be tuned through gameplay testing.

### 3.4 Camera and mobile controls

Planned camera direction:

- Third-person follow camera
- Godot SpringArm3D and Camera3D as the initial implementation approach
- Touch-drag camera look
- Lock-on camera focus
- Collision handling to reduce camera clipping through walls
- On-screen movement and combat controls

The touch layout must avoid conflicts between movement input and camera gestures.

### 3.5 Enemy AI

Proposed enemy states:

- Patrol
- DetectPlayer
- Chase
- Attack
- Recovery
- Search
- Staggered
- Dead

Proposed enemy archetypes:

- Scout
- Heavy
- Ranged
- Elite
- Boss

Boss encounters may include multiple phases, telegraphed attacks, and weaknesses. These are design targets, not implemented features.

### 3.6 RPG progression

Planned attributes and systems:

- Health
- Stamina
- Strength
- Defense
- Energy
- Resistance
- XP and levels
- Skill trees
- Inventory
- Equipment
- Weapon upgrades

### 3.7 World, quests, and dialogue

Planned systems:

- Chapter and area progression
- Area transitions
- NPCs
- Dialogue manager
- Quest manager
- Objectives
- Rewards

### 3.8 Save system

Plan a versioned save format so future changes to game data can be migrated without unnecessarily invalidating existing saves.

## 4. Technical Direction

### 4.1 Engine and language

**Proposed engine:** Godot 4.x  
**Proposed scripting language:** GDScript  
**Target architecture:** Android ARM64

The engine version and renderer must be confirmed during environment setup and device testing.

### 4.2 Asset formats

Initial interchange recommendations:

| Asset | Preferred format |
|---|---|
| Characters, environment meshes, weapons, rigged models | GLB / glTF |
| Textures | PNG or WebP |
| Audio | WAV or OGG |

GLB is the proposed primary interchange format between Blender and Godot. Export settings and compatibility must be validated with the reference character before becoming a strict production standard.

### 4.3 Rendering and Android performance

Godot Mobile or Compatibility renderer are candidates. The final choice must be based on tests on the target Android device(s), visual requirements, and performance.

Avoid relying on expensive real-time cloth simulation on mobile. Prefer rigged clothing, auxiliary bones, and baked animation where practical.

### 4.4 Future multiplayer readiness

Do not build multiplayer in the initial single-player milestone. Avoid unnecessary networking complexity while keeping sensible separation between:

- Gameplay rules and UI
- Gameplay events and transport/network code
- Save data and future synchronization

This is an architectural preparation goal, not a commitment to a multiplayer release.

## 5. Character Workshop: Blender Pipeline

A second Codespace is planned for character and animation work, separate from the Godot game-development environment.

### 5.1 Reference character and shared rig

Create one reference character first. Use it to validate a reusable character standard:

- Consistent skeleton hierarchy
- Stable bone naming
- Rigging and weight-painting conventions
- Compatible clothing setup
- Optional auxiliary bones for hair or cloth elements
- Reusable animation library
- Validated GLB export into Godot

The exact skeleton specification has not yet been defined.

### 5.2 Clothing

Two approaches were discussed:

1. **Rigged clothing:** clothing follows the character skeleton and auxiliary bones. Preferred for predictable runtime performance.
2. **Cloth simulation:** use Blender simulation and bake results when appropriate. Avoid depending on expensive real-time cloth simulation on Android.

The final approach may differ by garment.

### 5.3 Initial animation list

Proposed reusable animation set:

- Idle
- Walk
- Run
- Sprint
- Dodge
- Light Attack
- Heavy Attack
- Block
- Hit Reaction
- Death

Additional animation states and transitions will be documented when designed.

### 5.4 Asset handoff

Proposed pipeline:

1. Model and prepare the character in Blender.
2. Create and validate the skeleton and rig.
3. Bind clothing and check deformation.
4. Create and validate animations.
5. Export GLB.
6. Validate the exported asset.
7. Import into Godot and connect the animation system (initially considering AnimationTree).
8. Test on Android.

## 6. Repository and Development Environments

**Repository name:** Nightmare-of-the-Stars  
**Repository URL:** https://github.com/h94687820/Nightmare-of-the-Stars

Two separate development branches and Codespaces are planned:

| Branch | Codespace responsibility |
|---|---|
| `game-dev` | Godot game development, gameplay systems, UI, Android export |
| `character-workshop` | Blender, skeletons, rigging, clothing, character animations, asset export |

The repository's default branch currently serves as the initial documentation location. The two working branches are planned and must be created/verified before development begins.

### 6.1 Documentation rule

Update this document whenever a new game detail, feature, asset convention, or technical/design decision is added or changed. Record meaningful changes in the changelog below. Clearly label ideas as **Proposed** until explicitly approved; do not silently turn suggestions into decisions.

### 6.2 Git save rule

After each completed change:

1. Inspect the change.
2. Run the relevant validation where practical.
3. Commit with a descriptive message.
4. Push to the correct branch.
5. Verify that the commit is present on GitHub.

A change is not considered safely backed up merely because it exists in a Codespace.

## 7. Development Roadmap

Proposed sequence:

| Phase | Scope |
|---|---|
| A | Repository, engine, and Android development environment setup |
| B | Player controller, camera, and movement |
| C | Combat, stamina, and dodge |
| D | First enemy and AI |
| E | Weapons, inventory, and upgrades |
| F | Quests and save system |
| G | First complete story area |
| H | Android performance optimization and APK testing |

The Blender reference-character pipeline can progress alongside the game code once the repository and asset conventions are ready.

## 8. Development Constraints and Environment

The planned Codespaces resources mentioned for this project are:

- RAM: 16 GB
- Storage: 32 GB
- Available Codespaces usage was reported as approximately 30 hours at the time of planning; this is a user-reported remaining allowance, not a confirmed monthly quota.

A previous rough storage allocation was discussed for planning only:

| Use | Estimated allocation |
|---|---:|
| Godot and Android tools | 7 GB |
| Project and assets | 10 GB |
| Builds and testing | 8 GB |
| Reserve | 7 GB |

These are estimates, not measured requirements. Monitor actual disk and compute usage. Prefer prebuilt Godot releases over building the engine from source, avoid committing temporary build output, and stop idle Codespaces. Confirm whether Blender's graphical interface can be used effectively from the available Codespaces/client setup before depending on it.

## 9. Open Decisions

The following remain unresolved:

- Final story, lore, protagonist, factions, and ending
- Final game logo and visual identity
- Weapon classes and detailed combat balance
- Exact skeleton hierarchy and bone naming convention
- Reference character and clothing design
- Exact Godot version and renderer
- Practical Blender GUI workflow in the second Codespace
- Final mobile control layout
- Target Android devices and performance budget
- Repository branch creation and initial Codespace setup

## 10. Changelog

### 2026-12-25 — Initial project design record

- Recorded the game title: Nightmare of the Stars.
- Recorded Android, 3D RPG, Sci-Fi, linear-world, third-person, Soulslike, and single-player direction.
- Recorded future multiplayer extensibility as an architectural consideration only.
- Documented proposed player, combat, stamina, camera, enemy AI, RPG, quest, and save systems.
- Recorded Godot 4.x and GDScript as the proposed technical direction.
- Recorded Blender as the planned character, skeleton, rigging, clothing, and animation workshop.
- Proposed GLB/glTF as the primary asset interchange format.
- Recorded the two planned branches: `game-dev` and `character-workshop`.
- Established the rule to update this document as design and implementation details evolve.
- Established the inspect, commit, push, and verify workflow for completed changes.
