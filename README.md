# pp_core_addon

Core items, item tags, characters and HUD for [Perhaps Purloined](https://github.com/Perhaps-Purloined/perhaps_purloined).

To add an item, follow [docs/adding-items.md](docs/adding-items.md). Item files use the schema from the pinned [`pp_manifests`](manifests/) submodule. Clone with `--recurse-submodules` so schema validation is available locally:

```sh
git clone --recurse-submodules https://github.com/Perhaps-Purloined/pp_core_addon.git
```

`pp_manifests` contains independently versioned pins of the add-on and item manifest repositories. The core add-on chooses when to adopt a new compatible pair; manifest updates do not automatically change this repository.

The layout follows the add-on format (`manifest.jsonc`, `item_tags/`, `items/`, `characters/`, `quests/`, `hud_items/`, `furniture/`, `scene/`, `sounds/`, `music/`). Item definitions require a globally unique namespaced ID in lowercase snake_case, such as `core:baby_carrot`; the ID is distinct from the display name. Character interactions reference quest manifests by their namespaced `id`; each definition lives in `quests/<slug>/<slug>.quest.jsonc`. A quest may define `custom_interactions`; referenced quests extend the interacting character's available triggered interactions. `hud.jsonc` decides which `hud_items/` appear in the HUD. `furniture.jsonc` is placement-only: it maps each furniture id to its position and size. Each furniture definition lives in `furniture/<id>/<id>.furniture.jsonc`. Static architectural textures are indexed by `scene.jsonc`; their sprite and z-layer metadata live in `scene/<id>/<id>.scene-layer.jsonc`. `introductory_overlays.jsonc` defines an ordered, nonempty `categories` list with unique IDs, titles and descriptions. Each overlay entry's `kind` references a category ID and specifies its tooltip content, position, and optional furniture, world, shutter or HUD targets. `audio.jsonc` maps semantic sound and music IDs to audio files and volume. `runtime_format` declares the format consumed by the game. Short sounds should ideally use WAV containing mono, 16-bit PCM at 44.1 kHz, with leading silence trimmed, so web playback does not need to decode compressed audio during an interaction. Inventory identity and gameplay transactions remain owned by the game. The game vendors this repository as a git submodule at `assets/core_addon` and embeds its files at build time. Its workflows initialize submodules recursively so the game and the GDD can use the same pinned core content and schemas.

Introductory tooltip positions use a 1280x720 reference viewport. They scale with the window and are clamped to its edges; debug position tracking reports coordinates in the same reference space.

A character may declare `startup_visit` to arrive without a bell at game startup. Set `text` to the waiting dialogue, `until` to `shutters_opening`, and optionally `sound` to an object with an `id` from `audio.jsonc` and `pause_ms` between completed plays. The character's normal interaction must contain at least one line. Only one startup visitor may be present in the registry at startup.
