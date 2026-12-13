from pyscipopt import Model

scip = Model()
scip.hideOutput()

x_1 = scip.addVar(vtype='C', lb=0, ub=None, name='x_1')
x_2 = scip.addVar(vtype='C', lb=0, ub=None, name='x_2')

cons_1 = scip.addCons(x_1 + x_2 <= 4, name="cons_1")
cons_2 = scip.addCons(x_1 <= 2, name="cons_2")
cons_3 = scip.addCons(x_2 <= 3, name="cons_3")

scip.setObjective(x_1 + 2 * x_2, sense="maximize")
scip.optimize()

print(scip.getObjVal())