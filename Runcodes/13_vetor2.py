from pyscipopt import Model
a1, a2, a3 = map(float, input().split())

scip = Model()
scip.hideOutput()

x_1 = scip.addVar(vtype='C', lb=0, ub=10, name='x_1')
x_2 = scip.addVar(vtype='C', lb=0, ub=10, name='x_2')
x_3 = scip.addVar(vtype='I', lb=0, ub=10, name='x_3')

cons = scip.addCons(a1 * x_1 + a2 * x_2 + a3 * x_3 <= 12, name="cons")

scip.setObjective(1.1 * x_1 + 1.2 * x_2 + 1.3 * x_3, sense="maximize")
scip.optimize()

if scip.getStatus() in ("infeasible", "inforunbd"):
    print("INFACTÍVEL")
else:
    print(round(scip.getObjVal(), 2))
