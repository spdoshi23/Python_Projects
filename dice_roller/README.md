# Dice Roller Simulator

A lightweight Python command-line script that simulates rolling a standard 6-sided die a user-specified number of times and prints summary statistics for the session.

## Features

- **Custom Roll Count:** Prompts the user for how many times to roll the die.
- **Roll History:** Tracks and displays every roll result in order.
- **Summary Statistics:** Automatically calculates and prints:
  - Total number of rolls
  - Highest roll
  - Lowest roll
  - Total number of sixes rolled

## Requirements

- Python 3.x (uses the built-in `random` module — no external dependencies)

## Setup & Usage

1. **Clone the repository and navigate to the project folder:**
   ```bash
   git clone [https://github.com/spdoshi23/python_projects.git](https://github.com/spdoshi23/python_projects.git)
   cd python_projects/Dice_Roller
   ```
   *(Adjust the folder name if your directory is named differently.)*

2. **Run the script:**
   ```bash
   python dice_roller.py
   ```
   *(Replace `dice_roller.py` with your actual filename if different.)*

## Sample Output

```text
How many times do you want to roll? 5
Roll history: [3, 6, 1, 6, 4]
Total rolls: 5
Highest roll: 6
Lowest roll: 1
Sixes rolled: 2
```

## Notes

- Enter a positive integer (`1` or greater) when prompted, as `0` rolls will raise a `ValueError` when calculating `max()` and `min()`.

## Author

**Shubham Doshi** — [@spdoshi23](https://github.com/spdoshi23)