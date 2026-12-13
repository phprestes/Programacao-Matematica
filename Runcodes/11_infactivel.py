from pyscipopt import Model

b = float(input())

scip = Model()
scip.hideOutput()

x_1 = scip.addVar(vtype='C', lb=0, ub=10, name='x_1')
x_2 = scip.addVar(vtype='I', lb=0, ub=b, name='x_2')

cons_1 = scip.addCons(x_1 + x_2 <= 15, name="cons_1")

scip.setObjective(x_1 + 2 * x_2, sense="maximize")
scip.optimize()

if scip.getStatus() in ("infeasible", "inforunbd"):
    print("INFACTÍVEL")
else:
    print(round(scip.getObjVal(), 2))
    print(round(scip.getVal(x_1), 2))
    print(round(scip.getVal(x_2), 2))
