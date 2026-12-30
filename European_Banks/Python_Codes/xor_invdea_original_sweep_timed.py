from pyomo.environ import *
from pyomo.opt import SolverFactory
import pandas as pd

df = pd.read_csv("eba_banks_final.csv")

x1_vals = df["x1"].tolist()
x2_vals = df["x2"].tolist()
x3_vals = df["x3"].tolist()
y1_vals = df["y1"].tolist()
y2_vals = df["y2"].tolist()

from time import perf_counter
import json
from pyomo.opt import TerminationCondition

def reported_value(container, field):
    try:
        number = float(getattr(container, field))
    except (AttributeError, TypeError, ValueError, OverflowError):
        return None
    return number if abs(number) < float("inf") else None

def run_merger(k, l, prefix, table, output_bank, target_h, scenario_h):

    # Reference set used for Tables 12–17.
    EFF = [8,10,12,15,25,27,30,33,36,37,39,
           41,42,44,45,46,48,49,
           55,71,76,78,80,85,
           92,96,98,99,100,106]

    # XOR alternatives in scenario order. Indices are zero-based.
    XOR = {
        (0, 'x1'): (2238.34787534, 2014.513087806, 2350.265269107),
        (14, 'x1'): (1764.823922, 1553.0450513600001, 1976.6027926400002),
        (27, 'x1'): (1378.599536319331, 1268.3115734137846, 1488.8874992248777),
        (40, 'x1'): (506.014, 470.59302, 541.43498, 581.9160999999999),
        (53, 'x1'): (392.14672735, 352.932054615, 431.361400085),
        (66, 'x1'): (2146.00328, 1909.9429192, 2253.303444),
        (79, 'x1'): (41414.180462, 37272.762415799996, 43899.03128972, 46383.88211744),
        (92, 'x1'): (1671.03689, 1520.6435699, 1821.4302101000003),
        (5, 'x2'): (35.72917614, 31.4416750032, 40.0166772768),
        (18, 'x2'): (399.74456338, 367.7649983096, 427.72668281660003),
        (31, 'x2'): (445.654, 378.8059, 490.2194, 512.5020999999999),
        (44, 'x2'): (43.022, 38.7198, 45.1731),
        (57, 'x2'): (387.246703, 344.64956567, 418.22643924000005),
        (70, 'x2'): (283.68710209, 246.8077788183, 303.5451992363, 317.7295543408),
        (83, 'x2'): (453.233417, 412.44240947, 480.42742202),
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
        (36, 'y1'): (15391.73988619312, 14160.40069529767, 16315.244279364708, 17238.748672536294),
        (49, 'y1'): (4742.8102807800005, 4126.2449442786, 5122.235103242401),
        (62, 'y1'): (2043.331411, 1818.5649557899999, 2145.49798155),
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

    def z(m,j,v):
        return 0.0 if (j,v) in XOR else eval(v+"_vals")[j]

    model.x1 = Param(model.BANKS, initialize=lambda m,j: z(m,j,"x1"))
    model.x2 = Param(model.BANKS, initialize=lambda m,j: z(m,j,"x2"))
    model.x3 = Param(model.BANKS, initialize=lambda m,j: z(m,j,"x3"))
    model.y1 = Param(model.BANKS, initialize=lambda m,j: z(m,j,"y1"))
    model.y2 = Param(model.BANKS, initialize=lambda m,j: z(m,j,"y2"))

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

    def vv(m, j, var):

        if (j, var) in XOR_EXPR:
            return XOR_EXPR[(j,var)]

        if j in m.BANKS:
            return getattr(m, var)[j]

        return eval(var + "_vals")[j]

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
        1: 0.27 * (vv(model, k, "x1")),
        2: 0.2 * (vv(model, l, "x1")),

        3: 0.30 * (vv(model, k, "x2")),
        4: 0.5 * (vv(model, l, "x2")),

        5: 0.10 * (vv(model, k, "x3")),
        6: 0.20 * (vv(model, l, "x3")),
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

    h = 0
    phi = 1

    model.obj = Objective(
        expr = h*sum(weights[i]*model.dp[i] for i in model.AIDX)
             + (1-h)*model.gamma
             + phi*(sum(model.sigp[i+1] + model.sigm[i+1] for i in range(6))),
        sense=minimize
    )

    solver = SolverFactory("mindtpy")
    solver.solve(model, mip_solver="cbc", nlp_solver="ipopt")

    print(f"\n===== FINAL XOR-EGP-InvDEA TARGETS (B{k+1:02d} and B{l+1:02d}) =====")
    for i in model.AIDX:
        print(f"a[{i}] =", value(model.a[i]))

    print("\nObjective =", value(model.obj))

    import matplotlib.pyplot as plt
    import pandas as pd

    step = 0.05
    hs = [round(i * step, 2) for i in range(int(1/step)+1)]

    results = []
    records = []

    print("\n=====================================================")
    print("        STARTING H-SWEEP FOR XOR-EGP-InvDEA")
    print("=====================================================\n")

    for h in hs:

        print(f"\n\n#####################################################")
        print(f"                 RUNNING h = {h}")
        print("#####################################################\n")

        model.obj = Objective(
            expr = h*sum(weights[i]*model.dp[i] for i in model.AIDX)
                 + (1-h)*model.gamma
                 + phi*(sum(model.sigp[i+1] + model.sigm[i+1] for i in range(6))),
            sense=minimize
        )

        # Record the parameters and solver results for this instance.
        record = {
            "instance_ID": f"{prefix}-H{round(100*h):03d}",
            "code_filename": "xor_invdea_original_sweep_timed.py",
            "model_number": "4.4",
            "pair": f"B{k+1:02d}|B{l+1:02d}",
            "h": f"{h:.2f}",
            "p": 1,
            "theta": 1,
            "peer_set": "|".join(f"B{j+1:02d}" for j in EFF),
            "weights": json.dumps(list(weights.values())),
            "goals": json.dumps([value(G[i]) for i in model.AIDX]),
            "preferences": json.dumps({
                f"B{bank+1:02d}_{var}": delta
                for bank, var, delta in zip(PREF_DMUs, PREF_VARS, DELTA)
            }),
            "penalized_preference_count": 6,
            "phi": phi,
            "required_y1": y1_vals[k] + y1_vals[l],
            "required_y2": y2_vals[k] + y2_vals[l],
            "solver": "MindtPy",
            "mip_solver": "CBC",
            "nlp_solver": "IPOPT",
        }
        records.append(record)
        start = perf_counter()
        try:
            solve_result = solver.solve(model, mip_solver="cbc", nlp_solver="ipopt", tee=False)
        except Exception as exc:
            record.update(runtime_seconds=perf_counter() - start,
                          termination="solver_exception", error=str(exc))
            print(record["instance_ID"], record["termination"], exc)
            continue

        termination = solve_result.solver.termination_condition
        record.update(
            runtime_seconds=perf_counter() - start,
            solver_status=str(solve_result.solver.status),
            termination=str(termination),
            reported_lower_bound=reported_value(solve_result.problem, "lower_bound"),
            reported_upper_bound=reported_value(solve_result.problem, "upper_bound"),
            reported_gap=reported_value(solve_result.solver, "gap"),
        )
        print(f"h={h:.2f} | {termination} | solve time={record['runtime_seconds']:.6f} s")
        if termination not in (
            TerminationCondition.optimal, TerminationCondition.globallyOptimal,
            TerminationCondition.locallyOptimal, TerminationCondition.feasible,
        ):
            continue

        a_vals = [value(model.a[i]) for i in model.AIDX]

        print("\n===== TARGET a[i] VALUES =====")
        for i in model.AIDX:
            print(f"a[{i}] = {value(model.a[i])}")

        print("\nObjective =", value(model.obj))

        print("\n===== XOR BINARY ACTIVATION TABLE =====")

        binary_map = {}
        bptr_local = 1

        for (bank, var), vals in XOR.items():
            if bank not in EFF:
                bptr_local += len(vals)
                continue

            for scen in range(len(vals)):
                binary_map[bptr_local] = (bank, var, scen+1)
                bptr_local += 1

        rows = []
        activated = []
        for i, (bank, var, scen) in binary_map.items():
            val = value(model.b[i])
            rows.append((i, val, bank, var, scen))
            if val is not None and val > 0.5:
                activated.append((i, bank, var, scen))

        print("\nIndex | Value | Bank | Var | Scenario")
        print("-------------------------------------------")
        for r in rows:
            print(f"{r[0]:4d} | {r[1]:4.1f} | {r[2]:4d} | {r[3]:3s} | {r[4]:8d}")

        print("\n===== ACTIVE XOR CHOICES =====")
        if not activated:
            print("No active XOR choices.")
        else:
            for idx, bank, var, scen in activated:
                print(f"Bank {bank} — {var} → Scenario {scen}  (b[{idx}] = 1)")

        print("\n===== vv() VALUES FOR XOR-EFFICIENT DMUs =====")
        variables = ["x1", "x2", "x3", "y1", "y2"]
        for j in model.BANKS:
            any_xor = any((j, v) in XOR for v in variables)
            if not any_xor:
                continue
            print(f"\n--- Efficient XOR Bank j={j} ---")
            for var in variables:
                if (j,var) in XOR:
                    print(f"  {var}: vv = {float(value(vv(model,j,var)))}   <-- XOR")

        weighted = sum(weights[i] * value(model.dp[i]) for i in model.AIDX)
        gamma = value(model.gamma)
        penalty = phi * sum(value(model.sigp[i]) + value(model.sigm[i]) for i in range(1, 7))
        recomputed = h * weighted + (1 - h) * gamma + penalty
        residuals = {}
        for c in model.component_data_objects(Constraint, active=True):
            lhs = value(c.body)
            lower = value(c.lower) - lhs if c.has_lb() else 0.0
            upper = lhs - value(c.upper) if c.has_ub() else 0.0
            residuals[c.name] = max(0.0, lower, upper)
        worst = max(residuals, key=residuals.get)
        lambdas = {f"B{j+1:02d}": value(model.lbda[j]) for j in model.BANKS}
        xor_scenarios = {(j, var): scenario for _, j, var, scenario in activated}

        record.update({
            **{f"alpha{i}": a for i, a in enumerate(a_vals, 1)},
            "objective": value(model.obj),
            "weighted_sum": weighted,
            "gamma": gamma,
            "preference_penalty": penalty,
            "objective_recomputed": recomputed,
            "objective_abs_error": abs(value(model.obj) - recomputed),
            "dp": json.dumps([value(model.dp[i]) for i in model.AIDX]),
            "dn": json.dumps([value(model.dn[i]) for i in model.AIDX]),
            "sigp": json.dumps([value(model.sigp[i]) for i in model.sigp]),
            "sigm": json.dumps([value(model.sigm[i]) for i in model.sigm]),
            "nonzero_lambdas": json.dumps({bank: x for bank, x in lambdas.items() if x != 0}),
            "lambda_sum": sum(lambdas.values()),
            "worst_constraint": worst,
            "max_constraint_violation": residuals[worst],
            "constraint_residuals": json.dumps(residuals),
            "max_binary_integrality_error": max(abs(r[1] - round(r[1])) for r in rows),
            "B100_x3": xor_scenarios.get((99, "x3")),
            "B37_y1": xor_scenarios.get((36, "y1")),
            f"B{output_bank+1:02d}_y2": xor_scenarios.get((output_bank, "y2")),
            "active_xor": json.dumps([
                [f"B{j+1:02d}", var, scenario, XOR[j, var][scenario-1]]
                for _, j, var, scenario in activated
            ]),
        })

        results.append({
            "h": h,
            "a": a_vals,
            "objective": value(model.obj),
            "active_xor": activated
        })

    print("\n\n=====================================================")
    print("        FINISHED H-SWEEP FOR XOR-EGP-InvDEA")
    print("=====================================================\n")

    print("\n===== SUMMARY TABLE =====\n")
    for r in results:
        print(f"h={r['h']:4.2f} | Obj={r['objective']:10.4f} | a={r['a']}")
        print(" Active XOR:", r["active_xor"])
        print("--------------------------------------------------")

    df_results = pd.DataFrame(records)
    scenario_fields = ["B100_x3", "B37_y1", f"B{output_bank+1:02d}_y2", "active_xor"]
    allocation_fields = [f"alpha{i}" for i in range(1, 7)]
    df_results["manuscript_row"] = df_results["h"].astype(float).isin(target_h)
    df_results.drop(columns=scenario_fields, errors="ignore").to_csv(
        f"Table_{table:02d}_rerun.csv", index=False
    )
    df_results["manuscript_row"] = df_results["h"].astype(float).isin(scenario_h)
    df_results.drop(columns=allocation_fields, errors="ignore").to_csv(
        f"Table_{table+1:02d}_rerun.csv", index=False
    )

for k, l, prefix, table, output_bank, target_h, scenario_h in [
    (20, 38, "BAL", 12, 12, (0, .20, .50, .80, 1), (0, .20, .50, .80, 1)),
    (102, 32, "ASY", 14, 25, (0, .50, 1), (0, .15, .55, .80, 1)),
    (9, 56, "MOD", 16, 12, (.20, .50, .95), (.20, .25, .60, .95)),
]:
    print(f"\nRunning B{k+1:02d} and B{l+1:02d}")
    run_merger(k, l, prefix, table, output_bank, target_h, scenario_h)
