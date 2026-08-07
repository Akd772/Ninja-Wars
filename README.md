# Office Run

A small Pygame ninja action prototype with movement, attacks, a projectile, and parallax scenery.

## Run locally

1. Install Python 3.12 or later.
2. Install the dependency:

   ```bash
   python -m pip install -r requirements.txt
   ```

3. Run the game from the repository root:

   ```bash
   python src/office_run.py
   ```

## Controls

- Left / Right Arrow: move
- F: attack 1
- G: attack 2
- Space: throw knife

## Project layout

```text
assets/       Game art and animation frames
src/          Runnable game code
  demos/      Small standalone experiments
requirements.txt
```

All asset paths are built from the project location, so the game does not depend on the terminal's current folder.
