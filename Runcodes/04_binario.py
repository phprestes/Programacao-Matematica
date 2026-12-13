from pyscipopt import Model

scip = Model()
scip.hideOutput()

x_1 = scip.addVar(vtype='B', lb=0, ub=None, name='x_1')
x_2 = scip.addVar(vtype='B', lb=0, ub=None, name='x_2')

cons_1 = scip.addCons(6 * x_1 + 8 * x_2 <= 10, name="cons_1")

scip.setObjective(2 * x_1 + 3 * x_2, sense="maximize")
scip.optimize()

print(scip.getObjVal())
print(scip.getVal(x_1))
print(scip.getVal(x_2))