from pyomo.environ import *
from pyomo.opt import SolverFactory
import pandas as pd

# ============================================================
# LOAD DATA
# ============================================================
df = pd.read_csv("eba_banks_final.csv")
N = df.shape[0]         # number of banks
I = 3                   # inputs (x1,x2,x3)
R = 2                   # outputs (y1,y2)

# baseline arrays
x1_vals = df["x1"].tolist()
x2_vals = df["x2"].tolist()
x3_vals = df["x3"].tolist()
y1_vals = df["y1"].tolist()
y2_vals = df["y2"].tolist()

# ============================================================
# 40 XOR GROUPS — EXACTLY AS PROMISED (MANUAL VALUES)
# ============================================================

XOR_GROUPS = {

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
(85, "x3"): (x3_vals[85], 0.91*x3_vals[85], 1.06*x3_vals[85]),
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
(82,  "y2"): (y2_vals[82], 0.93*y2_vals[82], 1.08*y2_vals[82], 1.12*y2_vals[82]),
(90,  "y2"): (y2_vals[90], 0.91*y2_vals[90], 1.06*y2_vals[90]),
(103, "y2"): (y2_vals[103], 0.90*y2_vals[103], 1.07*y2_vals[103]),
}


# ============================================================
# BUILD-AND-SOLVE FOR EACH DMU (EXACTLY LIKE YOUR ORIGINAL)
# ============================================================

def build_and_solve(o):

    model = ConcreteModel()
    model.BANKS = RangeSet(0, N-1)

    # count XOR binaries
    total_b = 0
    GROUP_INDEX = {}
    for key,vals in XOR_GROUPS.items():
        size = len(vals)
        GROUP_INDEX[key] = list(range(total_b+1, total_b+1+size))
        total_b += size

    model.b = Var(RangeSet(1,total_b), within=Binary)
    model.lbda = Var(model.BANKS, bounds=(0,None))
    model.theta = Var(bounds=(0,None))

    # zero-out
    model.x1 = Param(model.BANKS, initialize=lambda m,j: 0.0 if (j,"x1") in XOR_GROUPS else x1_vals[j])
    model.x2 = Param(model.BANKS, initialize=lambda m,j: 0.0 if (j,"x2") in XOR_GROUPS else x2_vals[j])
    model.x3 = Param(model.BANKS, initialize=lambda m,j: 0.0 if (j,"x3") in XOR_GROUPS else x3_vals[j])
    model.y1 = Param(model.BANKS, initialize=lambda m,j: 0.0 if (j,"y1") in XOR_GROUPS else y1_vals[j])
    model.y2 = Param(model.BANKS, initialize=lambda m,j: 0.0 if (j,"y2") in XOR_GROUPS else y2_vals[j])

    # XOR Expressions
    XOR_EXPR = {}
    for (bank,var),vals in XOR_GROUPS.items():
        inds = GROUP_INDEX[(bank,var)]
        term = sum(vals[k]*model.b[inds[k]] for k in range(len(vals)))
        expr = Expression(expr=term)
        setattr(model, f"{var}_{bank}", expr)
        XOR_EXPR[(bank,var)] = expr

    # XOR completeness constraints
    cid = 1
    for (bank,var),vals in XOR_GROUPS.items():
        inds = GROUP_INDEX[(bank,var)]
        c = Constraint(expr=sum(model.b[i] for i in inds) == 1)
        setattr(model, f"C_b_{cid}", c)
        cid += 1

    # e_x*_o like your code
    def e_x1(m):
        return XOR_EXPR[(o,"x1")] if (o,"x1") in XOR_EXPR else m.x1[o]
    def e_x2(m):
        return XOR_EXPR[(o,"x2")] if (o,"x2") in XOR_EXPR else m.x2[o]
    def e_x3(m):
        return XOR_EXPR[(o,"x3")] if (o,"x3") in XOR_EXPR else m.x3[o]
    def e_y1(m):
        return XOR_EXPR[(o,"y1")] if (o,"y1") in XOR_EXPR else m.y1[o]
    def e_y2(m):
        return XOR_EXPR[(o,"y2")] if (o,"y2") in XOR_EXPR else m.y2[o]

    model.e_x1_o = Expression(rule=e_x1)
    model.e_x2_o = Expression(rule=e_x2)
    model.e_x3_o = Expression(rule=e_x3)
    model.e_y1_o = Expression(rule=e_y1)
    model.e_y2_o = Expression(rule=e_y2)

    # Objective
    model.obj = Objective(expr=model.theta, sense=minimize)

    # DEA constraints EXACT like your code

    # x1
    model.C_x1 = Constraint(expr=
        sum(model.lbda[j] * (XOR_EXPR[(j,"x1")] if (j,"x1") in XOR_EXPR else model.x1[j]) for j in model.BANKS)
        <= model.theta * model.e_x1_o
    )

    # x2
    model.C_x2 = Constraint(expr=
        sum(model.lbda[j] * (XOR_EXPR[(j,"x2")] if (j,"x2") in XOR_EXPR else model.x2[j]) for j in model.BANKS)
        <= model.theta * model.e_x2_o
    )

    # x3
    model.C_x3 = Constraint(expr=
        sum(model.lbda[j] * (XOR_EXPR[(j,"x3")] if (j,"x3") in XOR_EXPR else model.x3[j]) for j in model.BANKS)
        <= model.theta * model.e_x3_o
    )

    # y1
    model.C_y1 = Constraint(expr=
        sum(model.lbda[j] * (XOR_EXPR[(j,"y1")] if (j,"y1") in XOR_EXPR else model.y1[j]) for j in model.BANKS)
        >= model.e_y1_o
    )

    # y2
    model.C_y2 = Constraint(expr=
        sum(model.lbda[j] * (XOR_EXPR[(j,"y2")] if (j,"y2") in XOR_EXPR else model.y2[j]) for j in model.BANKS)
        >= model.e_y2_o
    )

    # VRS
    model.C_vrs = Constraint(expr=sum(model.lbda[j] for j in model.BANKS) == 1)

    # Solve
    solver = SolverFactory("mindtpy")
    solver.solve(model, mip_solver="cbc", nlp_solver="ipopt", tee=False)

    return value(model.theta)


# ============================================================
# RUN DEA FOR ALL DMUs (1..N)
# ============================================================

print("Running XOR-DEA on all EBA banks…\n")
theta_values = []
for o in range(N):
    th = build_and_solve(o)
    theta_values.append(th)
    print(f"Bank {o}: theta = {th:.6f}")

print("\nDone.")
print(theta_values)
