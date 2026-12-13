from pyscipopt import Model

c = int(input())

scip = Model()
scip.hideOutput()

x_1 = scip.addVar(vtype='C', lb=0, ub=None, name='x_1')
x_2 = scip.addVar(vtype='I', lb=0, ub=None, name='x_2')

cons_1 = scip.addCons(10 * x_1 + 18 * x_2 <= 52, name="cons_1")
cons_2 = scip.addCons(-x_1 + x_2 <= 2, name="cons_2")

scip.setObjective(c * x_1 + (c + 4) * x_2, sense="maximize")
scip.optimize()

print(round(scip.getObjVal(), 2))
print(round(scip.getVal(x_1), 2))
print(round(scip.getVal(x_2), 2))
