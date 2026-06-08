# Snake-Water-Gun Game 🐍 💧 🔫

A simple command-line implementation of the classic **Snake-Water-Gun** game (a variation of Rock-Paper-Scissors) written in Python. 

---

## 🎮 How the Game Works

The game is played between the **User** and the **Computer**. Each player chooses one of three moves, and the winner is determined based on the following rules:

| Move 1 | Move 2 | Outcome |
| :--- | :--- | :--- |
| **Snake** (0) | **Water** (1) | 🐍 Snake drinks the Water -> **Snake Wins** |
| **Water** (1) | **Gun** (2) | 💧 Water douses/rusts the Gun -> **Water Wins** |
| **Gun** (2) | **Snake** (0) | 🔫 Gun shoots the Snake -> **Gun Wins** |

*If both players choose the same move, the game ends in a **Draw**.*

---

## 🚀 Features

* **Randomized AI:** The computer makes unpredictable moves using Python's `random` module.
* **Input Validation:** The script catches invalid inputs (any choice outside of `0`, `1`, or `2`) and alerts the user gracefully.
* **Dynamic Response:** Displays exactly what both you and the computer selected before announcing the result.

---

## 🛠️ Prerequisites

To run this game, you only need **Python 3.x** installed on your system. No external libraries or dependencies are required.

---

## 🏃 How to Run

1. **Clone the repository** (or download the script file):
   ```bash
   git clone [https://github.com/Shrestha-codes/snake-water-gun.git](https://github.com/Shrestha-codes/snake-water-gun.git)
   cd snake-water-gun
