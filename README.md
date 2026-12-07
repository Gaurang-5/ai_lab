# Artificial Intelligence Lab

Gaurang Bhatia, 1WA24CS117

B.M.S. College of Engineering, Department of Computer Science and Engineering

Course: Artificial Intelligence (23CS5PCAIN)

Lab in-charge: Anusha V

The `experiments/` directory contains twelve runnable Python programs for the ten lab experiments. `outputs/` contains their captured console output.

Run with Python 3; no external packages are required:

```bash
python3 experiments/01_tic_tac_toe.py
python3 experiments/01_tic_tac_toe.py --demo
python3 experiments/05_simulated_annealing.py
python3 tests/verify_experiments.py
```

Run the other programs in the same way. Keep the files together: forward chaining imports the unification module.

| Experiment | Program | Recorded example |
| --- | --- | --- |
| 1 | `01_tic_tac_toe.py`, `01_vacuum_cleaner.py` | Interactive minimax game; vacuum starts at dirty A with clean B |
| 2 | `02_depth_first_search.py`, `02_iterative_deepening.py` | Right, Down; 3 DFS visits and 18 IDDFS visits |
| 3 | `03_a_star.py` | Right, Down, Right; misplaced-tile heuristic |
| 4 | `04_hill_climbing.py` | `[1, 3, 0, 2]`, zero conflicts, 8 steps |
| 5 | `05_simulated_annealing.py` | `[2, 4, 1, 7, 5, 3, 6, 0]`, zero conflicts, 882 steps |
| 6 | `06_propositional_logic.py` | R: true; R implies P: false; Q implies R: true |
| 7 | `07_unification.py` | x = b; y = f(z) |
| 8 | `08_forward_chaining.py` | Criminal(Robert) |
| 9 | `09_resolution.py` | Likes(John, Peanuts), proved by an empty resolvent |
| 10 | `10_alpha_beta.py` | Notebook game tree, root value 10 |

## Report

The report is in `report/`, with notebook scans arranged by experiment. Programs are in `experiments/`, and their outputs are in `outputs/`.
