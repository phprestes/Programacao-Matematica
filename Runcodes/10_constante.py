from pyscipopt import Model

b = float(input())

scip = Model()
scip.hideOutput()

x_1 = scip.addVar(vtype='C', lb=0, ub=10, name='x_1')
x_2 = scip.addVar(vtype='I', lb=0, ub=10, name='x_2')

cons_1 = scip.addCons(x_1 + x_2 <= b, name="cons_1")
scip.setObjective(x_1 - x_2, sense="minimize")
scip.optimize()

print(round(scip.getObjVal(), 2))
print(round(scip.getVal(x_1), 2))
print(round(scip.getVal(x_2), 2))
