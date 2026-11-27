# 🐍 Python Snake Game

[![Python](https://img.shields.io/badge/Python-3-blue.svg)](https://www.python.org/)
[![Library](https://img.shields.io/badge/Graphics-Turtle-green.svg)](https://docs.python.org/3/library/turtle.html)

A classic Snake game developed in Python using the built-in Turtle graphics library.

The game features real-time keyboard movement, randomized food placement, dynamic snake growth, score tracking, and collision detection. It is designed as a beginner-friendly project to demonstrate object-oriented programming, event handling, and interactive game development.

## 📑 Table of Contents

- [Project Overview](#-project-overview)
- [Gameplay](#-gameplay)
- [Key Features](#-key-features)
- [Technology Stack](#-technology-stack)
- [Project Structure](#-project-structure)
- [Quick Start](#-quick-start)
- [Controls](#-controls)
- [How It Works](#-how-it-works)
- [Future Enhancements](#-future-enhancements)

## 📖 Project Overview

This project recreates the traditional Snake arcade experience with Python.

The player controls a continuously moving snake and collects yellow food displayed across the game area. Every successful collection increases the score and adds a new segment to the snake. The game ends when the snake collides with a boundary or with its own body.

The project demonstrates:

- Object-oriented Python programming
- Keyboard event handling
- Real-time game loops
- Coordinate-based movement
- Collision detection
- Interactive graphics with Turtle

## 🎮 Gameplay

Control the snake to collect as much food as possible while avoiding collisions.

- Move using the arrow keys.
- Eating yellow food increases the score.
- Each food item adds one segment to the snake.
- Hitting a wall ends the game.
- Hitting the snake's own body ends the game.
- The snake cannot reverse directly into itself.

## ⚡ Key Features

- Real-time arrow-key movement
- Randomly generated food positions
- Automatic snake growth
- Live score display
- Boundary collision detection
- Self-collision detection
- Direction reversal prevention
- Simple black-and-white arcade interface
- No third-party dependencies

## ⚙️ Technology Stack

| Component | Technology |
|---|---|
| Programming Language | Python 3 |
| Graphics Library | Turtle |
| Randomization | Python `random` module |
| Timing | Python `time` module |
| Game Architecture | Object-oriented programming |

## 📁 Project Structure

```text
snake-game/
│
├── main.py              # Initializes and runs the game loop
├── snake.py             # Creates and controls the snake
├── food.py              # Generates and positions the food
├── score_board.py       # Displays score and game-over messages
└── README.md
```

## 🚀 Quick Start

### Prerequisites

- Python 3 installed
- A system that supports Python Turtle graphics

No external packages are required.

### 1. Navigate to the Project

```bash
cd "snake game"
```

### 2. Run the Game

```bash
python main.py
```

On Windows, if `python` is unavailable, run:

```bash
py main.py
```

### 3. Close the Game

Click on the game window after the game ends to close it.

## 📝 Controls

| Key | Action |
|---|---|
| `Up Arrow` | Move upward |
| `Down Arrow` | Move downward |
| `Left Arrow` | Move left |
| `Right Arrow` | Move right |

## 🏗️ How It Works

### Game Loop

`main.py` initializes the Turtle screen, creates the game objects, listens for keyboard input, and continuously updates the game state.

### Snake

`snake.py` creates the initial snake segments and moves them by updating each segment to the position of the preceding segment.

### Food

`food.py` defines the yellow circular food item and places it at a random coordinate after the snake collects it.

### Scoreboard

`score_board.py` displays the player's score at the top of the screen and shows a game-over message after a collision.

### Collision Handling

The game monitors:

- Contact between the snake head and the food
- Movement outside the 600 × 600 play area
- Contact between the snake head and any following segment

## 🚀 Future Enhancements

- Difficulty levels and adjustable speed
- High-score persistence
- Sound effects
- Pause and restart controls
- Start and game-over menus
- Mobile or cross-platform GUI support
- Improved graphical interface
