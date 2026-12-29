# Nightmare of the Stars
## Game Design Document (Living Document)

> Canonical living design document. Update after every new game-related message that adds, changes, clarifies, or approves information. Preserve prior decisions, mark proposals as proposals, and never silently invent canon.
> Last updated: 2026-12-29
> Status: Story intake and pre-production; no implementation started in this update.

---

## 1. Project Identity

- **Title:** Nightmare of the Stars
- **Repository:** https://github.com/h94687820/Nightmare-of-the-Stars
- **Target platform:** Android
- **Engine direction:** Godot (exact version and renderer to be verified before implementation)
- **Genre/direction:** 3D action RPG with Soulslike-inspired combat
- **Camera:** Third-person
- **World structure:** Linear, connected areas; not an unrestricted open world
- **Initial mode:** Single-player
- **Setting:** An ancient-era world with a distinctive modern-development character or aesthetic. The exact visual and technological interpretation is still to be developed from the story.
- **Production approach:** Incremental, playable-slice development. Build, inspect, test, and approve one bounded part at a time. Do not attempt to build the whole game or whole opening area in one large step.

The project is intended to be substantial and long-term. Design ambition must be balanced against actual tooling, production capacity, and Android performance.

## 2. Studio Structure and Responsibility Assignment

The project uses a virtual-studio role structure. These are responsibilities assigned to participants/tools, not claims that separate human departments exist.

### 2.1 CEO and character team — User

The user is:
- CEO / project owner and final decision-maker.
- Owner of the game's overall vision and approval of major creative direction.
- Responsible for creating character models and character assets, including the protagonist model and appearance.
- Responsible for character design decisions and supplying models/assets for the agreed production pipeline.

The user does not need to specify every environmental detail, furniture item, prop, or layout. The user supplies the story and essential facts; ChatGPT is explicitly trusted to create a coherent, original, technically feasible interpretation of the world and its details.

### 2.2 ChatGPT — Game Director, Creative Director, Executive Producer, and production teams

ChatGPT's assigned responsibilities:

**Game Director**
- Turn the user's story and goals into a playable game plan.
- Coordinate systems, progression, pacing, player objectives, and integration.
- Set implementation priorities and define manageable milestones.
- Protect consistency between narrative, gameplay, and technical design.

**Creative Director**
- Invent geography, terrain, environment composition, architecture, village layout, roads, bridges, rivers, farms, vegetation, props, villagers, enemies, and environmental storytelling.
- Choose the visual language and atmosphere of each area.
- Make creative decisions independently where the user has delegated them, rather than repeatedly asking the user to specify minor details.
- Keep inventions consistent with the supplied story and distinguish proposals from confirmed story facts.

**Executive Producer**
- Maintain the production plan, dependencies, milestones, risks, and progress records.
- Keep scope controlled and prevent unnecessary rework.
- Ensure work is split into verifiable increments and that failures or incomplete tasks are reported.

**Animation team**
- Plan and implement skeletons, rigging, skinning/weight binding, IK where useful, animation state integration, and deformation checks.
- Use Blender and/or automatable lightweight tools where practical.
- Validate each user-supplied model; do not promise perfect automatic rigging for every topology.

**Environment team**
- Research and source suitable open-source or permissively licensed environment assets.
- Check actual license terms and engine compatibility; free does not automatically mean open source or unrestricted.
- Create or adapt terrain, vegetation, buildings, props, materials, and area composition.
- Prefer neutral interchange formats such as GLB/glTF where practical, and convert/validate assets before use.

**Programming team**
- Implement the Godot project, player controller, camera, interaction, gameplay systems, NPCs, enemies, quests/objectives, UI, saving, and Android integration.
- Keep code modular, testable, and appropriate for the target device.

**Audio team**
- Plan and integrate sound effects, ambience, music, spatial audio, and audio feedback.
- Use properly licensed or original audio assets and verify formats and runtime performance.

These are ChatGPT's assigned roles, but actual execution is limited to tools and environments available in the current session or connected services. ChatGPT must clearly identify work that requires an external development environment, local device, GPU, human artistic correction, or a tool that is not currently available. It must never claim to have executed or tested work without evidence.

### 2.3 Claude — QA and testing team

Claude is assigned as the independent QA/review role:
- Review code and implementation plans.
- Inspect changes for defects, omissions, regressions, and consistency.
- Help design test cases and edge-case checks.
- Review build/test reports and identify unverified requirements.

Claude's review is not automatic proof of correctness. Test results must be evidenced by actual execution where possible. ChatGPT coordinates fixes and retesting; the user retains final project approval.

### 2.4 AI Studio — Critical development tasks

AI Studio is assigned as support for critical cases that require a real development environment or capabilities unavailable in the regular working environment, such as:
- Tasks needing a full IDE or project runtime.
- Heavy builds or tooling unavailable in the current session.
- Work requiring a genuine development environment, specialized runtime, or additional compute.

Do not route ordinary tasks to AI Studio unnecessarily. Confirm its actual available capabilities before assigning work; do not assume it has a specific GPU, storage, persistence, or project access until verified.

### 2.5 Decision rights and collaboration

- The user is CEO and has final approval over major changes to the game's identity, story canon, and overall direction.
- ChatGPT has delegated authority to make day-to-day creative and technical proposals and implementation choices within the approved direction.
- ChatGPT should challenge a technically harmful choice and explain the risk with a feasible alternative rather than silently implementing a damaging solution.
- Claude reviews; AI Studio assists with critical environment-dependent work; neither replaces the user's final authority.
- Do not invent story facts, change the user's supplied plot, or add major plot events without approval.
- Environmental and production details that the user has delegated to ChatGPT should be designed proactively rather than sent back as a long list of questions.

## 3. Core Production Principles

1. **Incremental construction:** Work on one bounded component or playable slice at a time. Do not build the entire game at once.
2. **Story-first design:** Read the supplied story and extract its confirmed facts before inventing environments or mechanics.
3. **Creative ownership within delegation:** ChatGPT designs the map, terrain, architecture, environmental details, and local content unless the user later changes that delegation.
4. **Technical feasibility:** Every proposal must be checked against Godot, Android constraints, available tools, asset licensing, and realistic production effort.
5. **Playable verification:** A feature is not complete merely because code or assets exist. Test the behavior in the engine or clearly label it untested.
6. **No false completion:** A successful export/build does not prove the game is playable or bug-free. Report each failed, skipped, blocked, and untested requirement.
7. **Preserve work:** Keep GitHub as the durable source of truth; commit and verify completed work on the intended branch.
8. **No bulk implementation:** Avoid creating a large collection of unverified assets or systems in one pass. Build a small working foundation, validate it, then expand.
9. **Asset provenance:** Record source and license for external assets. Never treat “free download” as proof of open-source or commercial-use permission.
10. **Mobile-aware design:** Make visual and gameplay choices with Android memory, CPU/GPU limits, storage, input, and thermal constraints in mind.

## 4. Character Reference and Protagonist

### 4.1 Protagonist

- **Working name:** Leo (temporary; not confirmed as final).
- **Age:** 24 years old (user-confirmed; canonical for the current design).
- **Education:** Graduated from a university in Visia with a **Bachelor's degree in General Mechanical Engineering**. His current occupation and whether he works as an engineer are not yet specified.
- **Weapon design and fabrication:** Leo designed his own weapon using an engineering design of his own invention. He enlisted the help of an **unidentified friend**, a graduate of a craft-oriented university/program, to manufacture the required components.
- **Weapon name:** **Kraydek (كرايدك)**.
- **External appearance and form:** Kraydek has a classic, conventional firearm appearance — comparable in overall style to an ordinary classic gun/pistol. It is not oversized, exaggerated, bulky, bizarre, or overtly futuristic in appearance. Its distinctive feature is concealed within its internal design and technology, not its external silhouette.
- **Ammunition:** Ordinary/standard ammunition; there is no special ammunition type.
- **Internal technology:** The weapon itself contains the distinctive fictional magnetic technology/effect that enables its ordinary-ammunition shots to penetrate metals and machinery/mechanical systems, according to the user's concept. Its magnetic energy is sourced from kinetic energy: exposure to movement charges the weapon by supplying/collecting kinetic energy and converting it into magnetic charge. If the weapon remains stationary for an extended period, its stored energy may gradually leak away (energy leakage), potentially depleting the charge. Movement therefore replenishes or builds its charge, while prolonged stillness can reduce it. The exact conversion mechanism, charging rate, leakage rate, capacity, operating limits, and audiovisual presentation remain unspecified; do not invent them as canon. Do not invent them as canon.
- **Age rationale:** The user chose 24 to preserve a youthful context and leave room for visible development during early adulthood; the user considers this period suitable for faster character progression.
- **Reference:** User supplied a character-sheet image on 2026-12-29.
- **Visible preliminary design:** Dark, somewhat messy hair; black sunglasses; dark long coat; dark scarf/high collar; dark gloves, trousers, and boots; predominantly black/purple presentation. The clothing shown is exactly the uniform worn by **فريق القوات (Forces Team)**, as clarified by the user; it is not merely an arbitrary formal outfit. The exact organization structure, uniform regulations, and Leo's membership/official status within this team are not established by this clarification alone.
- **Important clarification:** The formal outfit shown in the reference is not clothing Leo wears all the time. In the opening, he wears it after waking and choosing it from his wardrobe. He initially wakes in sleepwear.
- **Personality notes established by the user:** Narcissistic and notably indifferent; when he notices two suspicious black-clothed observers while fishing, he does not give them much attention.
- **Weapon:** A handgun is his initial primary weapon in the described opening.

The supplied image is a preliminary appearance reference, not a complete final character specification. The user creates the character model. ChatGPT is responsible for proposing the rig and animation pipeline after receiving a model.

### 4.2 Personality, interests, and learned skills — user-confirmed

The user has further defined Leo's personality and personal interests:

- **Personality:** Indifferent, melancholic, and narcissistic. Preserve the established dark/quiet arrogance; do not turn him into a loud or cheerful show-off.
- **Behavior in intense moments:** Even when events become powerful, tense, or dramatic, Leo may remain uninterested or openly indifferent. He may respond with joking sarcasm or a dry, humorous remark, and can give the impression that boredom has suddenly arrived on its own.
- **Narrative reason — deliberately unrevealed:** The user clarified that this behavior is not intended merely to make Leo seem stronger or more impressive. It has story-related causes connected to his family, which will be revealed later. Do not invent, infer, foreshadow, or prematurely explain those causes. Preserve them as a reserved narrative mystery until the user reveals more.
- **Fishing:** One of his preferred activities. As a child, he used to go fishing with his grandfather. This gives fishing a personal childhood connection, but the user has not yet specified the grandfather's identity beyond this relationship, his current status, or any further story significance.
- **Childhood and grandfather:** Leo lived with his grandfather in Visia from childhood. He later chose to isolate himself outside the village to devote himself fully to training. He still visits his grandfather from time to time.
- **Parents:** Their circumstances and role in Leo's life remain unspecified. Do not infer that they are deceased, absent, estranged, or otherwise characterize their status.
- **Golf:** He enjoys playing golf.
- **Target shooting / precision shooting:** He is a professional-level shot and highly skilled at aiming. The user says he inherited/acquired this trait from his mother. Do not invent further details about his mother's identity, history, or current status.
- **Archery:** A personal hobby; he spends some of his free time practising it. Keep archery distinct from his professional target-shooting skill unless the user later clarifies otherwise.
- **Cooking:** He has an intermediate level of cooking skill and can prepare meals for himself. He is not a professional chef, but he is capable of cooking independently.

Design implications (creative implementation guidance, not additional story canon):
- Fishing, golf, and archery can inform optional activities or environmental props when they fit the location and pacing.
- His professional precision-shooting skill should be reflected in aiming feel and accuracy rather than assuming every weapon or combat system is automatically mastered.
- His cooking ability supports believable self-sufficiency at home and can inform simple cooking interactions later.
- The childhood fishing memory may inform the emotional texture of fishing scenes, but do not add flashbacks, dialogue, or plot revelations unless the user supplies or approves them.




### 4.3 Additional profile, physical traits, status, and recognition — user-confirmed

- **Preferred colors:** Black and blackish purple (very dark purple).
- **Height:** To be determined visually from the user's supplied reference image. No exact numerical height has been established; do not invent a measurement.
- **Languages:** Arabic and English. The user's statement establishes both languages in Leo's profile; proficiency levels, fluency, and primary language are unspecified.
- **Dominant arm:** Right.
- **Dominant foot:** Right.
- **Muscular capability:** Moderate.
- **Eye color:** Black / blackish purple (very dark purple).
- **Social status / designation:** Citizen / explorer.
- **Awards and achievements:**
  - Two academic-excellence awards, received in the penultimate and the preceding stage/year of secondary school. The exact school-year labels and award titles are not yet specified.
  - A **shooting/marksmanship semi-final award**. The exact competition, date, and whether this was a tournament or another event remain unspecified.
- **Home region climate/type:** Temperate.
- **Village leadership / masters:** The user states that there are many village masters/leaders, but they are unidentified. Their exact title, role, authority, and identities remain unresolved.
- **Visia's regional recognition:** Visia has a moderate level of recognition across the entire eastern part of the world/region. Do not inflate this to worldwide fame or reduce it to a purely local reputation.

Do not infer a precise height from the image without a reliable scale reference, and do not invent proficiency levels, award names, leadership identities, or additional titles.

### 4.4 Failed Team of Abilities entrance examination — user-confirmed

- Leo previously applied to take the entrance examination for the **Team of Abilities**.
- He took part in the examination but failed during its **first stage**; he did not progress beyond that stage.
- The first-stage test involved confronting enemies alongside experienced/professional fighters.

Keep the following details unresolved until the user supplies them:
- The reason Leo failed.
- The identity and number of the enemies.
- The identities of the professional fighters and how the candidates were expected to cooperate with them.
- The examination's location, exact rules, and consequences of failure.
- Whether the failure affected Leo's attitude, reputation, or later choices.

Do not portray the failure as proof that Leo lacks precision-shooting skill: the user has separately established that he is a professional-level marksman, but has not yet explained how that skill related to this examination.



### 4.5 Character states: ordinary mode and “Core of Agitation” — user-confirmed concept

The user has established that every character in the story has two modes/states:

1. **Ordinary mode:** the character's regular state.
2. **“Core of Agitation” (كور التهيج):** a loss-of-control state. It is not an ordinary, consciously chosen combat mode or a deliberate power-up that a character simply activates at will. In this state, the character loses control and uses the maximum of their abilities and available potential at that point.

**Important power-scaling clarification:**
- “Maximum” is relative to the character's current level/rank, not necessarily the absolute ceiling they could ever reach.
- For example, a character at rank/level **A** may express their full available capacity in this state, while that capacity may be surpassed if the character later reaches **SS**.
- Therefore, do not treat a character's Core of Agitation at rank A as equal to their ultimate possible power at SS.
- **User-confirmed power-level scale, weakest to strongest:** D / C / B / A / S- / S / S+ / SS / SS+ / SSS / SSS+ / SuperTop (12 levels).
- **Below the main ranked scale:** the user clarified that C is not among the weakest possible levels. There are much lower power categories, including the examples **F**, **small**, **very small**, **tiny small**, and **no any power**. Treat these as below the ordinary D–SuperTop ranked scale for now; their exact formal ordering, naming convention, and whether all are ranks or descriptive categories have not yet been fully specified.
- **Leo's current level:** C overall. His shooting/marksmanship specialization is level B.
- **Natural knight benchmark:** a normal knight is generally around C–B. Leo's overall C therefore places him within the ordinary knight range, while his B-level shooting is a stronger specialist attribute.
- Keep overall level distinct from skill-specific ratings. Do not infer that Leo is B overall from his B-level shooting, or invent ratings for his other skills.
- Use this scale when describing a character's current level and the level-relative ceiling of their Core of Agitation. Do not invent numerical stats, thresholds, or the criteria for moving between levels; those remain undefined.
- This two-mode concept applies to every character in the story, not only Leo.

- **User-confirmed emotional trigger:** Core of Agitation occurs when a character reaches the **extreme/maximum level** of any one of these emotional states: **anger, sadness, happiness, or misery (البؤس)**. It is not limited to anger; even extreme happiness can trigger it.
- The emotional threshold leads to loss of control; the character does not deliberately choose to enter the state.
- **Protagonist-specific narrative purpose:** The user included misery among the emotional triggers because Leo needs a **transformative stage** in his character arc. This establishes the narrative importance of misery for Leo's development, but does not yet define what the transformation is, when it occurs, how it appears, or what changes as a result.
- **Still unconfirmed:** whether the state can be resisted or ended once triggered, its duration, physical/psychological consequences, visual/audio effects, the precise distinction (if any) between sadness and misery in the game's emotional system, the rank system beyond the user's A and SS examples, and the nature and consequences of Leo's transformative stage. Do not invent these as canon until clarified.

## 5. Setting and Initial Geographic Facts

### 5.1 World character

The setting is described as an ancient era with a modern-development flavour. This is a creative contrast to be interpreted through architecture, infrastructure, objects, materials, and level of development. Do not assume a specific real-world historical period or technology level without story support.

### 5.2 Relative map placement already specified by the user

- The village is in the **northeastern** part of the map, relatively close to the centre.
- Leo's home is in the **southeastern** part of the map, relatively close to the centre.
- The home is isolated in a forest, away from the village.
- A short river separates the village and the home.
- A small fishing hut is beside the river and close to Leo's home.

These are relative placement constraints, not a finalized map scale or measured coordinates.

### 5.3 Creative direction delegated to ChatGPT

ChatGPT is responsible for inventing and composing:
- Overall map silhouette and playable-region boundaries.
- Terrain height, slopes, valleys, forest clearings, and sightlines.
- Mountains, hills, rivers, riverbanks, bridges, paths, roads, and crossings.
- Village footprint, streets, buildings, landmarks, and surrounding farmland.
- Leo's house exterior/interior, furniture, rooms, storage, and nearby props.
- Fishing hut and riverside details.
- Villagers, wildlife, enemies, observers, and their placement/behaviour when story permits.
- Environmental storytelling, lighting, weather, atmosphere, and points of interest.

The user has explicitly said they will not prescribe the house design, furniture, or similar small details; ChatGPT should invent these in a way it can plan and implement coherently. Do not treat illustrative images or earlier assistant suggestions as approved final designs.

### 5.5 Educational institutions in Visia — user-confirmed

The user also established preliminary world-ranking positions for Visia's three universities, within the planned wider university system across the game world:
- **General university:** 19th.
- **Craft university:** 28th.
- **Technical university:** 43rd.

These are the current preliminary rankings in the fictional world's university classification. The ranking authority, methodology, year/season, and whether the positions are permanent or periodically updated have not yet been defined.

The user established that Visia contains:
- One primary school.
- One secondary school.
- Three universities, with distinct institutional orientations:
  1. **General university**.
  2. **Technical university**.
  3. **Craft university**.

Leo graduated from a university in his home village, Visia, with a **Bachelor's degree in General Mechanical Engineering**. The specific university he attended has not yet been identified; do not assume which of the three institutions awarded the degree until clarified.

Creative/planning implications (not additional canon):
- These institutions make Visia an educational centre as well as a residential, commercial, and craft settlement.
- Their campus sizes, faculties, admission requirements, student population, history, and relationship with nearby settlements remain to be designed.
- Do not infer that Leo currently works as a mechanical engineer from his degree alone.

### 5.4 Proposed village zoning and economic structure — awaiting CEO approval

The user has proposed that Visia be divided at a high level into residential homes, commerce, crafts, and independent/free shops. The following is a Creative Director proposal for useful subcategories, not yet fixed canon or a finalized map layout.

**A. Residential district**
- Family homes of varied sizes and means.
- Small clusters of homes along quieter lanes, with shared wells/courtyards or communal spaces where appropriate.
- Keep residential streets distinct from the busiest workshop and market activity while allowing practical access.

**B. Commerce — traders and regular suppliers**
Commerce primarily concerns buying, selling, storage, and distribution rather than making goods on-site. Possible branches:
- Food and produce merchants: grain, flour, fruit, vegetables, meat, fish, dairy, and preserved food.
- General provisions and household supplies: candles, soap, containers, rope, basic tools, and daily necessities.
- Cloth and clothing merchants: fabric, ready-made garments, footwear, and accessories.
- Livestock, horse, and stable trade: buying/selling animals, feed, tack, and related supplies.
- Building and raw-material suppliers: timber, stone, metal stock, and other construction materials.
- Merchant warehouses and bulk traders: storage and supply for farms, workshops, and other shops.

**C. Crafts — makers, repairers, and skilled trades**
Craftspeople create, process, or repair goods. Possible branches:
- Blacksmithing and metalwork: tools, fittings, hinges, nails, and ordinary weapon repair.
- Carpentry and joinery: furniture, doors, carts, handles, and household woodwork.
- Tailoring and weaving: garments, alterations, cloth, and stitching.
- Leatherworking: belts, bags, harnesses, saddles, and leather repairs.
- Pottery and ceramics: jars, bowls, storage vessels, and tiles.
- Milling and food processing: grinding grain and preparing basic processed goods.
- Masonry and construction: stonework, walls, paving, and building repair.
- Fishing-net and rope making: nets, lines, ropes, and practical river equipment.
- Stable and animal-care trades: shoeing horses, repairing tack, and routine animal equipment.

**D. Independent / free shops**
These are individually run outlets with varied or specialized offerings; they need not belong to one shared commercial branch or workshop cluster. Possible examples:
- A small book, map, or writing-supplies shop.
- Herbalist or everyday remedies shop (without assuming supernatural medicine).
- Curiosities and second-hand goods shop.
- Fishing and outdoor equipment shop.
- Sporting and leisure goods shop.
- Small eatery, bakery counter, tea/refreshment stall, or inn.
- A rotating stall or rented shop whose stock changes with travelling sellers.

**Planning guidance**
- Do not place every listed business in the first playable slice. These are a pool of options for later village development.
- Group noisy or smoky workshops near a service lane or the village edge, with suitable separation from homes and food handling.
- Place everyday food and provisions closer to the residential footpaths and a central gathering/market area.
- Let the independent shops add variety and memorable local character without duplicating every core merchant or craft.
- The user has not yet approved the exact number of shops, individual owners, prices, guilds, market days, or final street layout. Do not invent those as established story facts.
- Keep the village's fictional identity grounded in its own lore; do not copy a specific real-world historical town plan.

### 5.9 Village name — Visia

The user has chosen **Visia** as the new village name, replacing the previous working name **York Village**.

- **Canonical in-world name:** Visia.
- The user wants a wholly fictional name, with no intended reference to a real-world place, country, culture, or historical tradition.
- Treat Visia as an original name belonging to the game's fictional world.
- Do not derive architecture, culture, history, geography, or naming conventions from real-world places based on this name.
- Develop Visia's identity from the world's own lore and the community values already established by the user: work and earning through effort, horsemanship, and defence.
- Use **Visia** consistently in dialogue, map labels, objectives, and design documentation unless the user later changes it.

### 5.7 Village name — creative proposal awaiting CEO approval

The village has not yet been given a user-confirmed name. ChatGPT's current leading proposal is **Rukkan (رُكّان)**.

Creative rationale:
- The sound is firm and grounded, suitable for an established settlement rather than a whimsical fantasy hamlet.
- It can evoke steadiness, foundations, and a community that takes pride in labour, horsemanship, and defending its home.
- It is short and easy to remember and pronounce in Arabic.

Alternative names considered:
- **Sarwan (سَرْوان):** softer and more pastoral, suitable for a settlement shaped by woodland, fields, and river life.
- **Mirsan (مِرْسان):** more strongly evokes horses, reins, and equestrian tradition.
- **Aswar (أَسْوار):** suggests protection and defensive identity, but is more literal and may imply walls or fortifications.

**Status:** These are naming proposals only. No village name becomes canon until the user approves one. The name should fit the world's own language and history once those are established.

### 5.6 Relatives and close connections — deliberately unrevealed

The user clarified that Leo's relatives and other close connections have not yet been introduced because they have a very strong role in the story. Their disappearance is one of the story's major interconnected mysteries, described by the user as one of the lines/faces of a Rubik's Cube.

Production and narrative rules:
- Treat the absence/disappearance of Leo's relatives and close connections as a major story mystery, not incidental background.
- Do not invent their names, number, relationships, personalities, whereabouts, fate, reasons for disappearance, or chronology.
- Do not reveal or imply a solution prematurely through dialogue, props, documents, environmental storytelling, or NPC exposition.
- Preserve narrative space for clues and connections to be revealed gradually when the user supplies more story.
- The Rubik's Cube comparison signals that this mystery is connected to other parts of the larger plot; the exact connections are not yet known and must remain unresolved in the design document.

### 5.5 Social values and Leo's separation from the village — user-confirmed background

The user's latest clarification establishes the social and ideological reason Leo lives apart from the village:

- The village community values the idea of working and earning through effort.
- The villagers value horsemanship and the defensive tradition/culture associated with it.
- Leo considers that way of life unsuitable for him.
- Leo admires the **Team of Abilities** (فريق القدرات).
- The user clarified that the people referred to as أصحاب القدرات rely on their physical capabilities and ordinary, conventional tools in attack and defence. They are not supernatural beings and their abilities are not magical or fantastical powers.
- The Team of Abilities is comparable to a higher-level/elite force within the world's social and defensive order; this is a description of its standing, not a claim that it is a supernatural force.
- Leo dislikes spending his time working.
- His personality combines narcissism and arrogance with a melancholic/dark quality: **melancholic arrogance** rather than cheerful or loud boastfulness.

This background explains his social distance from the village. It is not merely geographical isolation: it reflects a difference in values, ambitions, and self-image. Do not portray the village as hostile to Leo or claim that it expelled him; the user has not said that. Do not yet invent the structure, members, powers, history, or moral alignment of the Team of Abilities. Those details remain open until the user supplies more lore or delegates their invention.

### 5.4 Geographic design constraints

- Preserve the user's north-east / south-east relative placement.
- The river must remain short in the initial described relationship and separate village and home.
- The fishing hut must be near both the river and Leo's home.
- Keep the first playable area compact and meaningful. Expand the world later.
- Do not reveal or build the entire world at once.
- The village, mountains, farms, bridges, and distant areas may be represented initially through silhouettes, vistas, or blocked routes if they are outside the first playable slice.

## 6. Opening Story — User-Supplied Canon

This section records the user's story as provided. It should not be silently rewritten.

### 6.1 Dream / void sequence

1. The game begins with Leo in a dark environment where there is no visible ground or other recognizable object—only emptiness/void.
2. Leo wears the formal outfit shown in the reference image.
3. The camera position, lens, framing, and movement are to be designed by ChatGPT.
4. Leo slowly walks forward with imposing presence and a melancholy-dominated emotional state.
5. He looks right and left, but the surroundings remain pitch-dark.
6. A brown toy horse doll appears on the ground.
7. Leo bends down to pick it up.
8. Before he touches it, the toy tears apart and evaporates like steam/vapour.
9. An alarm rings.
10. Leo wakes up wearing sleepwear.

### 6.2 Waking and leaving the house

1. Leo appears not to care much about the dream.
2. He turns off the alarm.
3. He gets up, goes to his wardrobe, and takes his formal clothes.
4. He leaves the house.
5. His house is isolated in the forest, away from the village.
6. He sits on a cut tree beside the house.
7. He says: **“حسناً، لا بأس بجولة بسيطة”** / “Well, no harm in a little walk.”
8. The player then receives control.

### 6.3 First playable objective: explore the house and surroundings

- The first objective is to explore the house and nearby area.
- The player can inspect and explore the interior and surroundings.
- Optional/available pickups described by the user:
  - Two apples from the refrigerator.
  - One loaf of bread.
  - One piece of raw beef.
  - Leo's handgun.
- The exact room arrangement, furniture, item placement, interaction prompts, and house architecture are delegated to ChatGPT to invent.

The availability and pickup logic should be designed so optional food collection does not block the main progression unless the user later specifies otherwise. The handgun is available to be collected during this exploration; its exact placement is a creative design decision.

### 6.4 Fishing objective

1. After the house exploration stage, the next objective directs Leo to fish.
2. Leo goes to the small hut beside the river, near his house.
3. He takes a fishing rod from the hut.
4. He begins fishing.
5. While fishing, he notices two figures in black clothing watching him.
6. Leo does not give them much attention because of his narcissistic and indifferent nature.
7. He completes the fishing activity.
8. He returns to his nearby house and enters it.
9. **The supplied opening sequence stops here.** Do not invent what happens after he enters the house without receiving more story from the user.

The exact fishing interaction, duration, catch count, and whether all catches are required remain to be designed. Do not add an attack or confrontation with the two observers in this opening segment unless the user later supplies it.

## 7. Initial Playable Slice — Production Interpretation

The initial scope is the playable section from player control after Leo sits by the cut tree through the fishing sequence and his return inside the house. The dream and waking sequence are part of the opening presentation, but the user has not yet dictated the final implementation order.

A proposed incremental order is:

1. **Foundation prototype:** Godot project, player movement, third-person camera, input, and interaction framework.
2. **House prototype:** exterior and a small interior, doors, interactable props, inventory/pickups, and handgun acquisition.
3. **Immediate surroundings:** forest clearing, cut tree, short paths, terrain, and readable navigation.
4. **River and fishing hut:** short river section, riverbanks, hut, fishing rod pickup, and fishing interaction.
5. **Observers:** two black-clothed figures placed so the player can notice them while fishing; no forced combat in this sequence.
6. **Return and stop point:** path back to the house, enter it, and end the currently supplied story segment.
7. **Opening cinematic:** implement the void, toy horse, alarm, wake-up, dressing, and transition to player control. The precise order of cinematic implementation may change to support production dependencies.

This order is a **production proposal**, not a change to narrative chronology. Build each item as a small verifiable milestone. Do not create the full map or all final-quality assets at once.

## 8. Gameplay and Interaction Requirements for the Opening

### 8.1 Player controller

The initial controller must support:
- Third-person movement and camera control.
- Walking and idle states as a minimum.
- Interacting with nearby objects.
- Navigating the house and outdoor area.
- Mobile-friendly touch controls for Android.

Sprint, jump, dodge, and combat are part of the broader planned game direction but should only be added to this slice when needed and verified.

### 8.2 Interactions and pickups

Initial interactables:
- Refrigerator / apples.
- Bread.
- Raw beef.
- Handgun.
- Fishing hut / fishing rod.
- Fishing spot / fishing activity.
- House entrance.

Use clear interaction feedback without cluttering the screen. Item inventory representation and exact UI are to be designed by ChatGPT and validated on Android.

### 8.3 Fishing

The fishing system for this opening can begin as a bounded interaction prototype rather than a complex simulation. It should communicate casting, waiting, a bite/catch, and completion clearly. The final mechanics and catch quantity are not yet specified by the user.

### 8.4 Observers

- Exactly two black-clothed figures are specified for this scene.
- Their presence is an unsettling visual clue.
- Leo notices them but does not react strongly.
- Their identity, motives, later plot significance, and future behaviour are not yet supplied; do not declare them canonically enemies or reveal their identities.

## 9. Technical Direction and Asset Pipeline

### 9.1 Engine and language

- **Proposed engine:** Godot 4.x.
- **Proposed scripting:** GDScript.
- **Target:** Android, with the actual target device and performance budget to be confirmed.
- Confirm the engine version, renderer, export templates, Android SDK/Java requirements, and build environment before committing to a technical baseline.

### 9.2 Formats

Proposed neutral interchange formats:
- 3D models, rigged characters, and environment meshes: GLB/glTF where practical.
- Textures: PNG or WebP; other formats only after checking Godot support and device cost.
- Audio: WAV or OGG depending on source quality and runtime needs.

Do not assume Unity or Unreal assets are directly compatible with Godot. Check mesh formats, materials, shaders, skeletons, animation, dependencies, and license terms. Conversion may be required.

### 9.3 Blender / rigging

Proposed character workflow:
1. User supplies a character model and its source files.
2. Inspect topology, scale, orientation, mesh separation, and deformation needs.
3. Design or adapt a skeleton suitable for the model.
4. Bind the mesh and create/adjust weights.
5. Add IK or auxiliary bones only where useful.
6. Test representative poses and deformations.
7. Create or adapt required animations.
8. Export and validate GLB.
9. Import into Godot and connect the animation system.
10. Test on Android.

Automatic rigging is not guaranteed to produce production-quality results for all meshes. Report when manual weight correction or topology changes are needed.

### 9.4 Open-source environment assets

ChatGPT should source and evaluate assets as needed, prioritizing clearly licensed assets with usable source files. Candidate asset sources may include Godot Asset Library, openly licensed repositories, and other marketplaces only where the individual asset license permits the intended use. Verify license per asset; do not assume a whole marketplace is open source.

### 9.5 Android rendering and performance

- Renderer choice must be tested on the target device.
- Prefer scalable environment detail and reusable modular assets.
- Use baked lighting or lower-cost lighting where appropriate.
- Avoid expensive real-time simulation unless device tests justify it.
- Use level-of-detail, occlusion, sensible texture sizes, and bounded visible geometry as the world expands.
- Establish measurable performance budgets after the target device is confirmed.

## 10. Audio Direction

ChatGPT is responsible for audio planning and integration:
- Dream ambience and sparse sound design.
- Footsteps and clothing movement.
- Alarm sound.
- House ambience and interaction sounds.
- Forest ambience, river sound, birds/wildlife where suitable.
- Fishing interaction sounds.
- Subtle audio cue for the two observers, if it improves the scene without revealing too much.

These are proposed audio needs derived from the supplied sequence, not a final soundtrack specification. Use original or appropriately licensed material.

## 11. QA, Testing, and Release Workflow

### 11.1 QA responsibility

Claude is the assigned independent reviewer. For each meaningful milestone, prepare a concise test brief containing:
- Intended behaviour.
- Files or systems changed.
- Acceptance criteria.
- Known limitations.
- Exact steps to reproduce.
- Results and logs available for review.

### 11.2 Evidence-based acceptance

A milestone is accepted only after relevant checks:
- Static/code review.
- Project import or headless checks where available.
- Scene/runtime checks where available.
- Android export/build checks when relevant.
- Real-device validation for device-specific controls, performance, and usability.

A successful build alone does not prove the gameplay works. Clearly label each acceptance criterion as passed, failed, blocked, or not tested.

### 11.3 AI Studio escalation

Escalate to AI Studio when the work demonstrably requires a real development environment or capabilities not available in the current environment. Provide a bounded task, required inputs, expected outputs, validation criteria, and a return package. Verify the result before merging it into the main project.

### 11.4 GitHub preservation

GitHub is the durable project source of truth. For completed changes:
1. Inspect the diff and affected files.
2. Run relevant tests.
3. Record results and limitations.
4. Commit to the correct branch.
5. Push and verify the commit exists remotely.
6. Record the milestone and next checkpoint.

Never claim a change was committed, pushed, built, or tested unless the corresponding action succeeded and was verified.

## 12. Repository and Branch Strategy

- **Repository:** h94687820/Nightmare-of-the-Stars
- **Current documentation branch observed during this update:** main.
- Previously proposed branches:
  - **game-dev** — Godot game development and Android export.
  - **character-workshop** — Blender character rigging, clothing, and animation.

Branch creation and Codespaces setup are not confirmed by this document update. Verify actual branch state before relying on it. Keep this document as the canonical design reference and update it after each game-related message, preserving history through the changelog.

## 13. Development Environment Strategy and Constraints

The user previously considered replacing manual Codespaces operation with a temporary or cloud-based development environment. No final environment choice has yet been approved.

Potential approaches:
- ChatGPT's available temporary execution environment for bounded file processing and scripts, subject to actual measured resources and session persistence.
- GitHub Actions for repeatable automated checks and builds.
- A separately provisioned persistent cloud development server for long-running work, if required and affordable.
- AI Studio for critical tasks needing a genuine development environment.

Do not assume the current ChatGPT execution environment has a GPU, durable storage, or enough resources for a full 3D production build. Measure CPU, RAM, disk, GPU availability, and tool availability before making environment claims. Keep persistent work in GitHub and/or a separately verified storage service.

## 14. Open Questions and Unconfirmed Details

These items are intentionally left open rather than invented as story facts:
- Whether Leo becomes the final protagonist name.
- The wider plot, lore, factions, and meaning of the brown toy horse.
- The identity and motives of the two black-clothed observers.
- The exact map dimensions, scale, elevation, and traversable boundaries.
- The exact architectural language and technology level of the ancient-era/modern-development setting.
- Final house layout, room count, furniture, and prop design (delegated to ChatGPT to propose).
- Final village layout, mountain/river/bridge/road/farm designs (delegated to ChatGPT to propose).
- The final character rig and bone naming standard.
- The exact fishing mechanics and catch quantity.
- Final weapon behaviour and combat implementation.
- The target Android device/performance budget.
- Exact Godot version, renderer, and development environment.
- Final branch/Codespaces setup.

### 2026-12-29 — Village naming proposals

- Added the creative name proposal **Rukkan (رُكّان)** as the current leading candidate.
- Recorded Sarwan, Mirsan, and Aswar as alternatives with their intended tonal associations.
- Marked all names as proposals awaiting the user's approval; none is established canon.

### 2026-12-29 — Assessment of “York Village”

- Recorded the user's proposed name York Village.
- Added the Creative Director's assessment of its English/British historical association and the option of using “York” in dialogue with “York Village” as a map label.
- Kept it as a candidate awaiting the user's decision; no canonical name change made.

### 2026-12-29 — Village renamed to Visia

- The user replaced the previous village name, York Village, with **Visia**.
- Recorded the user's intention that the name be wholly fictional and not refer to any real-world place, culture, country, or historical period.
- Established Visia as the current canonical village name and replaced York Village in current design usage.
- Retained the rule that the village's architecture and culture must emerge from the game's own lore and established community values.

## 15. Change Log
### 2026-12-29 — Relatives and close connections as a central mystery

- Recorded that Leo's relatives and close connections have not yet been introduced because they play a very strong role in the story.
- Recorded their disappearance as one of the interconnected mysteries, likened by the user to one face/line of a Rubik's Cube.
- Added a strict narrative guardrail against inventing identities, relationships, fate, motives, chronology, or premature clues before the user reveals more.

### 2026-12-29 — Leo's social background and reason for isolation

- Added that the village community values honest work, earning through effort, horsemanship, and defensive culture.
- Added that Leo regards this lifestyle as unsuitable for him, dislikes spending his time working, and admires the Team of Abilities, a power within the world's broader forces that also include knights.
- Clarified his arrogance as melancholic/dark arrogance, not simply cheerful boastfulness.
- Superseded the earlier interpretation that Leo's separation was primarily social or ideological: the user clarified that he chose to live outside Visia to devote himself fully to training. Do not portray him as expelled, rejected, or hostilely separated from the village.
- Left the Team of Abilities' membership, structure, powers, history, and alignment unconfirmed.


### 2026-12-29 — Opening story, studio responsibilities, and incremental production rules

- Recorded the user's preliminary visual reference and working protagonist name Leo.
- Recorded the ancient-era setting with a modern-development character.
- Recorded the relative map placement: village north-east near the centre; isolated forest home south-east near the centre; short river between them; fishing hut near the home and river.
- Recorded the void dream, brown toy horse, disintegration into vapour, alarm, waking, dressing, and line beside the cut tree.
- Recorded the first playable exploration objective and available food/handgun pickups.
- Recorded the fishing hut, fishing rod, fishing activity, two black-clothed observers, Leo's indifference, and return to the house as the current stopping point.
- Recorded the user's explicit delegation of environment and world invention to ChatGPT rather than requiring the user to specify house, furniture, terrain, and similar details.
- Recorded the virtual-studio role assignment: user as CEO and character team; ChatGPT as Game Director, Creative Director, Executive Producer, animation, environment, programming, and audio teams; Claude as QA/testing; AI Studio for critical tasks requiring a real development environment.
- Established that role names must translate into actual responsibilities, deliverables, and evidence-based execution—not merely labels.
- Established incremental construction as a core rule: build small, testable pieces rather than the entire game at once.
- Recorded the requirement to update this living document after each new game-related message.
- Preserved all earlier broad project direction and marked unconfirmed details as open rather than silently replacing them.


### 2026-12-29 — Visia confirmed as the fictional village name

- Updated the village's canonical name from York Village to **Visia**, following the user's latest decision.
- Clarified that Visia is intended as a purely fictional name, without deliberate real-world cultural or geographical associations.
- Superseded earlier naming proposals and York Village references for all current design and production use.


### 2026-12-29 — Leo's personality, interests, and skills expanded

- Added the user's clarification that Leo is indifferent, melancholic, and narcissistic.
- Recorded his interests in fishing and golf, and archery as a personal hobby.
- Recorded that Leo is a professional-level marksman/precision shooter and that he got this trait from his mother.
- Recorded that he has intermediate cooking ability and can cook for himself.
- Added that he fished with his grandfather during childhood, preserving this as a personal background fact without inventing the grandfather's further story.
- Added implementation guidance while keeping optional activities and any family-related narrative implications separate from confirmed canon.


### 2026-12-29 — Leo's Team of Abilities entrance examination

- Recorded that Leo applied for and took the Team of Abilities entrance examination.
- Recorded that he failed in the first stage, which involved facing enemies alongside experienced/professional fighters.
- Left the cause of failure, opponents, accompanying professionals, rules, and consequences unspecified.


### 2026-12-29 — Clarification of the Team of Abilities

- Clarified that أصحاب القدرات use physical capabilities and ordinary/conventional tools for attack and defence; they do not possess supernatural or magical powers.
- Clarified that the Team of Abilities is comparable to a higher-level/elite force, not a fantastical or supernatural force.
- Corrected the earlier wording that could imply a supernatural faction or power.


### 2026-12-29 — Two character modes and rank-relative maximum potential

- Recorded that every story character has an ordinary mode and a “Core of Agitation” mode (كور التهيج).
- Defined the latter, per the user, as using the character's maximum abilities and potential available at their current level.
- Clarified with the user's A-to-SS example that a character's maximum at rank A is not necessarily their ultimate maximum if they later reach SS.
- Left activation, duration, costs, drawbacks, detailed rank structure, and final English terminology unresolved.


### 2026-12-29 — User-confirmed power-level scale

- Added the 12-level power scale in ascending order: D, C, B, A, S-, S, S+, SS, SS+, SSS, SSS+, SuperTop.
- Connected the scale to the existing rule that Core of Agitation expresses the character's maximum available potential at their current level.
- Left level criteria, numerical values, and advancement rules undefined.


### 2026-12-29 — Leo's current overall and shooting levels

- Recorded Leo's current overall level as C.
- Recorded his shooting/marksmanship specialization as B.
- Recorded the user's benchmark that a normal knight is generally in the C–B range.
- Clarified that overall level and specialist skill ratings must remain distinct.


### 2026-12-29 — Clarification of very low power categories

- Recorded that C is not one of the weakest possible power levels.
- Added the user's examples of much lower categories: F, small, very small, tiny small, and no any power.
- Left their exact ordering and whether they are formal ranks or descriptive labels open for clarification.


### 2026-12-29 — Core of Agitation clarified as loss of control

- Clarified that Core of Agitation is used only as a form/state of losing control.
- Explicitly distinguished it from a consciously selected or freely activated combat power-up.
- Left the cause, resistance, duration, ending conditions, and consequences of the loss of control unresolved.


### 2026-12-29 — Emotional triggers for Core of Agitation

- Recorded that Core of Agitation occurs when a character reaches the extreme/maximum level of anger, sadness, happiness, or misery (البؤس).
- Clarified that the trigger is not limited to anger; extreme happiness can also lead to the state.
- Preserved the defining rule that this is loss of control, not a consciously chosen activation.
- Left duration, resistance, ending conditions, and consequences unresolved.


### 2026-12-29 — Narrative purpose of misery for Leo

- Recorded that misery is included among the emotional triggers because Leo needs a transformative stage in his character arc.
- Clarified that this gives misery a specific narrative role for the protagonist, without yet defining the transformation's form, timing, appearance, or consequences.


### 2026-12-29 — Preliminary age recommendation for Leo

- Based on the supplied character reference image, ChatGPT's visual-design recommendation is an age range of **24–29**, with **26** as the preferred candidate.
- This is a proposal only; the user's final decision has not yet been supplied. Do not treat 26 as confirmed canon until approved.

### 2026-12-29 — Leo's childhood with his grandfather and self-imposed training isolation

- Recorded that Leo lived with his grandfather in Visia from childhood.
- Clarified that Leo later chose to isolate himself outside the village in order to dedicate himself fully to training.
- Recorded that he continues to visit his grandfather from time to time.
- Left his parents' circumstances and role unspecified; no assumptions are to be made about their status or relationship with Leo.
- Superseded the earlier interpretation that his isolation was primarily social or ideological. His confirmed reason for living outside the village is focused training.


### 2026-12-29 — Proposed economic districts and business branches for Visia

- Recorded the user's initial village zoning structure: residential homes, commerce, crafts, and independent/free shops.
- Added a Creative Director proposal for sub-branches under commerce, crafts, and independent shops, distinguishing merchants/distributors from makers/repairers and individually run specialist outlets.
- Marked all detailed business categories and layout guidance as proposals awaiting approval; no shop count, owners, guilds, prices, market schedule, or final town layout has been established.


### 2026-12-29 — Leo's age confirmed by the user

- Set Leo's canonical current age to **24 years old**, superseding the earlier proposed age of 26.
- Recorded the user's narrative/design rationale: a youthful context and room for rapid-feeling development during early adulthood.


### 2026-12-29 — Visia's education system and Leo's university degree

- Recorded that Visia has a primary school and a secondary school.
- Recorded three universities in Visia: a general university, a technical university, and a craft university.
- Recorded that Leo graduated from a university in Visia with a Bachelor's degree in General Mechanical Engineering.
- Left the exact university Leo attended, the institutions' detailed faculties and structure, and Leo's current occupation unspecified.


### 2026-12-29 — Preliminary world rankings for Visia's universities

- Recorded the plan to introduce multiple universities across the wider game world.
- Set Visia's preliminary university rankings in the fictional world's classification: general university **19th**, craft university **28th**, and technical university **43rd**.
- Left the ranking authority, criteria, date/season, and update frequency unspecified.


### 2026-12-29 — Leo's self-designed weapon and unidentified craft-graduate friend

- Recorded that Leo created the engineering design for his own weapon.
- Recorded that he relied on an unidentified friend, who is a craft graduate, to manufacture the necessary parts.
- Preserved the friend's identity as unknown and left the weapon's type, design details, capabilities, materials, and the friend's specific craft specialty unresolved.


### 2026-12-29 — Science-fiction weapon ammunition concept

- Clarified that Leo's self-designed weapon fires a fictional projectile type carrying a magnetic charge.
- Recorded the defining fictional capability: the magnetically charged projectile can penetrate metals and machinery/mechanical systems.
- Framed this as a science-fiction technology in the game's world, without asserting real-world feasibility.
- Left the projectile name, detailed mechanism, limitations, energy source, weapon form, and audiovisual presentation unresolved.


### 2026-12-29 — Kraydek named; ordinary ammunition clarification

- Named Leo's self-designed weapon **Kraydek (كرايدك)**.
- Clarified that Kraydek uses ordinary ammunition; there is no special magnetized ammunition type.
- Established that the weapon itself is the source of its distinctive fictional magnetic technology/effect, which enables its shots to penetrate metals and machinery according to the concept.
- Left the exact mechanism, limitations, energy source, and audiovisual presentation unresolved.


### 2026-12-29 — Kraydek's classic exterior clarified

- Clarified that Kraydek looks like a conventional classic firearm/pistol from the outside, not an oversized, exaggerated, strange, or visibly futuristic weapon.
- Its special quality is in its internal design and technology; its ammunition remains ordinary.


### 2026-12-29 — Kraydek's kinetic-energy charging and idle leakage

- Established that Kraydek derives the energy for its magnetic technology from kinetic energy.
- Exposure to movement charges the weapon; its internal system uses that kinetic energy to build magnetic charge.
- Prolonged stillness can cause stored energy to leak away gradually and may eventually deplete the weapon's charge.
- The weapon's classic external appearance and ordinary ammunition remain unchanged.
- Left the exact energy-conversion mechanism, what forms of movement are sufficient, charging and leakage rates, capacity, and operational thresholds unspecified.


### 2026-12-29 — Leo's clothing identified as the Forces Team uniform

- Clarified that the outfit shown in Leo's reference image is exactly the uniform of **فريق القوات (Forces Team)**.
- This replaces the earlier interpretation of the clothing as simply a generic formal outfit: its appearance has an in-world institutional identity.
- Did not equate فريق القوات with فريق القدرات; their relationship has not been established.
- Did not infer from the uniform alone whether Leo is currently an official member, former member, candidate, or wears it for another reason; that status remains unspecified unless clarified by the user.


### 2026-12-29 — Leo's expanded profile and Visia's regional recognition

- Added Leo's preferred colors, visual-height reference (without inventing a numerical measurement), Arabic and English languages, right-dominant arm and foot, moderate muscular capability, and black/blackish-purple eye color.
- Recorded his status as citizen/explorer.
- Added two secondary-school academic-excellence awards and a shooting/marksmanship semi-final award, preserving unspecified award titles and exact event details.
- Recorded the surrounding region as temperate.
- Recorded that Visia has many village masters/leaders whose identities and exact roles remain unknown.
- Recorded Visia's moderate recognition throughout the eastern region, not worldwide fame.


### 2026-12-29 — Leo's behavior during intense moments

- Added the user's clarification that Leo may remain uninterested or indifferent during intense or dramatic moments.
- Recorded his use of joking sarcasm and the impression that boredom has arrived on its own, even in moments that would normally provoke a strong reaction.
- Clarified that this outward behavior does not mean Leo is incapable of fear or other genuine emotions.


### 2026-12-29 — Family-related narrative cause behind Leo's intense-moment behavior

- Clarified that Leo's indifference, joking sarcasm, and apparent boredom in intense moments are not simply a device to make him seem stronger.
- Recorded that the behavior has story-related causes connected to his family.
- Kept the causes unrevealed by design; do not invent explanations, infer the family connection, or disclose/foreshadow a solution before the user provides it.


### 2026-12-29 — Small initial playable region and player-controlled graphics settings

- Clarified the initial APK / first playable build scope: it should contain only the small area required by the story's current stage, not a complete world or a fully built map.
- The initial playable space should focus on the currently relevant locations and connections, such as Leo's isolated home, its nearby forest, the short river, the fishing hut, and only the portion of Visia needed by the current playable sequence.
- Add a temporary world boundary around the playable space so the player cannot walk or fall into the void. The boundary may be implemented as an invisible collision barrier or, where appropriate, integrated into natural-looking terrain and environmental blockers. This is a temporary production solution, not a permanent change to the world's geography.
- Expand the playable world incrementally as the story reaches new areas. Do not spend production effort building inaccessible future regions for the first APK.
- **Visual-quality requirement:** reducing the initial map's geographic scope must not mean reducing the quality, detail, craftsmanship, or visual ambition of the areas that are included. Build each released area to the intended high visual standard, then expand the world in controlled stages.
- The user plans a player-controlled graphics/rendering settings menu inspired by Minecraft's configurable graphics options. The exact settings, presets, and naming are not yet specified or approved.
- Technical distinction for implementation: Godot's underlying renderer choice (Forward+, Mobile, or Compatibility) is a project/startup-level architecture decision, not a normal graphics-quality option that should be assumed switchable live during gameplay. The in-game settings should primarily expose supported quality/performance controls and rendering features that can safely be adjusted at runtime. Any renderer-backend switching would need separate investigation and must not be promised as an ordinary toggle.
- Preserve the project's mobile-aware approach: design high-quality content first, then provide adjustable quality/performance levels suitable for different Android devices, with actual device testing before finalizing presets.
