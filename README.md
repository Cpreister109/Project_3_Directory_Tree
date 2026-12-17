# Project 3 — Directory Tree: Search and Folder Sizes

Builds a directory tree from a list of `(path, size)` pairs, then searches it (DFS and a hash index), keeps folder sizes up to date, and finds the k largest files with a hand-written min-heap.

`starter.py` is the official version of our code. The Colab notebook has copies of the finished tasks, but if the two ever differ, go by `starter.py`.

## Requirements
Python 3.9+ and matplotlib (only needed for the experiment plot):
```
pip install matplotlib
```

## Files
| File | What it is |
|---|---|
| `starter.py` | Our code for every task. |
| `test_tasks_1_4.py` | Our own edge-case tests for Tasks 1 and 4. |
| `test_tasks_2_3.py` | Our own edge-case tests for Tasks 2 and 3. |
| `p3_env.py` | Provided environment: `Node`, `full_path`, `get_node`, input reader, generators, checkers, timing and plotting. |
| `run_checks.py` | Provided checkers (handout example + random tests against brute force). |
| `run_example.py` | Full report for one input file. |
| `run_experiment.py` | Doubling experiment; writes `results/experiment.csv` and `results/experiment.png`. |
| `data/` | `example.txt` (handout example), `random_200.txt`. |
| `Project_3_Directory_Tree_Colab.ipynb` | Notebook version for Google Colab. |

## Status
| Task | Functions | Status |
|---|---|---|
| 1. Build and print the tree | `build_tree`, `print_tree` | done |
| 2. Find a file: DFS and hash index | `find_dfs`, `build_index`, `find_indexed` | done |
| 3. Folder sizes and updates | `compute_sizes`, `add_file`, `delete_file` | done |
| 4. k largest files with a min-heap | `MinHeap`, `largest_files` | done |
| 5. Experiment | `run_experiment.py` | ready to run |

## How to run
```
python run_checks.py                          # provided checkers
python test_tasks_1_4.py                      # our edge-case tests, Tasks 1 and 4
python test_tasks_2_3.py                      # our edge-case tests, Tasks 2 and 3
python run_example.py                         # report for data/example.txt
python run_example.py data/random_200.txt     # report for another input
```

on Windows add `-X utf8` (for example `python -X utf8 run_checks.py`) otherwise the terminal cannot print the ✅/❌ marks and the script crashes.

`test_tasks_1_4.py` covers `k = 0`, `k` larger than the number of files, a file directly in `Root`, duplicate sizes, a subfolder as the start, and popping an empty heap.

`test_tasks_2_3.py` covers repeated file names, a missing name, a folder name, a deeper tree (depth 20), adding into new folders, deleting the last file with a name, replacing an existing file, and invalid adds and deletes.

## Reproducing the experiment tables
```
python run_experiment.py
```
- Sizes: 62,500 to 1,000,000 files, doubling each time (`SIZES`).
- Each size uses a generated file system with a fixed seed (`seed=n`), so the inputs are the same on every run.
- Every number is the average time per operation over 3 runs (`RUNS`). Searches repeat the same queries 3 times. Updates change the tree, so each of the 3 runs uses its own batch of random adds and deletes.
- The table prints to the terminal, and the results are saved to `results/experiment.csv` and `results/experiment.png`.
- The largest size needs about 1 GB of memory.
- `KIT_QUICK=1 python run_experiment.py` runs a small version as a quick check.

In Colab: upload the notebook (File -> Upload notebook) and run it from the top.

## Rules followed
no `heapq`, and no sorting all files to find the largest ones. The tree operations and the min-heap are our own code. Python's `dict` is the hash table for the index. `sorted()` is used only to put a search's results in order (the checkers expect sorted paths) and to print the tree, never to do the search, the size updates, or the top-k selection.
