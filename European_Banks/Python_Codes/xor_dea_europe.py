from time import perf_counter

from pyomo.environ import (
    Binary, ConcreteModel, Constraint, Expression, Objective, Param,
    RangeSet, SolverFactory, Var, minimize, value,
)
import pandas as pd

df = pd.read_csv("eba_banks_final.csv")
N = df.shape[0]         # number of banks
I = 3                   # inputs (x1,x2,x3)
R = 2                   # outputs (y1,y2)

x1_vals = df["x1"].tolist()
x2_vals = df["x2"].tolist()
x3_vals = df["x3"].tolist()
y1_vals = df["y1"].tolist()
y2_vals = df["y2"].tolist()

XOR_GROUPS = {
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

def build_and_solve(o):
    """Solve the input-oriented VRS XOR-DEA model for bank index o."""

    model = ConcreteModel()
    model.BANKS = RangeSet(0, N-1)

    total_b = 0
    GROUP_INDEX = {}
    for key,vals in XOR_GROUPS.items():
        size = len(vals)
        GROUP_INDEX[key] = list(range(total_b+1, total_b+1+size))
        total_b += size

    model.b = Var(RangeSet(1,total_b), within=Binary)
    model.lbda = Var(model.BANKS, bounds=(0,None))
    model.theta = Var(bounds=(0,None))

    model.x1 = Param(model.BANKS, initialize=lambda m,j: 0.0 if (j,"x1") in XOR_GROUPS else x1_vals[j])
    model.x2 = Param(model.BANKS, initialize=lambda m,j: 0.0 if (j,"x2") in XOR_GROUPS else x2_vals[j])
    model.x3 = Param(model.BANKS, initialize=lambda m,j: 0.0 if (j,"x3") in XOR_GROUPS else x3_vals[j])
    model.y1 = Param(model.BANKS, initialize=lambda m,j: 0.0 if (j,"y1") in XOR_GROUPS else y1_vals[j])
    model.y2 = Param(model.BANKS, initialize=lambda m,j: 0.0 if (j,"y2") in XOR_GROUPS else y2_vals[j])

    XOR_EXPR = {}
    for (bank,var),vals in XOR_GROUPS.items():
        inds = GROUP_INDEX[(bank,var)]
        term = sum(vals[k]*model.b[inds[k]] for k in range(len(vals)))
        expr = Expression(expr=term)
        setattr(model, f"{var}_{bank}", expr)
        XOR_EXPR[(bank,var)] = expr

    cid = 1
    for (bank,var),vals in XOR_GROUPS.items():
        inds = GROUP_INDEX[(bank,var)]
        c = Constraint(expr=sum(model.b[i] for i in inds) == 1)
        setattr(model, f"C_b_{cid}", c)
        cid += 1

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

    model.obj = Objective(expr=model.theta, sense=minimize)

    model.C_x1 = Constraint(expr=
        sum(model.lbda[j] * (XOR_EXPR[(j,"x1")] if (j,"x1") in XOR_EXPR else model.x1[j]) for j in model.BANKS)
        <= model.theta * model.e_x1_o
    )

    model.C_x2 = Constraint(expr=
        sum(model.lbda[j] * (XOR_EXPR[(j,"x2")] if (j,"x2") in XOR_EXPR else model.x2[j]) for j in model.BANKS)
        <= model.theta * model.e_x2_o
    )

    model.C_x3 = Constraint(expr=
        sum(model.lbda[j] * (XOR_EXPR[(j,"x3")] if (j,"x3") in XOR_EXPR else model.x3[j]) for j in model.BANKS)
        <= model.theta * model.e_x3_o
    )

    model.C_y1 = Constraint(expr=
        sum(model.lbda[j] * (XOR_EXPR[(j,"y1")] if (j,"y1") in XOR_EXPR else model.y1[j]) for j in model.BANKS)
        >= model.e_y1_o
    )

    model.C_y2 = Constraint(expr=
        sum(model.lbda[j] * (XOR_EXPR[(j,"y2")] if (j,"y2") in XOR_EXPR else model.y2[j]) for j in model.BANKS)
        >= model.e_y2_o
    )

    model.C_vrs = Constraint(expr=sum(model.lbda[j] for j in model.BANKS) == 1)

    solver = SolverFactory("mindtpy")
    start = perf_counter()
    result = solver.solve(model, mip_solver="cbc", nlp_solver="ipopt", tee=False)
    elapsed = perf_counter() - start
    return value(model.theta, exception=False), result.solver.termination_condition, elapsed


EFFICIENCY_COLUMNS = ['instance_ID', 'code_filename', 'python_index', 'bank_id', 'theta', 'efficient_cutoff', 'efficient', 'orientation', 'returns_to_scale', 'reference_bank_count', 'xor_groups', 'xor_alternatives', 'solver', 'mip_solver', 'nlp_solver', 'termination', 'runtime_seconds']

def efficiency_row(index, score, termination="", elapsed=""):
    return {
        "instance_ID": f"DEA-B{index + 1:02d}",
        "code_filename": "xor_dea_europe.py",
        "python_index": index,
        "bank_id": f"B{index + 1:02d}",
        "theta": score,
        "efficient_cutoff": 0.9999,
        "efficient": int(float(score) >= 0.9999) if score is not None else "",
        "orientation": "input",
        "returns_to_scale": "VRS",
        "reference_bank_count": N,
        "xor_groups": len(XOR_GROUPS),
        "xor_alternatives": sum(map(len, XOR_GROUPS.values())),
        "solver": "MindtPy",
        "mip_solver": "CBC",
        "nlp_solver": "IPOPT",
        "termination": termination,
        "runtime_seconds": elapsed,
    }


if __name__ == "__main__":
    rows = []
    for index in range(N):
        score, termination, elapsed = build_and_solve(index)
        rows.append(efficiency_row(index, score, termination, elapsed))
        print(f"Bank {index}: theta = {score} ({termination})")
    pd.DataFrame(rows, columns=EFFICIENCY_COLUMNS).to_csv(
        "EBA_XOR_DEA_efficiency_scores_rerun.csv", index=False
    )
