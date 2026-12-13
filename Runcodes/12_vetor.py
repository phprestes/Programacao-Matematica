from pyscipopt import Model
b1, b2, b3, b4 = map(float, input().split())

scip = Model()
scip.hideOutput()

x_1 = scip.addVar(vtype='C', lb=max(b3, 0), ub=None, name='x_1')
x_2 = scip.addVar(vtype='I', lb=max(b4, 0), ub=None, name='x_2')

cons_1 = scip.addCons(-x_1 + x_2 >= b1, name="cons_1")
cons_2 = scip.addCons(x_1 + x_2 <= b2, name="cons_2")

scip.setObjective(x_1 + 2 * x_2, sense="minimize")
scip.optimize()

if scip.getStatus() in ("infeasible", "inforunbd"):
    print("INFACTÍVEL")
else:
    print(round(scip.getObjVal(), 2))
    print(round(scip.getVal(x_1), 2))
    print(round(scip.getVal(x_2), 2))

