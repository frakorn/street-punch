# CLAUDE.md

Notes for Claude Code (and humans) working on **Street Punches**, a browser fighting game.

## Ground rules

- **No build step, no frameworks, no npm.** The game is plain HTML + CSS + vanilla JavaScript in `index.html`, plus PNGs in `assets/`. Keep it that way unless the user explicitly asks otherwise.
- All player-facing text is in **English**.
- All characters must stay **original**. Never add sprites, names, logos or music from existing games (no Street Fighter characters or assets).
- Pixel art must stay crisp: draw to the low-res canvas with `imageSmoothingEnabled = false` and integer coordinates.
- Run locally with `python3 -m http.server 8000`, not `file://` (canvas `getImageData` is blocked on `file://`, which breaks the mirror-match costume).

## How the code is organised (`index.html`)

The `<script>` at the bottom is one block scope, split into sections marked `/* ---------- name ---------- */`:

| Section | What it does |
|---|---|
| constants | World and screen constants (see below) and canvas setup |
| 5x7 pixel font | `FONT` glyph table and `ptxt()` for HUD text with gradient + outline |
| fighters | `CH[]`: name, stats (`spd`, `jmp`, `pow`, `def`), special move. `SPEC[]`: spectator positions |
| invisible skeleton | `PS` poses, `res()`, `lerpP()`, `jnt()`. Not drawn: it only gives hit positions (fist `fh`, foot `ff`, shoulder `so`) |
| images | `META` (frame rects + anchors, generated), `loadImg()`, `variants()` (hit-flash and alternate-costume atlases), `blit()` |
| audio | Tiny Web Audio synth: `snd('hit' / 'heavy' / 'block' / …)` |
| game state | `G` (phase, round, timer, fighters, projectiles, particles…), `MV` move table, `mkMove()`, `mkF()` |
| input | Keyboard maps `M1`/`M2`, touch state `TCH`, `readIn()` |
| CPU | `aiThink()` picks an action, `aiIn()` turns it into inputs. Difficulty in `DIFF` |
| fighter logic | `upd()` state machine per fighter, `special()`, `fire()`, quarter-circle detection `qcf()` |
| hits | `hurt()` hurtbox, `hitTest()`, `land()` (block / armor / damage / knockdown), `ko()`, `timeUp()`, `push()`, `projs()` |
| main loop | `tick()` runs at a fixed 60 Hz: input → update → hits → phases (`menu`, `intro`, `fight`, `ko`, `over`) |
| rendering | `frameOf()` maps fighter state to a sprite frame, `render()` draws layers, `hud()` draws the HUD |
| menus | HTML overlays (`#menu`, `#sel`, `#pause`, `#end`), character select portraits, event wiring, touch pad |

### Coordinates

- World units: stage width `WW = 1200`, ground `GR = 470`.
- Screen: `LW×LH = 384×216` low-res canvas, scaled up to the visible canvas with nearest-neighbour.
- `S = 0.6` world→screen scale, `VIEW = LW/S` world units visible; the camera `G.cam` follows the midpoint of the fighters.
- `CAMY` is the world Y at the top of the screen. `WX()` / `WY()` convert world → screen.
- Background layers: `far.png` scrolls at half speed (offset `FARY`), `near.png` at full speed (cropped by `NEAROFF`). Spectators stand at world Y `SPY`.

### Moves and frame data

`MV` holds every move: `s` startup, `a` active, `r` recovery frames, `d` damage, `hs`/`bs` hitstun/blockstun, `kb` knockback, `eff` hit point (`fh`, `ff`, `so`), `h` height (`mid`/`low`/`high`), `kd` knockdown. Specials: `proj` (Brasa), `dash` (Volta), `charge` (Toro, with `armor`). Supers are built in `mkMove(…, sup)`.

### Sprite frames

Each fighter atlas has these frame names, which `frameOf()` uses:

`idle1 idle2 walk1 walk2 crouch jump pW p kW k cp ck jp jk hit block cblock spW sp fall down win` (+ `sp2`, `win2` for Toro).

`META[id][frame] = [x, y, w, h, anchorX, anchorY]` in atlas pixels; the anchor is the point on the ground between the feet. Fighters face right in the atlas; `blit()` mirrors them.

## Asset pipeline

- Sources: `art/source/*.jpg`, AI-generated sheets on flat magenta `#FF00FF` (prompts in `docs/PROMPTS.md`).
- `python3 tools/process_assets.py` keys out the magenta, crops each grid cell, scales fighters to their in-game height (`178 * sc * S` px), adds an outline, packs atlases into `assets/`, and **rewrites the `const META=…;` line in `index.html`**. Never edit that line by hand.
- Sheet layout and pose order are defined in `CHARS` inside the script. If a new sheet has a different order, change `CHARS`, not the game code.
- Dependencies: `numpy`, `pillow`, `scipy` (`tools/requirements.txt`).

## Checking changes

There are no automated tests. After a change:

1. Serve the folder and open it in a browser; the console must stay free of errors.
2. Play a 1P match against each fighter: walk, jump, punch, kick, sweep, block, special, super, KO, time over.
3. Try a 2P mirror match (same fighter twice) to check the alternate costume.
4. Check a narrow mobile viewport: the touch pad appears and menus scroll.
