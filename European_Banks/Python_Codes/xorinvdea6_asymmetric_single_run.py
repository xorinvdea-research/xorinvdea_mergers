from pyomo.environ import *
from pyomo.opt import SolverFactory
import pandas as pd

# ============================================================
# LOAD DATA
# ============================================================
df = pd.read_csv("eba_banks_final.csv")

x1_vals = df["x1"].tolist()
x2_vals = df["x2"].tolist()
x3_vals = df["x3"].tolist()
y1_vals = df["y1"].tolist()
y2_vals = df["y2"].tolist()

# ============================================================
# MERGING DMUs (Scenario 1: least efficient banks)
# ============================================================
k = 102
l = 32

# ============================================================
# EFFICIENT DMUs (XOR-DEA results)
# ============================================================
EFF = [8,10,12,15,25,27,30,33,36,37,39,
       41,42,44,45,46,48,49,
       55,71,76,78,80,85,
       92,96,98,99,100,106]

# ============================================================
# XOR GROUPS (40)
# ============================================================
XOR = {

# ============================
# x1 — 8 dispersed groups
# ============================
(0,  "x1"):  (x1_vals[0],  0.90*x1_vals[0], 1.05*x1_vals[0]),
(14, "x1"): (x1_vals[14], 0.88*x1_vals[14], 1.12*x1_vals[14]),
(27, "x1"): (x1_vals[27], 0.92*x1_vals[27], 1.08*x1_vals[27]),
(40, "x1"): (x1_vals[40], 0.93*x1_vals[40], 1.07*x1_vals[40], 1.15*x1_vals[40]),
(53, "x1"): (x1_vals[53], 0.90*x1_vals[53], 1.10*x1_vals[53]),
(66, "x1"): (x1_vals[66], 0.89*x1_vals[66], 1.05*x1_vals[66]),
(79, "x1"): (x1_vals[79], 0.90*x1_vals[79], 1.06*x1_vals[79], 1.12*x1_vals[79]),
(92, "x1"): (x1_vals[92], 0.91*x1_vals[92], 1.09*x1_vals[92]),

# ============================
# x2 — 8 dispersed groups
# ============================
(5,  "x2"): (x2_vals[5],  0.88*x2_vals[5],  1.12*x2_vals[5]),
(18, "x2"): (x2_vals[18], 0.92*x2_vals[18], 1.07*x2_vals[18]),
(31, "x2"): (x2_vals[31], 0.85*x2_vals[31], 1.10*x2_vals[31], 1.15*x2_vals[31]),
(44, "x2"): (x2_vals[44], 0.90*x2_vals[44], 1.05*x2_vals[44]),
(57, "x2"): (x2_vals[57], 0.89*x2_vals[57], 1.08*x2_vals[57]),
(70, "x2"): (x2_vals[70], 0.87*x2_vals[70], 1.07*x2_vals[70], 1.12*x2_vals[70]),
(83, "x2"): (x2_vals[83], 0.91*x2_vals[83], 1.06*x2_vals[83]),
(96, "x2"): (x2_vals[96], 0.92*x2_vals[96], 1.10*x2_vals[96]),

# ============================
# x3 — 8 dispersed groups
# ============================
(8,  "x3"): (x3_vals[8],  0.90*x3_vals[8],  1.05*x3_vals[8]),
(21, "x3"): (x3_vals[21], 0.92*x3_vals[21], 1.10*x3_vals[21], 1.15*x3_vals[21]),
(34, "x3"): (x3_vals[34], 0.88*x3_vals[34], 1.12*x3_vals[34]),
(47, "x3"): (x3_vals[47], 0.93*x3_vals[47], 1.08*x3_vals[47]),
(60, "x3"): (x3_vals[60], 0.89*x3_vals[60], 1.07*x3_vals[60], 1.13*x3_vals[60]),
(73, "x3"): (x3_vals[73], 0.90*x3_vals[73], 1.05*x3_vals[73]),
(86, "x3"): (x3_vals[86], 0.91*x3_vals[86], 1.06*x3_vals[86]),
(99, "x3"): (x3_vals[99], 0.92*x3_vals[99], 1.11*x3_vals[99], 1.15*x3_vals[99]),

# ============================
# y1 — 8 dispersed groups
# ============================
(10,  "y1"): (y1_vals[10], 0.93*y1_vals[10], 1.05*y1_vals[10]),
(23,  "y1"): (y1_vals[23], 0.90*y1_vals[23], 1.10*y1_vals[23]),
(36,  "y1"): (y1_vals[36], 0.92*y1_vals[36], 1.06*y1_vals[36], 1.12*y1_vals[36]),
(49,  "y1"): (y1_vals[49], 0.87*y1_vals[49], 1.08*y1_vals[49]),
(62,  "y1"): (y1_vals[62], 0.89*y1_vals[62], 1.05*y1_vals[62]),
(75,  "y1"): (y1_vals[75], 0.91*y1_vals[75], 1.10*y1_vals[75], 1.15*y1_vals[75]),
(88,  "y1"): (y1_vals[88], 0.92*y1_vals[88], 1.07*y1_vals[88]),
(101, "y1"): (y1_vals[101], 0.93*y1_vals[101], 1.05*y1_vals[101]),

# ============================
# y2 — 8 dispersed groups
# ============================
(12,  "y2"): (y2_vals[12], 0.88*y2_vals[12], 1.10*y2_vals[12]),
(25,  "y2"): (y2_vals[25], 0.90*y2_vals[25], 1.06*y2_vals[25], 1.12*y2_vals[25]),
(38,  "y2"): (y2_vals[38], 0.92*y2_vals[38], 1.07*y2_vals[38]),
(51,  "y2"): (y2_vals[51], 0.87*y2_vals[51], 1.14*y2_vals[51]),
(64,  "y2"): (y2_vals[64], 0.89*y2_vals[64], 1.05*y2_vals[64]),
(77,  "y2"): (y2_vals[77], 0.93*y2_vals[77], 1.08*y2_vals[77], 1.12*y2_vals[77]),
(90,  "y2"): (y2_vals[90], 0.91*y2_vals[90], 1.06*y2_vals[90]),
(103, "y2"): (y2_vals[103], 0.90*y2_vals[103], 1.07*y2_vals[103]),
}

# ============================================================
# MODEL
# ============================================================
model = ConcreteModel()
model.BANKS = Set(initialize=EFF)

model.AIDX = RangeSet(1,6)
model.a = Var(model.AIDX, domain=NonNegativeReals)
model.dp = Var(model.AIDX, bounds=(0,None))
model.dn = Var(model.AIDX, bounds=(0,None))
model.gamma = Var(bounds=(0,None))
model.lbda = Var(model.BANKS, bounds=(0,None))
model.b = Var(RangeSet(1,800), within=Binary)

# ============================================================
# ZERO-OUT
# ============================================================
def z(m,j,v):
    return 0.0 if (j,v) in XOR else eval(v+"_vals")[j]

model.x1 = Param(model.BANKS, initialize=lambda m,j: z(m,j,"x1"))
model.x2 = Param(model.BANKS, initialize=lambda m,j: z(m,j,"x2"))
model.x3 = Param(model.BANKS, initialize=lambda m,j: z(m,j,"x3"))
model.y1 = Param(model.BANKS, initialize=lambda m,j: z(m,j,"y1"))
model.y2 = Param(model.BANKS, initialize=lambda m,j: z(m,j,"y2"))

# ============================================================
# CORRECTED XOR EXPRESSIONS — ONLY FOR EFFICIENT DMUs
# ============================================================
XOR_EXPR = {}
bptr = 1

for (bank, var), vals in XOR.items():

    if bank not in EFF:
        bptr += len(vals)
        continue

    name = f"{var}_{bank}"
    setattr(model, name, Expression())

    expr = 0
    idxs = []

    for v in vals:
        expr += v * model.b[bptr]
        idxs.append(bptr)
        bptr += 1

    getattr(model, name).set_value(expr)
    XOR_EXPR[(bank, var)] = getattr(model, name)

    setattr(model, f"Cxor_{bank}_{var}",
            Constraint(expr=sum(model.b[i] for i in idxs) == 1))

# ============================================================
# CORRECTED vv()
# ============================================================
def vv(m, j, var):

    if (j, var) in XOR_EXPR:
        return XOR_EXPR[(j,var)]

    if j in m.BANKS:
        return getattr(m, var)[j]

    return eval(var + "_vals")[j]

# ============================================================
# TECHNOLOGY CONSTRAINTS (XOR-InvDEA)
# ============================================================
model.C_x1 = Constraint(expr =
    sum(model.lbda[j]*vv(model,j,"x1") for j in model.BANKS)
    <= model.a[1] + model.a[2]
)

model.C_x2 = Constraint(expr =
    sum(model.lbda[j]*vv(model,j,"x2") for j in model.BANKS)
    <= model.a[3] + model.a[4]
)

model.C_x3 = Constraint(expr =
    sum(model.lbda[j]*vv(model,j,"x3") for j in model.BANKS)
    <= model.a[5] + model.a[6]
)

model.C_y1 = Constraint(expr =
    sum(model.lbda[j]*vv(model,j,"y1") for j in model.BANKS)
    >= y1_vals[k] + y1_vals[l]
)

model.C_y2 = Constraint(expr =
    sum(model.lbda[j]*vv(model,j,"y2") for j in model.BANKS)
    >= y2_vals[k] + y2_vals[l]
)

model.C_vrs = Constraint(expr=sum(model.lbda[j] for j in model.BANKS) == 1)

# ============================================================
# GOALS (Scenario 1)
# ============================================================
G = {
    1: 0.40 * (vv(model, k, "x1")),   # Bank 20 x1
    2: 0.30 * (vv(model, l, "x1")),   # Bank 38 x1

    3: 0.30 * (vv(model, k, "x2")),   # Bank 20 x2
    4: 0.45 * (vv(model, l, "x2")),   # Bank 38 x2

    5: 0.10 * (vv(model, k, "x3")),   # Bank 20 x3
    6: 0.20 * (vv(model, l, "x3")),   # Bank 38 x3
}

model.GC = ConstraintList()
for i in model.AIDX:
    model.GC.add(model.a[i] + model.dn[i] - model.dp[i] == G[i])

# ============================================================
# CHEBYSHEV
# ============================================================
weights = {
    1:2/6, 2:2/6, 3:0.75/6,
    4:0.75/6, 5:0.25/6, 6:0.25/6
}

model.CC = ConstraintList()
for i in model.AIDX:
    model.CC.add(model.gamma >= weights[i]*model.dp[i])

# ============================================================
# PREFERENCES (ONLY XOR-enabled efficient DMUs)
# ============================================================
PREF_DMUs = [
    27, 92,
    44, 96,
    8, 60, 99,
    10, 75,
    25, 38, 103
]

PREF_VARS = [
    "x1","x1",
    "x2","x2",
    "x3","x3","x3",
    "y1","y1",
    "y2","y2","y2"
]

DELTA = [0.5, 0.3, 0.2, 0.8, 0.2, 0.4, 0.2, 1, 0.9]

model.sigp = Var(RangeSet(1,6), bounds=(0,None))
model.sigm = Var(RangeSet(1,6), bounds=(0,None))

model.PREFC = ConstraintList()

for i in range(6):
    bnk = PREF_DMUs[i]
    var = PREF_VARS[i]
    delt= DELTA[i]

    vals = XOR[(bnk,var)]
    minv = min(vals)
    maxv = max(vals)
    psi  = 1.0/(maxv-minv)
    expr = vv(model,bnk,var)

    model.PREFC.add(
        psi*(expr - minv)
        + model.sigp[i+1]
        - model.sigm[i+1]
        == delt
    )

# ============================================================
# BOUNDS ON a[i]
# ============================================================
model.C_a1_ub = Constraint(expr=model.a[1] <= vv(model,k,"x1"))
model.C_a2_ub = Constraint(expr=model.a[2] <= vv(model,l,"x1"))

model.C_a3_ub = Constraint(expr=model.a[3] <= vv(model,k,"x2"))
model.C_a4_ub = Constraint(expr=model.a[4] <= vv(model,l,"x2"))

model.C_a5_ub = Constraint(expr=model.a[5] <= vv(model,k,"x3"))
model.C_a6_ub = Constraint(expr=model.a[6] <= vv(model,l,"x3"))

for i in range(1,7):
    setattr(model, f"C_a{i}_lb", Constraint(expr=model.a[i] >= 0))

# ============================================================
# OBJECTIVE
# ===========================================================
h = 1
phi = 1

model.obj = Objective(
    expr = h*sum(weights[i]*model.dp[i] for i in model.AIDX)
         + (1-h)*model.gamma
         + phi*(sum(model.sigp[i+1] + model.sigm[i+1] for i in range(6))),
    sense=minimize
)

# ============================================================
# SOLVER
# ============================================================
solver = SolverFactory("mindtpy")
solver.solve(model, mip_solver="cbc", nlp_solver="ipopt")

print("\n===== FINAL XOR-EGP-InvDEA TARGETS (Banks 20 & 38) =====")
for i in model.AIDX:
    print(f"a[{i}] =", value(model.a[i]))

print("\nObjective =", value(model.obj))
