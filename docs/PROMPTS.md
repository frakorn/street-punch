# Art prompts

The art in `art/source/` was generated with Google Gemini (Nano Banana) using these prompts.

How to use them:

1. For each fighter, generate **sheet 1** in a new chat.
2. In the same chat, generate **sheet 2** and **sheet 3** with the sheet 1 image attached, so the character stays identical.
3. Download the original PNG/JPG (not a screenshot) and save it in `art/source/` with the file name shown below.
4. Run `python3 tools/process_assets.py`.

The background is flat magenta (#FF00FF) because no character uses that colour, so it keys out cleanly. Regenerate a sheet if poses are missing or out of order, the character changes between sheets, or text and borders appear. A pose facing left is fine.

## Brasa

### Sheet 1 → `brasa-sheet1.jpg` (new chat)

```text
16-bit pixel art sprite sheet in the style of early-1990s arcade fighting games: detailed hand-pixeled shading, strong muscle definition, realistic proportions, dark 1-pixel outline, limited palette. ORIGINAL character, not based on any existing game character.

Character: Brasa, an athletic, muscular karate fighter in his late 20s. Short messy dark-brown hair, light stubble. Burnt-orange sleeveless karate gi with frayed torn-off shoulders and matching burnt-orange pants, black belt, black cloth wraps on the hands, ember-red flame tattoos on both forearms, barefoot.

Layout: 8 poses in a 4x2 grid, each pose in its own equal-size cell, full body always visible, character always seen from the side facing RIGHT, same size and proportions in every cell, feet on the same baseline in each row.
Poses: 1 fighting stance, 2 fighting stance with slight breathing variation, 3 walking forward step A, 4 walking forward step B, 5 crouching guard, 6 jumping with knees tucked, 7 punch wind-up, 8 straight punch fully extended.

Flat solid magenta background (#FF00FF). No ground shadows, no text, no labels, no borders, no effects. Landscape 16:9.
```

### Sheet 2 → `brasa-sheet2.jpg` (attach sheet 1)

```text
Using the attached image as reference, draw the SAME character with identical design, colors, proportions and pixel art style. New sprite sheet, 8 poses in a 4x2 grid, each in its own equal-size cell, full body visible, side view facing RIGHT, same size as the reference, feet on the same baseline in each row.
Poses: 1 kick wind-up with knee raised, 2 high kick fully extended, 3 crouching punch, 4 low sweep kick close to the ground, 5 jumping punch angled downward, 6 jumping kick angled downward, 7 getting hit with head and torso snapped backward, 8 standing block with forearms raised in front of the face.

Flat solid magenta background (#FF00FF). No ground shadows, no text, no labels, no borders, no effects. Landscape 16:9.
```

### Sheet 3 → `brasa-sheet3.jpg` (attach sheet 1)

```text
Using the attached image as reference, draw the SAME character with identical design, colors, proportions and pixel art style. New sprite sheet, 6 poses in a 3x2 grid, each in its own equal-size cell, full body visible, side view facing RIGHT, same size as the reference, feet on the same baseline in each row.
Poses: 1 crouching block, 2 both hands pulled back to the hip gathering energy, 3 both palms thrust forward releasing energy, 4 knocked down, falling backward in midair, 5 lying on the back on the ground, 6 victory pose.

Flat solid magenta background (#FF00FF). No ground shadows, no text, no labels, no borders, no effects. Landscape 16:9.
```

## Volta

### Sheet 1 → `volta-sheet1.jpg` (new chat)

```text
16-bit pixel art sprite sheet in the style of early-1990s arcade fighting games: detailed hand-pixeled shading, strong muscle definition, realistic proportions, dark 1-pixel outline, limited palette. ORIGINAL character, not based on any existing game character.

Character: Volta, a fast female boxer in her mid 20s, lean and athletic, tanned skin. Spiky platinum-blond hair with a short undercut. Electric-blue tank top, navy boxing shorts over navy leggings, bright yellow boxing gloves, white boxing boots, small lightning-bolt tattoo on the shoulder.

Layout: 8 poses in a 4x2 grid, each pose in its own equal-size cell, full body always visible, character always seen from the side facing RIGHT, same size and proportions in every cell, feet on the same baseline in each row.
Poses: 1 boxing stance, 2 boxing stance with slight bounce variation, 3 walking forward step A, 4 walking forward step B, 5 crouching guard, 6 jumping with knees tucked, 7 punch wind-up, 8 straight punch fully extended.

Flat solid magenta background (#FF00FF). No ground shadows, no text, no labels, no borders, no effects. Landscape 16:9.
```

### Sheet 2 → `volta-sheet2.jpg` (attach sheet 1)

```text
Using the attached image as reference, draw the SAME character with identical design, colors, proportions and pixel art style. New sprite sheet, 8 poses in a 4x2 grid, each in its own equal-size cell, full body visible, side view facing RIGHT, same size as the reference, feet on the same baseline in each row.
Poses: 1 kick wind-up with knee raised, 2 high kick fully extended, 3 crouching punch, 4 low sweep kick close to the ground, 5 jumping punch angled downward, 6 jumping kick angled downward, 7 getting hit with head and torso snapped backward, 8 standing block with gloves raised in front of the face.

Flat solid magenta background (#FF00FF). No ground shadows, no text, no labels, no borders, no effects. Landscape 16:9.
```

### Sheet 3 → `volta-sheet3.jpg` (attach sheet 1)

```text
Using the attached image as reference, draw the SAME character with identical design, colors, proportions and pixel art style. New sprite sheet, 6 poses in a 3x2 grid, each in its own equal-size cell, full body visible, side view facing RIGHT, same size as the reference, feet on the same baseline in each row.
Poses: 1 crouching block, 2 deep crouch ready to lunge, 3 lunging dash punch with the body almost horizontal and small electric sparks around the glove, 4 knocked down, falling backward in midair, 5 lying on the back on the ground, 6 victory pose.

Flat solid magenta background (#FF00FF). No ground shadows, no text, no labels, no borders, no effects. Landscape 16:9.
```

## Toro

### Sheet 1 → `toro-sheet1.jpg` (new chat)

```text
16-bit pixel art sprite sheet in the style of early-1990s arcade fighting games: detailed hand-pixeled shading, strong muscle definition, realistic proportions, dark 1-pixel outline, limited palette. ORIGINAL character, not based on any existing game character.

Character: Toro, a huge, extremely muscular Italian wrestler in his 40s, much bigger and heavier than a normal fighter. Bald head, thick black handlebar mustache, red headband with two short white bull horns attached to it. Green wrestling singlet, white tape on the wrists, dark-brown knee-high wrestling boots, hairy forearms.

Layout: 8 poses in a 4x2 grid, each pose in its own equal-size cell, full body always visible, character always seen from the side facing RIGHT, same size and proportions in every cell, feet on the same baseline in each row.
Poses: 1 wrestling stance, 2 wrestling stance with slight breathing variation, 3 heavy walking forward step A, 4 heavy walking forward step B, 5 crouching guard, 6 jumping with knees tucked, 7 punch wind-up, 8 straight punch fully extended.

Flat solid magenta background (#FF00FF). No ground shadows, no text, no labels, no borders, no effects. Landscape 16:9.
```

### Sheet 2 → `toro-sheet2.jpg` (attach sheet 1)

```text
Using the attached image as reference, draw the SAME character with identical design, colors, proportions and pixel art style. New sprite sheet, 8 poses in a 4x2 grid, each in its own equal-size cell, full body visible, side view facing RIGHT, same size as the reference, feet on the same baseline in each row.
Poses: 1 kick wind-up with knee raised, 2 high kick fully extended, 3 crouching punch, 4 low sweep kick close to the ground, 5 jumping punch angled downward, 6 jumping kick angled downward, 7 getting hit with head and torso snapped backward, 8 standing block with forearms raised in front of the face.

Flat solid magenta background (#FF00FF). No ground shadows, no text, no labels, no borders, no effects. Landscape 16:9.
```

### Sheet 3 → `toro-sheet3.jpg` (attach sheet 1)

```text
Using the attached image as reference, draw the SAME character with identical design, colors, proportions and pixel art style. New sprite sheet, 6 poses in a 3x2 grid, each in its own equal-size cell, full body visible, side view facing RIGHT, same size as the reference, feet on the same baseline in each row.
Poses: 1 crouching block, 2 lowering the head and shoulders like a charging bull, 3 running shoulder charge leaning far forward, 4 knocked down, falling backward in midair, 5 lying on the back on the ground, 6 victory pose flexing both arms.

Flat solid magenta background (#FF00FF). No ground shadows, no text, no labels, no borders, no effects. Landscape 16:9.
```

## Ember Ball → `fireball.jpg`

```text
16-bit pixel art sprite sheet of a fireball projectile for an early-1990s arcade fighting game: 4 animation frames in a single row, each in its own equal-size cell, flying to the RIGHT, swirling orange and yellow flames with a white-hot core and a short flame trail behind it. Flat solid magenta background (#FF00FF), no text, no labels, no borders. Landscape 16:9.
```

## Sky → `sky.jpg`

```text
16-bit pixel art background for an early-1990s arcade fighting game, detailed hand-pixeled style, limited palette. Wide panoramic view of an Italian town skyline at sunset: large setting sun low in the center, purple-to-orange gradient sky with thin streaks of clouds, distant silhouettes of terracotta rooftops, a church dome on the left and a tall medieval bell tower on the right. Distant elements only, nothing in the foreground, no people, no text. Ultra-wide 21:9.
```

## Town square → `square.jpg`

The sky must come out flat magenta: the sky layer shows through it.

```text
16-bit pixel art stage background for an early-1990s arcade fighting game, detailed hand-pixeled shading, limited palette, side view with a slightly elevated camera like classic arcade fighting game stages. An Italian town square at sunset: on the LEFT side a three-storey terracotta building, on the RIGHT side a three-storey ochre-yellow building, both with green wooden shutters, iron balconies with flower pots, weathered plaster with stains and patches of exposed brick, and a ground-floor arcade with arches and small shops with painted signs (bar, bakery, wine shop). Strings of colored pennants and warm light bulbs hang between the two buildings. A red-and-white checkered café table with a striped umbrella in front of the left building, wooden crates of oranges and lemons in front of the right building. The floor is a wide cobblestone pavement seen in perspective, filling the bottom third of the image.
The whole sky area between and above the buildings must be flat solid magenta (#FF00FF). No people, no text overlays, no borders. Ultra-wide 21:9.
```

## Spectators → `spectators.jpg`

Each spectator in two poses: watching and cheering. Order: chef, old man (row 1), young woman, young man (row 2).

```text
16-bit pixel art sprite sheet in the style of early-1990s arcade fighting games, detailed hand-pixeled shading, realistic proportions, dark 1-pixel outline. ORIGINAL characters. Four Italian townspeople watching a fight, each shown in 2 poses side by side: standing and watching, and cheering with arms raised. Row 1: a pizza chef with white jacket, red neckerchief and tall chef hat; an old man with flat cap, brown vest and white mustache. Row 2: a young woman in a red summer dress with long dark hair; a young man in a blue shirt and jeans. Full body, side view, all the same scale, feet on the same baseline in each row. Flat solid magenta background (#FF00FF), no shadows, no text, no borders. Landscape 16:9.
```
