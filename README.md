# 🐍 Snake Game — Realistic Edition

A polished Snake game built with **Python + Pygame**, designed as a beginner-friendly portfolio project.

## ✨ Features

- Realistic-looking snake with layered body shading, highlights, eyes, and tongue
- Apple-style food with stem and leaf
- Score and best score
- 6 difficulty levels
- Snake color changes as difficulty increases
- Speed increases with difficulty
- WASD and Arrow Key controls
- Pause / restart / quit controls
- Wall and self-collision
- Clean project structure

## 🎮 Controls

| Key | Action |
|---|---|
| `W` / `↑` | Move up |
| `S` / `↓` | Move down |
| `A` / `←` | Move left |
| `D` / `→` | Move right |
| `P` | Pause |
| `R` | Restart after game over |
| `ESC` | Quit |

## 🚀 Installation

Python **3.13** is recommended for this project.

```bash
py -3.13 -m pip install pygame
```

## ▶️ Run

```bash
py -3.13 snake.py
```

Or run `snake.py` from VS Code after selecting your Python 3.13 interpreter.

## 🌈 Difficulty System

The game becomes harder every 5 points:

| Score | Level | Snake |
|---:|---:|---|
| 0–4 | 1 | Green |
| 5–9 | 2 | Teal |
| 10–14 | 3 | Blue |
| 15–19 | 4 | Purple |
| 20–24 | 5 | Orange |
| 25+ | 6 | Red |

## 📁 Project Structure

```text
snake-quest/
├── snake.py
├── requirements.txt
├── README.md
├── .gitignore
└── assets/
    └── screenshot.png
```

## 🧠 What You Learn

This project demonstrates:

- Variables and data types
- Functions
- Lists and tuples
- Loops and conditions
- Collision detection
- Event handling
- Game loops
- Object positioning
- Difficulty scaling
- Pygame graphics

## 📌 Future Ideas

- Sound effects and music
- Power-ups
- Coins and skins
- Persistent high score
- Main menu
- Achievements
- Leaderboard
- Mobile controls

## 📄 License

MIT License.
