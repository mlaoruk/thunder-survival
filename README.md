# Thunder Survival

![Python](https://img.shields.io/badge/Python-3.10+-3776AB?logo=python&logoColor=white)
![Pygame](https://img.shields.io/badge/Pygame-2.x-00C853?logo=python&logoColor=white)
![Status](https://img.shields.io/badge/Status-Archived-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)

> **Note:** This is an archived portfolio project built from scratch over a single weekend in June 2025 as a collaborative passion project, preserved in its original state.

## Overview

**Thunder Survival** is a 2D wave-based arcade zombie shooter built with Python and Pygame. Playing as Pikachu in an 800×600 side-scrolling arena, you defend the left perimeter across four escalating 20-second zombie waves, collect power-ups by shooting floating supply crates, and defeat the Wave 5 Boss to win.

## Screenshots

| Main Menu | Wave Gameplay |
| :---: | :---: |
| ![Main Menu](screenshots/menu.png) | ![Wave Gameplay](screenshots/gameplay.png) |

| Shockwave! | Victory Screen |
| :---: | :---: |
| ![Shockwave](screenshots/shockwave.png) | ![Victory Screen](screenshots/victory.png) |

## Key Features

- **State-Driven 60 FPS Game Loop (`Game`):** Manages `menu`, `info`, and `play` states alongside dedicated Game Over and Victory screens with interactive hoverable buttons (`PLAY`, `INFO`, `QUIT`, `BACK`).
- **Animated Player & Combat (`Pikachu`, `Lightning`):** Supports vertical lane movement, lightning projectile attacks with firing cooldowns, sprite animations (walk, attack, shockwave, death), and a screen-clearing **Shockwave** special ability (disabled during the Boss Wave).
- **Escalating 5-Wave Spawner & Boss Fight (`Enemy`):** Progresses through four timed 20-second waves introducing 8 animated zombie variants (`Base`, `Dreads`, `DressGirl`, `Girl`, `PinkHair`, `PurplePants`, `SilverGirl`, `SilverHair`) with distinct speeds, health, and damage values, culminating in a 75-HP Wave 5 Boss.
- **Supply Crate Power-Ups (`PowerUp`):** Periodically spawns drifting crates that trigger one of four effects when shot: Health (`+1` HP), Shockwave charge, multi-shot (`triple_shot`), or reload reduction.
- **Multi-Channel Audio & Persistent High Scores:** Uses `pygame.mixer` with dedicated audio channels for menu music, wave ambience, boss themes, and combat sound effects, plus local high-score persistence saved in `high_score.txt`.

## Controls

| Key | Action |
| :--- | :--- |
| **Up / Down Arrows** | Move Pikachu up and down |
| **Space** | Fire lightning attack |
| **A** | Trigger Shockwave (clears enemies; disabled on Wave 5) |
| **Escape** | Return to main menu |
| **S** | Debug / Cheat: Skip current wave |

## Tech Stack & Architecture

- **Language:** Python 3.10+
- **Library:** Pygame (`pygame` or `pygame-ce`)
- **Standard Library:** `os`, `random`

```text
thunder-survival/
├── main.py                  # Core game loop, states, audio, and entity classes (Pikachu, Lightning, Enemy, PowerUp, Game)
├── button.py                # Reusable interactive UI button class (imported by main.py)
├── font.ttf                 # Press Start 2P retro pixel font (SIL OFL 1.1)
├── high_score.txt           # Local plain-text high score storage
├── Images/                  # Game sprites and screen backgrounds
│   ├── Backgrounds/         # Menu, Controls, Wave, GameOver, Victory backgrounds
│   ├── Crates/              # Heal, Reload, Triple, and Shockwave crate sprites
│   ├── Pikachu/             # Player walk, attack, damage, death, and lightning sprites
│   ├── Shockwave/           # 4-frame expanding shockwave animation
│   └── Zombies/             # Animation frames for 8 zombie variants + Wave 5 Boss
└── Sounds/                  # Menu/wave/boss/victory music (.mp3/.ogg) and combat SFX (.ogg)
```

## How to Run Locally

1. Clone the repository:
   ```bash
   git clone https://github.com/mlaoruk/thunder-survival.git
   cd thunder-survival
   ```

2. Install Pygame (or `pygame-ce`):
   ```bash
   pip install pygame
   ```

3. Run the game:
   ```bash
   python main.py
   ```

## Credits

- **Authors:** Mark Lou & Jayden Li
- **UI Button Class:** Adapted from [baraltech/Menu-System-PyGame](https://github.com/baraltech/Menu-System-PyGame/blob/main/button.py)
- **Font:** *Press Start 2P* by Cody "CodeMan38" Boisclair, licensed under the [SIL Open Font License 1.1](http://scripts.sil.org/OFL)
