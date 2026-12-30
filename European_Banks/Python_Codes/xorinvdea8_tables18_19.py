from pyomo.environ import *
from pyomo.opt import SolverFactory, TerminationCondition
import pandas as pd


# ============================================================
# LOAD EBA DATA
# ============================================================
df = pd.read_csv("eba_banks_final.csv")

x1_vals = df["x1"].tolist()
x2_vals = df["x2"].tolist()
x3_vals = df["x3"].tolist()
y1_vals = df["y1"].tolist()
y2_vals = df["y2"].tolist()

DATA = {
    "x1": x1_vals,
    "x2": x2_vals,
    "x3": x3_vals,
    "y1": y1_vals,
    "y2": y2_vals,
}


# ============================================================
# SECOND REAL MERGER:
# MONTE DEI PASCHI DI SIENA + MEDIOBANCA
# ============================================================
k = 82   # MPS
l = 98   # Mediobanca


# ============================================================
# TARGET POST-MERGER EFFICIENCY
# ============================================================
theta_bar = 1.0

if not (0 < theta_bar <= 1):
    raise ValueError(
        "theta_bar must satisfy 0 < theta_bar <= 1."
    )


# ============================================================
# EFFICIENT REFERENCE SET
# FROM PRECEDING XOR-DEA:
# theta >= 0.9999
# ============================================================
EFF = [
    2,
    8,
    10,
    12,
    15,
    25,
    27,
    30,
    33,
    36,
    37,
    39,
    41,
    44,
    45,
    46,
    48,
    49,
    55,
    71,
    76,
    78,
    80,
    85,
    92,
    96,
    98,
    106
]


# ============================================================
# 40 XOR GROUPS
# ============================================================
XOR = {

    # ========================================================
    # x1
    # ========================================================
    (0, "x1"): (
        x1_vals[0],
        0.90 * x1_vals[0],
        1.05 * x1_vals[0]
    ),

    (14, "x1"): (
        x1_vals[14],
        0.88 * x1_vals[14],
        1.12 * x1_vals[14]
    ),

    (27, "x1"): (
        x1_vals[27],
        0.92 * x1_vals[27],
        1.08 * x1_vals[27]
    ),

    (40, "x1"): (
        x1_vals[40],
        0.93 * x1_vals[40],
        1.07 * x1_vals[40],
        1.15 * x1_vals[40]
    ),

    (53, "x1"): (
        x1_vals[53],
        0.90 * x1_vals[53],
        1.10 * x1_vals[53]
    ),

    (66, "x1"): (
        x1_vals[66],
        0.89 * x1_vals[66],
        1.05 * x1_vals[66]
    ),

    (79, "x1"): (
        x1_vals[79],
        0.90 * x1_vals[79],
        1.06 * x1_vals[79],
        1.12 * x1_vals[79]
    ),

    (92, "x1"): (
        x1_vals[92],
        0.91 * x1_vals[92],
        1.09 * x1_vals[92]
    ),


    # ========================================================
    # x2
    # ========================================================
    (5, "x2"): (
        x2_vals[5],
        0.88 * x2_vals[5],
        1.12 * x2_vals[5]
    ),

    (18, "x2"): (
        x2_vals[18],
        0.92 * x2_vals[18],
        1.07 * x2_vals[18]
    ),

    (31, "x2"): (
        x2_vals[31],
        0.85 * x2_vals[31],
        1.10 * x2_vals[31],
        1.15 * x2_vals[31]
    ),

    (44, "x2"): (
        x2_vals[44],
        0.90 * x2_vals[44],
        1.05 * x2_vals[44]
    ),

    (57, "x2"): (
        x2_vals[57],
        0.89 * x2_vals[57],
        1.08 * x2_vals[57]
    ),

    (70, "x2"): (
        x2_vals[70],
        0.87 * x2_vals[70],
        1.07 * x2_vals[70],
        1.12 * x2_vals[70]
    ),

    (83, "x2"): (
        x2_vals[83],
        0.91 * x2_vals[83],
        1.06 * x2_vals[83]
    ),

    (96, "x2"): (
        x2_vals[96],
        0.92 * x2_vals[96],
        1.10 * x2_vals[96]
    ),


    # ========================================================
    # x3
    # ========================================================
    (8, "x3"): (
        x3_vals[8],
        0.90 * x3_vals[8],
        1.05 * x3_vals[8]
    ),

    (21, "x3"): (
        x3_vals[21],
        0.92 * x3_vals[21],
        1.10 * x3_vals[21],
        1.15 * x3_vals[21]
    ),

    (34, "x3"): (
        x3_vals[34],
        0.88 * x3_vals[34],
        1.12 * x3_vals[34]
    ),

    (47, "x3"): (
        x3_vals[47],
        0.93 * x3_vals[47],
        1.08 * x3_vals[47]
    ),

    (60, "x3"): (
        x3_vals[60],
        0.89 * x3_vals[60],
        1.07 * x3_vals[60],
        1.13 * x3_vals[60]
    ),

    (73, "x3"): (
        x3_vals[73],
        0.90 * x3_vals[73],
        1.05 * x3_vals[73]
    ),

    (86, "x3"): (
        x3_vals[86],
        0.91 * x3_vals[86],
        1.06 * x3_vals[86]
    ),

    (99, "x3"): (
        x3_vals[99],
        0.92 * x3_vals[99],
        1.11 * x3_vals[99],
        1.15 * x3_vals[99]
    ),


    # ========================================================
    # y1
    # ========================================================
    (10, "y1"): (
        y1_vals[10],
        0.93 * y1_vals[10],
        1.05 * y1_vals[10]
    ),

    (23, "y1"): (
        y1_vals[23],
        0.90 * y1_vals[23],
        1.10 * y1_vals[23]
    ),

    (36, "y1"): (
        y1_vals[36],
        0.92 * y1_vals[36],
        1.06 * y1_vals[36],
        1.12 * y1_vals[36]
    ),

    (49, "y1"): (
        y1_vals[49],
        0.87 * y1_vals[49],
        1.08 * y1_vals[49]
    ),

    (62, "y1"): (
        y1_vals[62],
        0.89 * y1_vals[62],
        1.05 * y1_vals[62]
    ),

    (75, "y1"): (
        y1_vals[75],
        0.91 * y1_vals[75],
        1.10 * y1_vals[75],
        1.15 * y1_vals[75]
    ),

    (88, "y1"): (
        y1_vals[88],
        0.92 * y1_vals[88],
        1.07 * y1_vals[88]
    ),

    (101, "y1"): (
        y1_vals[101],
        0.93 * y1_vals[101],
        1.05 * y1_vals[101]
    ),


    # ========================================================
    # y2
    # ========================================================
    (12, "y2"): (
        y2_vals[12],
        0.88 * y2_vals[12],
        1.10 * y2_vals[12]
    ),

    (25, "y2"): (
        y2_vals[25],
        0.90 * y2_vals[25],
        1.06 * y2_vals[25],
        1.12 * y2_vals[25]
    ),

    (38, "y2"): (
        y2_vals[38],
        0.92 * y2_vals[38],
        1.07 * y2_vals[38]
    ),

    (51, "y2"): (
        y2_vals[51],
        0.87 * y2_vals[51],
        1.14 * y2_vals[51]
    ),

    (64, "y2"): (
        y2_vals[64],
        0.89 * y2_vals[64],
        1.05 * y2_vals[64]
    ),

    (77, "y2"): (
        y2_vals[77],
        0.93 * y2_vals[77],
        1.08 * y2_vals[77],
        1.12 * y2_vals[77]
    ),

    (90, "y2"): (
        y2_vals[90],
        0.91 * y2_vals[90],
        1.06 * y2_vals[90]
    ),

    (103, "y2"): (
        y2_vals[103],
        0.90 * y2_vals[103],
        1.07 * y2_vals[103]
    ),
}


# ============================================================
# MANAGERIAL XOR PREFERENCES
# ============================================================
PREF_DMUs = [
    27, 92,
    44, 96,
    8,
    10
]

PREF_VARS = [
    "x1", "x1",
    "x2", "x2",
    "x3",
    "y1"
]

DELTA = [
    0.5, 0.8,
    0.2, 0.8,
    0.2,
    0.1
]


# ============================================================
# VALIDATE PREFERENCES
# ============================================================
if not (
    len(PREF_DMUs)
    == len(PREF_VARS)
    == len(DELTA)
):
    raise ValueError(
        "PREF_DMUs, PREF_VARS and DELTA must have equal lengths."
    )

for dm, var in zip(PREF_DMUs, PREF_VARS):

    if dm not in EFF:
        raise ValueError(
            f"Preference DMU {dm} is not in EFF."
        )

    if (dm, var) not in XOR:
        raise ValueError(
            f"Preference ({dm}, {var}) is not XOR-enabled."
        )

for q, delta in enumerate(DELTA, start=1):

    if not (0 <= delta <= 1):
        raise ValueError(
            f"DELTA[{q}]={delta} must lie in [0,1]."
        )


# ============================================================
# NUMBER OF XOR BINARIES
# ============================================================
TOTAL_B = sum(
    len(vals)
    for vals in XOR.values()
)


# ============================================================
# MPS--MEDIOBANCA REAL-WORLD CALIBRATION
#
# MPS disclosed full annual pre-tax synergies:
#
#   Funding = EUR 100m
#   Costs   = EUR 300m
#   Revenue = EUR 300m
#
# Approximately 80% expected within two years.
#
# CALIBRATION USED:
#
#   Funding = EUR 80m
#   Costs   = EUR 240m
#   Revenue = EUR 240m
# ============================================================
FUNDING_SYNERGY = 80.0
COST_SYNERGY = 240.0
REVENUE_SYNERGY = 240.0


# ============================================================
# BASELINE VALUES
# ============================================================
base_x1 = (
    x1_vals[k]
    +
    x1_vals[l]
)

base_x2 = (
    x2_vals[k]
    +
    x2_vals[l]
)

base_x3 = (
    x3_vals[k]
    +
    x3_vals[l]
)

base_y1 = (
    y1_vals[k]
    +
    y1_vals[l]
)

base_y2 = (
    y2_vals[k]
    +
    y2_vals[l]
)

base_revenue = (
    base_y1
    +
    base_y2
)


# ============================================================
# GOAL FACTORS
# ============================================================

# EUR 80m reduction in combined x1
x1_factor = (
    base_x1
    -
    FUNDING_SYNERGY
) / base_x1


# EUR 240m reduction in combined x2
x2_factor = (
    base_x2
    -
    COST_SYNERGY
) / base_x2


# EUR 240m increase in combined revenues
OUTPUT_FACTOR = (
    base_revenue
    +
    REVENUE_SYNERGY
) / base_revenue


# ============================================================
# SIX INPUT GOALS
# ============================================================
G = {

    # x1 funding-cost goals
    1: x1_factor * x1_vals[k],
    2: x1_factor * x1_vals[l],

    # x2 operating-cost goals
    3: x2_factor * x2_vals[k],
    4: x2_factor * x2_vals[l],

    # x3: maintain baseline
    5: x3_vals[k],
    6: x3_vals[l],
}


# ============================================================
# PRINT BASELINE AND GOALS
# ============================================================
print("============================================================")
print("MPS + MEDIOBANCA")
print("============================================================")

print("\nBASELINE")

print(
    f"MPS x1              = "
    f"{x1_vals[k]:.6f}"
)

print(
    f"Mediobanca x1       = "
    f"{x1_vals[l]:.6f}"
)

print(
    f"Combined x1         = "
    f"{base_x1:.6f}"
)

print(
    f"\nMPS x2              = "
    f"{x2_vals[k]:.6f}"
)

print(
    f"Mediobanca x2       = "
    f"{x2_vals[l]:.6f}"
)

print(
    f"Combined x2         = "
    f"{base_x2:.6f}"
)

print(
    f"\nMPS x3              = "
    f"{x3_vals[k]:.6f}"
)

print(
    f"Mediobanca x3       = "
    f"{x3_vals[l]:.6f}"
)

print(
    f"Combined x3         = "
    f"{base_x3:.6f}"
)

print(
    f"\nCombined y1         = "
    f"{base_y1:.6f}"
)

print(
    f"Combined y2         = "
    f"{base_y2:.6f}"
)

print(
    f"Combined revenue    = "
    f"{base_revenue:.6f}"
)


print("\nCALIBRATION")

print(
    f"x1 factor           = "
    f"{x1_factor:.8f}"
)

print(
    f"x1 reduction        = "
    f"{(1 - x1_factor) * 100:.4f}%"
)

print(
    f"Funding synergy     = "
    f"EUR {FUNDING_SYNERGY:.2f}m"
)

print(
    f"\nx2 factor           = "
    f"{x2_factor:.8f}"
)

print(
    f"x2 reduction        = "
    f"{(1 - x2_factor) * 100:.4f}%"
)

print(
    f"Cost synergy        = "
    f"EUR {COST_SYNERGY:.2f}m"
)

print(
    f"\nOutput factor       = "
    f"{OUTPUT_FACTOR:.8f}"
)

print(
    f"Revenue increase    = "
    f"{(OUTPUT_FACTOR - 1) * 100:.4f}%"
)

print(
    f"Revenue synergy     = "
    f"EUR {REVENUE_SYNERGY:.2f}m"
)


print("\nINPUT GOALS")

print(
    f"G1 — MPS x1        = "
    f"{G[1]:.6f}"
)

print(
    f"G2 — Mediobanca x1 = "
    f"{G[2]:.6f}"
)

print(
    f"G3 — MPS x2        = "
    f"{G[3]:.6f}"
)

print(
    f"G4 — Mediobanca x2 = "
    f"{G[4]:.6f}"
)

print(
    f"G5 — MPS x3        = "
    f"{G[5]:.6f}"
)

print(
    f"G6 — Mediobanca x3 = "
    f"{G[6]:.6f}"
)


# ============================================================
# MODEL FUNCTION
# ============================================================
def solve_for_h(h):

    phi = 1.0

    if not (0 <= h <= 1):
        raise ValueError(
            "h must lie in [0,1]."
        )

    model = ConcreteModel()


    # ========================================================
    # SETS
    # ========================================================
    model.BANKS = Set(
        initialize=EFF
    )

    model.AIDX = RangeSet(
        1,
        6
    )


    # ========================================================
    # TARGET VARIABLES
    # ========================================================
    model.a = Var(
        model.AIDX,
        domain=NonNegativeReals
    )


    # ========================================================
    # GOAL-PROGRAMMING DEVIATIONS
    # ========================================================
    model.dp = Var(
        model.AIDX,
        domain=NonNegativeReals
    )

    model.dn = Var(
        model.AIDX,
        domain=NonNegativeReals
    )


    # ========================================================
    # CHEBYSHEV VARIABLE
    # ========================================================
    model.gamma = Var(
        domain=NonNegativeReals
    )


    # ========================================================
    # VRS INTENSITIES
    # ========================================================
    model.lbda = Var(
        model.BANKS,
        domain=NonNegativeReals
    )


    # ========================================================
    # XOR BINARIES
    # ========================================================
    model.b = Var(
        RangeSet(
            1,
            TOTAL_B
        ),
        within=Binary
    )


    # ========================================================
    # DETERMINISTIC DATA PARAMETERS
    # ========================================================
    def deterministic_value(j, var):

        if (j, var) in XOR:
            return 0.0

        return DATA[var][j]


    model.x1 = Param(
        model.BANKS,
        initialize=lambda m, j:
        deterministic_value(j, "x1")
    )

    model.x2 = Param(
        model.BANKS,
        initialize=lambda m, j:
        deterministic_value(j, "x2")
    )

    model.x3 = Param(
        model.BANKS,
        initialize=lambda m, j:
        deterministic_value(j, "x3")
    )

    model.y1 = Param(
        model.BANKS,
        initialize=lambda m, j:
        deterministic_value(j, "y1")
    )

    model.y2 = Param(
        model.BANKS,
        initialize=lambda m, j:
        deterministic_value(j, "y2")
    )


    # ========================================================
    # BUILD XOR EXPRESSIONS
    # ========================================================
    XOR_EXPR = {}
    XOR_BINARY_INDEX = {}

    bptr = 1

    for (bank, var), vals in XOR.items():

        idxs = []
        expr = 0

        for v in vals:

            expr += (
                v
                *
                model.b[bptr]
            )

            idxs.append(
                bptr
            )

            bptr += 1

        name = (
            f"xor_{var}_{bank}"
        )

        setattr(
            model,
            name,
            Expression(
                expr=expr
            )
        )

        XOR_EXPR[
            (bank, var)
        ] = getattr(
            model,
            name
        )

        XOR_BINARY_INDEX[
            (bank, var)
        ] = idxs

        setattr(
            model,
            f"Cxor_{bank}_{var}",
            Constraint(
                expr=
                sum(
                    model.b[q]
                    for q in idxs
                )
                == 1
            )
        )


    # ========================================================
    # XOR-AWARE VALUE FUNCTION
    # ========================================================
    def vv(m, j, var):

        if (j, var) in XOR_EXPR:
            return XOR_EXPR[
                (j, var)
            ]

        if j in m.BANKS:
            return getattr(
                m,
                var
            )[j]

        return DATA[var][j]


    # ========================================================
    # XOR-INVDEA INPUT TECHNOLOGY
    # ========================================================
    model.C_x1 = Constraint(
        expr=
        sum(
            model.lbda[j]
            *
            vv(
                model,
                j,
                "x1"
            )
            for j in model.BANKS
        )
        <=
        theta_bar
        *
        (
            model.a[1]
            +
            model.a[2]
        )
    )


    model.C_x2 = Constraint(
        expr=
        sum(
            model.lbda[j]
            *
            vv(
                model,
                j,
                "x2"
            )
            for j in model.BANKS
        )
        <=
        theta_bar
        *
        (
            model.a[3]
            +
            model.a[4]
        )
    )


    model.C_x3 = Constraint(
        expr=
        sum(
            model.lbda[j]
            *
            vv(
                model,
                j,
                "x3"
            )
            for j in model.BANKS
        )
        <=
        theta_bar
        *
        (
            model.a[5]
            +
            model.a[6]
        )
    )


    # ========================================================
    # OUTPUT REQUIREMENTS
    #
    # MPS--MEDIOBANCA:
    # EUR 240m revenue synergy represented by a common
    # proportional uplift in y1 and y2.
    # ========================================================
    model.C_y1 = Constraint(
        expr=
        sum(
            model.lbda[j]
            *
            vv(
                model,
                j,
                "y1"
            )
            for j in model.BANKS
        )
        >=
        OUTPUT_FACTOR
        *
        (
            vv(
                model,
                k,
                "y1"
            )
            +
            vv(
                model,
                l,
                "y1"
            )
        )
    )


    model.C_y2 = Constraint(
        expr=
        sum(
            model.lbda[j]
            *
            vv(
                model,
                j,
                "y2"
            )
            for j in model.BANKS
        )
        >=
        OUTPUT_FACTOR
        *
        (
            vv(
                model,
                k,
                "y2"
            )
            +
            vv(
                model,
                l,
                "y2"
            )
        )
    )


    # ========================================================
    # VRS
    # ========================================================
    model.C_vrs = Constraint(
        expr=
        sum(
            model.lbda[j]
            for j in model.BANKS
        )
        == 1
    )


    # ========================================================
    # POST-MERGER INPUT BOUNDS
    # ========================================================
    model.C_a1 = Constraint(
        expr=
        model.a[1]
        <=
        vv(
            model,
            k,
            "x1"
        )
    )

    model.C_a2 = Constraint(
        expr=
        model.a[2]
        <=
        vv(
            model,
            l,
            "x1"
        )
    )

    model.C_a3 = Constraint(
        expr=
        model.a[3]
        <=
        vv(
            model,
            k,
            "x2"
        )
    )

    model.C_a4 = Constraint(
        expr=
        model.a[4]
        <=
        vv(
            model,
            l,
            "x2"
        )
    )

    model.C_a5 = Constraint(
        expr=
        model.a[5]
        <=
        vv(
            model,
            k,
            "x3"
        )
    )

    model.C_a6 = Constraint(
        expr=
        model.a[6]
        <=
        vv(
            model,
            l,
            "x3"
        )
    )


    # ========================================================
    # GOAL EQUATIONS
    #
    # a_i + d_i^- - d_i^+ = G_i
    # ========================================================
    model.GC = ConstraintList()

    for i in model.AIDX:

        model.GC.add(
            model.a[i]
            +
            model.dn[i]
            -
            model.dp[i]
            ==
            G[i]
        )


    # ========================================================
    # EGP WEIGHTS
    # ========================================================
    weights = {
        1: 1 / 6,
        2: 1 / 6,
        3: 1 / 6,
        4: 1 / 6,
        5: 1 / 6,
        6: 1 / 6
    }


    # ========================================================
    # CHEBYSHEV CONSTRAINTS
    # ========================================================
    model.CC = ConstraintList()

    for i in model.AIDX:

        model.CC.add(
            model.gamma
            >=
            weights[i]
            *
            model.dp[i]
        )


    # ========================================================
    # XOR PREFERENCE DEVIATIONS
    # ========================================================
    P = len(
        PREF_DMUs
    )

    model.PREFIDX = RangeSet(
        1,
        P
    )

    model.sigp = Var(
        model.PREFIDX,
        domain=NonNegativeReals
    )

    model.sigm = Var(
        model.PREFIDX,
        domain=NonNegativeReals
    )

    model.PREFC = ConstraintList()

    for q, (
        dm,
        var,
        delta
    ) in enumerate(
        zip(
            PREF_DMUs,
            PREF_VARS,
            DELTA
        ),
        start=1
    ):

        vals = XOR[
            (dm, var)
        ]

        minv = min(
            vals
        )

        maxv = max(
            vals
        )

        if maxv == minv:

            raise ValueError(
                f"XOR range is zero "
                f"for ({dm}, {var})."
            )

        psi = (
            1.0
            /
            (
                maxv
                -
                minv
            )
        )

        model.PREFC.add(

            psi
            *
            (
                vv(
                    model,
                    dm,
                    var
                )
                -
                minv
            )

            +

            model.sigp[q]

            -

            model.sigm[q]

            ==

            delta
        )


    # ========================================================
    # OBJECTIVE
    # ========================================================
    model.obj = Objective(

        expr=

        h
        *
        sum(
            weights[i]
            *
            model.dp[i]
            for i in model.AIDX
        )

        +

        (1 - h)
        *
        model.gamma

        +

        phi
        *
        sum(
            model.sigp[q]
            +
            model.sigm[q]
            for q in model.PREFIDX
        ),

        sense=minimize
    )


    # ========================================================
    # SOLVE
    # ========================================================
    solver = SolverFactory(
        "mindtpy"
    )

    results = solver.solve(
        model,
        mip_solver="cbc",
        nlp_solver="ipopt",
        tee=False
    )


    # ========================================================
    # TERMINATION
    # ========================================================
    termination = (
        results
        .solver
        .termination_condition
    )

    if termination not in (
        TerminationCondition.optimal,
        TerminationCondition.feasible
    ):

        raise RuntimeError(
            f"Solver did not return "
            f"a valid solution: "
            f"{termination}"
        )


    # ========================================================
    # STORE RESULTS
    # ========================================================
    row = {

        "h": h,

        "termination":
        str(
            termination
        ),

        "alpha1":
        value(
            model.a[1]
        ),

        "alpha2":
        value(
            model.a[2]
        ),

        "alpha3":
        value(
            model.a[3]
        ),

        "alpha4":
        value(
            model.a[4]
        ),

        "alpha5":
        value(
            model.a[5]
        ),

        "alpha6":
        value(
            model.a[6]
        ),

        "G1":
        G[1],

        "G2":
        G[2],

        "G3":
        G[3],

        "G4":
        G[4],

        "G5":
        G[5],

        "G6":
        G[6],

        "gamma":
        value(
            model.gamma
        ),

        "objective":
        value(
            model.obj
        )
    }


    # ========================================================
    # GOAL DEVIATIONS
    # ========================================================
    for i in model.AIDX:

        row[
            f"dminus_{i}"
        ] = value(
            model.dn[i]
        )

        row[
            f"dplus_{i}"
        ] = value(
            model.dp[i]
        )


    # ========================================================
    # SELECTED XOR REALIZATIONS
    # ========================================================
    selected_xor = {}

    for (
        bank,
        var
    ), vals in XOR.items():

        inds = (
            XOR_BINARY_INDEX[
                (bank, var)
            ]
        )

        for r, q in enumerate(
            inds
        ):

            if (
                value(
                    model.b[q]
                )
                >
                0.5
            ):

                selected_xor[
                    f"{bank}_{var}"
                ] = (
                    r + 1
                )

                break


    return (
        row,
        selected_xor
    )


# ============================================================
# h-SENSITIVITY ANALYSIS
# ============================================================
H_VALUES = [
    0.0,
    0.2,
    0.4,
    0.6,
    0.8,
    1.0
]

all_results = []
all_xor = {}


for h in H_VALUES:

    print("\n\n")
    print("#" * 70)
    print(
        f"RUNNING h = "
        f"{h:.1f}"
    )
    print("#" * 70)

    try:

        (
            row,
            selected_xor
        ) = solve_for_h(
            h
        )

        all_results.append(
            row
        )

        all_xor[h] = (
            selected_xor
        )


        print(
            f"Termination = "
            f"{row['termination']}"
        )


        print(
            "\nPOST-MERGER INPUT TARGETS"
        )

        print(
            f"alpha1 = "
            f"{row['alpha1']:.6f}"
        )

        print(
            f"alpha2 = "
            f"{row['alpha2']:.6f}"
        )

        print(
            f"alpha3 = "
            f"{row['alpha3']:.6f}"
        )

        print(
            f"alpha4 = "
            f"{row['alpha4']:.6f}"
        )

        print(
            f"alpha5 = "
            f"{row['alpha5']:.6f}"
        )

        print(
            f"alpha6 = "
            f"{row['alpha6']:.6f}"
        )


        print(
            "\nINPUT GOALS"
        )

        print(
            f"G1 = "
            f"{G[1]:.6f}"
        )

        print(
            f"G2 = "
            f"{G[2]:.6f}"
        )

        print(
            f"G3 = "
            f"{G[3]:.6f}"
        )

        print(
            f"G4 = "
            f"{G[4]:.6f}"
        )

        print(
            f"G5 = "
            f"{G[5]:.6f}"
        )

        print(
            f"G6 = "
            f"{G[6]:.6f}"
        )


        print(
            "\nGOAL DEVIATIONS"
        )

        for i in range(
            1,
            7
        ):

            print(
                f"Goal {i}: "
                f"d-="
                f"{row[f'dminus_{i}']:.6f}, "
                f"d+="
                f"{row[f'dplus_{i}']:.6f}"
            )


        print(
            f"\nGamma     = "
            f"{row['gamma']:.6f}"
        )

        print(
            f"Objective = "
            f"{row['objective']:.6f}"
        )


    except Exception as e:

        print(
            f"FAILED FOR "
            f"h={h:.1f}: "
            f"{e}"
        )


# ============================================================
# RESULTS DATAFRAME
# ============================================================
results_df = pd.DataFrame(
    all_results
)


# ============================================================
# PRINT MAIN TABLE
# ============================================================
print("\n\n")
print("=" * 120)
print(
    "MPS--MEDIOBANCA "
    "h-SENSITIVITY RESULTS"
)
print("=" * 120)

cols = [
    "h",
    "termination",

    "alpha1",
    "alpha2",
    "alpha3",
    "alpha4",
    "alpha5",
    "alpha6",

    "G1",
    "G2",
    "G3",
    "G4",
    "G5",
    "G6",

    "gamma",
    "objective"
]

print(
    results_df[
        cols
    ].to_string(
        index=False
    )
)


# ============================================================
# PRINT SELECTED XOR SCENARIOS
# ============================================================
print("\n\n")
print("=" * 100)
print(
    "SELECTED XOR SCENARIOS BY h"
)
print("=" * 100)

for h in H_VALUES:

    if h not in all_xor:
        continue

    print(
        f"\nh = {h:.1f}"
    )

    for (
        key,
        option
    ) in all_xor[h].items():

        print(
            f"{key}: "
            f"Scenario {option}"
        )


# ============================================================
# SAVE RESULTS
# ============================================================
results_df.to_csv(
    "mps_mediobanca_h_sensitivity.csv",
    index=False
)

print(
    "\nSaved: "
    "mps_mediobanca_h_sensitivity.csv"
)