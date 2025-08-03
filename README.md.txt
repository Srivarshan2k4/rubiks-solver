# 🧠 Rubik’s Cube Solver - AeroHack'25 Design Dexterity Challenge

## 🚀 Challenge Overview

This project was built as part of the **AeroHack'25 Design Dexterity Challenge** organized by **Collins Aerospace**. The goal was to design a **3x3 Rubik's Cube solver** in Python, with:

- An algorithm that can **solve any scrambled cube**
- A **GUI interface** to simulate scrambling and solving
- Integration of **step-by-step visualization**

---

## 🧩 Features Implemented

✅ Complete **Layer-by-Layer solving algorithm**  
✅ Fully Functional **GUI using Tkinter**  
✅ Buttons for: **Scramble**, **Auto Solve**, **Next Move**, and **Reset**  
✅ Clean 3D-style cube representation  
✅ Real-time visual updates on each move  
✅ Structured and modular Python code (`cube.py`, `solver.py`, `gui.py`)  

---

## 📸 GUI Preview

> Screenshot examples 
### 🌀 Scrambled Cube
![Scramble] C:\Users\Srijith Krishnakumar\rubiks_solver\screenshots\auto_solve.png.png

### 👉 Step-by-Step Solve
![Next Move]C:\Users\Srijith Krishnakumar\rubiks_solver\screenshots\next_move.png.png

### 🤖 Auto Solve in Action
![Auto Solve]C:\Users\Srijith Krishnakumar\rubiks_solver\screenshots\auto_solve.png.png
### 🔄 Reset to Solved State
![Reset]C:\Users\Srijith Krishnakumar\rubiks_solver\screenshots\reset.png.png
---

## 🔧 How It Works

### 🧠 Solving Strategy

We used the **Beginner Layer-by-Layer Method**:

1. **White Cross**  
2. **White Corners**  
3. **Middle Layer Edges**  
4. **Yellow Cross**  
5. **Yellow Corners**  
6. **Permute Last Layer (PLL)**

Each stage is executed using predefined move sequences, applied through `solver.py`.

---

## 💻 Files & Structure

| File       | Description                          |
|------------|--------------------------------------|
| `cube.py`  | Manages the 3D cube state and moves  |
| `solver.py`| Solves the cube step-by-step         |
| `gui.py`   | Provides GUI interface using Tkinter |
| `README.md`| This documentation file              |
| `PPT`      | AeroHack challenge solution slides   |

---

## ▶️ How to Run

### Step 1: Clone the Project

```bash
git clone https://github.com/yourusername/rubiks-solver-aerohack.git
cd rubiks-solver-aerohack


## Author
Srivarshan K
AeroHack'25 Design Dexterity Challenge
Dept. of AI-DS A