European banking application | Original Python source
Cell indices below start at zero. All Python files preserve the original source, including print labels and comments. No saved output or notebook installation commands are included.

Run from the directory containing eba_banks_final.csv. The original scripts require their Python packages and solvers, including Pyomo, MindtPy, CBC and IPOPT for the balanced merger. Inspect the imports and solver calls before running. Source extraction and syntax were checked. A native notebook rerun was not performed for this export.

xorinvdea6(4).ipynb
* xorinvdea6_dea.py -- cell 3, initial DEA analysis. Later models use a hard-coded peer list.
* xorinvdea6_tables11_13.py -- cells 14 and 15 concatenated directly. Table 11 parameters and the saved sweep underlying Tables 12 and 13. The model uses indices 20 and 38 (banks 21 and 39), despite the fixed print label. Twelve preference equations are declared, but only the first six enter the objective. Weights are 5,5,3,3,1,1. Merging outputs are fixed. The last two targets at h=1 differ slightly from the manuscript. Saved outputs are not certificates of global optimality.
* xorinvdea6_asymmetric_single_run.py -- cell 12, indices 102 and 32. This is a separate single-run specification with different goals and weights. Its printed bank label is stale. The exact sweeps behind Tables 14-17 could not be identified. To reconstruct them using the balanced specification, work on copies of the balanced script, setting k,l to 102,32 or 9,56 respectively. These are reconstructions and may select different optimal allocations.

xorinvdea8.ipynb
* xorinvdea8_tables18_19.py -- cell 9, MPS and Mediobanca, indices 82 and 98. Contains the goal calibration and sensitivity sweep. This case uses six equal weights and its own preferences.



# Running the European banking experiments

The scripts use `eba_banks_final.csv` from `European_Banks/Data/`. The instructions below use Google Colab with Pyomo/MindtPy, CBC for the mixed-integer subproblems, and IPOPT for the nonlinear subproblems.

## 1. Set up the Colab runtime

Run this cell once per fresh runtime:

```python
%pip install -q pandas numpy pyomo amplpy
!apt-get update -qq && apt-get install -y -qq coinor-cbc

from amplpy import modules
from pyomo.common import Executable
from pyomo.environ import SolverFactory

modules.install("coin")
modules.load()

# Use the Ubuntu CBC executable with Pyomo's CBC interface.
Executable("cbc").set_path("/usr/bin/cbc")

for name in ("cbc", "ipopt"):
    solver = SolverFactory(name)
    if not solver.available(exception_flag=False):
        raise RuntimeError(f"Solver unavailable: {name}")
    print(f"{name}: {solver.executable()}")
```

## 2. Set the working directory

Upload or clone the repository into Colab. If it is under `/content/xorinvdea_mergers`, run:

```python
%cd /content/xorinvdea_mergers/European_Banks/Data
```

Run the scripts from this directory because they read `eba_banks_final.csv` using a relative path. Generated CSVs are saved in the working directory.

## 3. Run the XOR-DEA efficiency analysis

```python
%run ../Python_Codes/xor_dea_europe.py
```

This evaluates all 107 banks and writes `EBA_XOR_DEA_efficiency_scores_rerun.csv`, including the efficiency scores, the \(0.9999\) cutoff flag, the reported termination condition, and solve time.

## 4. Run the hypothetical mergers for Tables 12–17

Use `xor_invdea_balanced_sweep.py` for all three mergers. In the script, set `k, l` to the pair you want to run. Python indices start at zero.

| Merger | `k, l` | Output files |
|---|---|---|
| Balanced, B21 and B39 | `20, 38` | `Table_12_rerun.csv`, `Table_13_rerun.csv` |
| Asymmetric, B103 and B33 | `102, 32` | `Table_14_rerun.csv`, `Table_15_rerun.csv` |
| Moderately efficient, B10 and B57 | `9, 56` | `Table_16_rerun.csv`, `Table_17_rerun.csv` |

After saving the pair, run:

```python
%run ../Python_Codes/xor_invdea_balanced_sweep.py
```

Repeat for each pair. Each sweep runs 21 values of \(h\) from 0 to 1 in steps of 0.05. The script uses the fixed 30-bank reference set from the reported hypothetical merger experiments. It defines 12 preference equations and penalizes the first six preference deviations in the objective.

## 5. Run the MPS–Mediobanca merger for Tables 18–19

```python
%run ../Python_Codes/xor_invdea_mps_mediobanca.py
```

This script calculates the six managerial goals for Table 18 and runs six values of \(h\) for Table 19. It specifies six XOR preferences and penalizes all six. It prints the goals and selected XOR scenarios and writes `mps_mediobanca_h_sensitivity.csv`.

## Data preparation and rerun results

The model scripts can run directly with the supplied `eba_banks_final.csv`. The optional `eba_extraction.py` script reads `tr_oth.csv` and writes `eba_banks_final.csv` and `eba_audit_trail.csv`. Run it in a separate working directory if you want to retain the supplied dataset.

The `Results/` directory contains the archived results. When comparing a rerun, check the termination status and objective alongside the allocations and XOR choices. Different solver versions can return different allocations or scenarios at the same objective. Runtimes depend on the execution environment.
