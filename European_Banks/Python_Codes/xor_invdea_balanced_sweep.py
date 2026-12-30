from time import perf_counter

from pyomo.environ import (
    Binary, ConcreteModel, Constraint, ConstraintList, Expression,
    NonNegativeReals, Objective, Param, RangeSet, Set, SolverFactory,
    Var, minimize, value,
)
import pandas as pd

df = pd.read_csv("eba_banks_final.csv")

x1_vals = df["x1"].tolist()
x2_vals = df["x2"].tolist()
x3_vals = df["x3"].tolist()
y1_vals = df["y1"].tolist()
y2_vals = df["y2"].tolist()

k = 20
l = 38

# Reference set used for the Tables 12 and 13 sensitivity run.
EFF = [8,10,12,15,25,27,30,33,36,37,39,
       41,42,44,45,46,48,49,
       55,71,76,78,80,85,
       92,96,98,99,100,106]

XOR = {
    (0, 'x1'): (2238.34787534, 2014.513087806, 2350.265269107),
    (14, 'x1'): (1764.823922, 1553.0450513600001, 1976.6027926400002),
    (27, 'x1'): (1378.599536319331, 1268.3115734137846, 1488.8874992248777),
    (40, 'x1'): (506.014, 470.59302, 541.43498, 581.9160999999999),
    (53, 'x1'): (392.14672735, 352.932054615, 431.361400085),
    (66, 'x1'): (2146.00328, 1909.9429192, 2253.303444),
    (79, 'x1'): (41414.180462, 37272.762415799996, 43899.03128972, 46383.88211744),
    (92, 'x1'): (1671.0368899999999, 1520.6435698999999, 1821.4302101),
    (5, 'x2'): (35.72917614, 31.4416750032, 40.0166772768),
    (18, 'x2'): (399.74456338, 367.7649983096, 427.72668281660003),
    (31, 'x2'): (445.654, 378.8059, 490.2194, 512.5020999999999),
    (44, 'x2'): (43.022, 38.7198, 45.1731),
    (57, 'x2'): (387.246703, 344.64956567, 418.22643924000005),
    (70, 'x2'): (283.68710209, 246.8077788183, 303.5451992363, 317.7295543408),
    (83, 'x2'): (453.23341700000003, 412.44240947000003, 480.42742202000005),
    (96, 'x2'): (1080.587059642608, 994.1400948711994, 1188.645765606869),
    (8, 'x3'): (765444.745905, 688900.2713145, 803716.9832002501),
    (21, 'x3'): (14447.29922909, 13291.5152907628, 15892.029151999002, 16614.394113453498),
    (34, 'x3'): (105358.861995439, 92715.79855598632, 118001.92543489169),
    (47, 'x3'): (66295.251, 61654.583430000006, 71598.87108000001),
    (60, 'x3'): (182518.718, 162441.65902, 195295.02826, 206246.15133999998),
    (73, 'x3'): (621641.437123, 559477.2934107, 652723.5089791501),
    (86, 'x3'): (227014.761089126, 206583.43259110468, 240635.64675447356),
    (99, 'x3'): (2432761.97554, 2238141.0174968, 2700365.7928494, 2797676.2718709996),
    (10, 'y1'): (2233.827001981772, 2077.459111843048, 2345.5183520808605),
    (23, 'y1'): (1297.9525862300002, 1168.1573276070003, 1427.7478448530003),
    (36, 'y1'): (15391.739886193121, 14160.400695297672, 16315.24427936471, 17238.748672536298),
    (49, 'y1'): (4742.8102807800005, 4126.2449442786, 5122.235103242401),
    (62, 'y1'): (2043.3314110000001, 1818.56495579, 2145.49798155),
    (75, 'y1'): (5470.37263694, 4978.0390996154, 6017.409900634, 6290.928532481),
    (88, 'y1'): (10628.036797394245, 9777.793853602705, 11371.999373211842),
    (101, 'y1'): (9265.715, 8617.114950000001, 9729.000750000001),
    (12, 'y2'): (414.955, 365.1604, 456.45050000000003),
    (25, 'y2'): (1009.469311842571, 908.5223806583139, 1070.0374705531253, 1130.6056292636795),
    (38, 'y2'): (258.11151099999995, 237.46259011999996, 276.17931676999996),
    (51, 'y2'): (92.488, 80.46456, 105.43632),
    (64, 'y2'): (3722.495273, 3313.02079297, 3908.62003665),
    (77, 'y2'): (637.711, 593.07123, 688.72788, 714.2363200000001),
    (90, 'y2'): (991.880525175997, 902.6112779101574, 1051.393356686557),
    (103, 'y2'): (16.64915628, 14.984240652, 17.8145972196),
}

model = ConcreteModel()
model.BANKS = Set(initialize=EFF)

model.AIDX = RangeSet(1,6)
model.a = Var(model.AIDX, domain=NonNegativeReals)
model.dp = Var(model.AIDX, bounds=(0,None))
model.dn = Var(model.AIDX, bounds=(0,None))
model.gamma = Var(bounds=(0,None))
model.lbda = Var(model.BANKS, bounds=(0,None))
model.b = Var(RangeSet(1,800), within=Binary)

def z(m, j, v):
    return 0.0 if (j, v) in XOR else df[v].iloc[j]

model.x1 = Param(model.BANKS, initialize=lambda m,j: z(m,j,"x1"))
model.x2 = Param(model.BANKS, initialize=lambda m,j: z(m,j,"x2"))
model.x3 = Param(model.BANKS, initialize=lambda m,j: z(m,j,"x3"))
model.y1 = Param(model.BANKS, initialize=lambda m,j: z(m,j,"y1"))
model.y2 = Param(model.BANKS, initialize=lambda m,j: z(m,j,"y2"))

XOR_EXPR = {}
BINARY_INDEX = {}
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
    BINARY_INDEX[(bank, var)] = idxs

    setattr(model, f"Cxor_{bank}_{var}",
            Constraint(expr=sum(model.b[i] for i in idxs) == 1))

def vv(m, j, var):

    if (j, var) in XOR_EXPR:
        return XOR_EXPR[(j,var)]

    if j in m.BANKS:
        return getattr(m, var)[j]

    return df[var].iloc[j]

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

G = {
    1: 0.27 * (vv(model, k, "x1")),   # Bank 20 x1
    2: 0.2 * (vv(model, l, "x1")),   # Bank 38 x1

    3: 0.30 * (vv(model, k, "x2")),   # Bank 20 x2
    4: 0.5 * (vv(model, l, "x2")),   # Bank 38 x2

    5: 0.10 * (vv(model, k, "x3")),   # Bank 20 x3
    6: 0.20 * (vv(model, l, "x3")),   # Bank 38 x3
}

model.GC = ConstraintList()
for i in model.AIDX:
    model.GC.add(model.a[i] + model.dn[i] - model.dp[i] == G[i])

weights = {
    1:5, 2:5, 3:3,
    4:3, 5:1, 6:1
}

model.CC = ConstraintList()
for i in model.AIDX:
    model.CC.add(model.gamma >= weights[i]*model.dp[i])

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

DELTA = [0.5, 0.3, 0.2, 0.8, 0.2, 0.4, 0.2, 1, 0.9,0,1,0.4]

model.sigp = Var(RangeSet(1,12), bounds=(0,None))
model.sigm = Var(RangeSet(1,12), bounds=(0,None))

model.PREFC = ConstraintList()

for i in range(12):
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

model.C_a1_ub = Constraint(expr=model.a[1] <= vv(model,k,"x1"))
model.C_a2_ub = Constraint(expr=model.a[2] <= vv(model,l,"x1"))

model.C_a3_ub = Constraint(expr=model.a[3] <= vv(model,k,"x2"))
model.C_a4_ub = Constraint(expr=model.a[4] <= vv(model,l,"x2"))

model.C_a5_ub = Constraint(expr=model.a[5] <= vv(model,k,"x3"))
model.C_a6_ub = Constraint(expr=model.a[6] <= vv(model,l,"x3"))

for i in range(1,7):
    setattr(model, f"C_a{i}_lb", Constraint(expr=model.a[i] >= 0))

phi = 1
H_VALUES = [i / 20 for i in range(21)]
PUBLISHED_H = {0.0, 0.2, 0.5, 0.8, 1.0}
SCENARIO_COLUMNS = {(99, "x3"): "B100_x3", (36, "y1"): "B37_y1", (12, "y2"): "B13_y2"}


def instance_parameters(h):
    return {
        "instance_ID": f"BAL-H{round(h * 100):03d}",
        "code_filename": "xor_invdea_balanced_sweep.py",
        "model": "XOR-EGP-InvDEA",
        "model_number": "4.4",
        "pair": f"B{k + 1:02d}|B{l + 1:02d}",
        "h": f"{h:.2f}",
        "p": 1,
        "theta": 1,
        "peer_set": "|".join(f"B{bank + 1:02d}" for bank in EFF),
        "weights": "|".join(str(weights[i]) for i in range(1, 7)),
        "goals": "|".join(str(value(G[i])) for i in range(1, 7)),
        "preferences": "|".join(
            f"B{bank + 1:02d}_{var}={delta}"
            for bank, var, delta in zip(PREF_DMUs, PREF_VARS, DELTA)
        ),
        "penalized_preference_count": 6,
        "phi": phi,
        "solver": "MindtPy",
        "mip_solver": "CBC",
        "nlp_solver": "IPOPT",
    }


def summarize_choices(choices):
    scenario_row = {name: choices.get(key, "") for key, name in SCENARIO_COLUMNS.items()}
    scenario_row["active_xor_scenarios"] = "|".join(
        f"B{j + 1:02d}_{v}={scenario}" for (j, v), scenario in choices.items()
    )
    scenario_row["active_xor_values"] = "|".join(
        f"B{j + 1:02d}_{v}={XOR[j, v][scenario - 1]}"
        for (j, v), scenario in choices.items()
    )
    return scenario_row


def set_objective(h):
    if model.component("obj") is not None:
        model.del_component(model.obj)
    model.obj = Objective(
        expr=h * sum(weights[i] * model.dp[i] for i in model.AIDX)
        + (1 - h) * model.gamma
        + phi * sum(model.sigp[i] + model.sigm[i] for i in range(1, 7)),
        sense=minimize,
    )


def run_sweep():
    solver = SolverFactory("mindtpy")
    # The standalone model was solved at h = 0 before the sensitivity sweep.
    set_objective(0)
    solver.solve(model, mip_solver="cbc", nlp_solver="ipopt")
    targets, scenarios = [], []
    for h in H_VALUES:
        set_objective(h)
        start = perf_counter()
        result = solver.solve(model, mip_solver="cbc", nlp_solver="ipopt", tee=False)
        elapsed = perf_counter() - start
        params = instance_parameters(h)
        params.update(manuscript_row=int(h in PUBLISHED_H),
                      termination=str(result.solver.termination_condition),
                      runtime_seconds=elapsed)
        targets.append({
            **params,
            **{f"alpha{i}": value(model.a[i], exception=False) for i in model.AIDX},
            "objective": value(model.obj, exception=False),
        })
        choices = {}
        for key, indices in BINARY_INDEX.items():
            for scenario, index in enumerate(indices, 1):
                selected = value(model.b[index], exception=False)
                if selected is not None and selected > 0.5:
                    choices[key] = scenario
                    break
        scenarios.append({**params, **summarize_choices(choices)})
        print(f"h={h:.2f}, objective={targets[-1]['objective']}, {params['termination']}")
    pd.DataFrame(targets).to_csv("Table_12_rerun.csv", index=False)
    pd.DataFrame(scenarios).to_csv("Table_13_rerun.csv", index=False)


if __name__ == "__main__":
    run_sweep()
