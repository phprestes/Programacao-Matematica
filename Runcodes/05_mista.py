from pyscipopt import Model

scip = Model()
scip.hideOutput()

x_1 = scip.addVar(vtype='C', lb=0, ub=None, name='x_1')
x_2 = scip.addVar(vtype='I', lb=0, ub=None, name='x_2')

cons_1 = scip.addCons(9 * x_1 + 5 * x_2 <= 45, name="cons_1")
cons_2 = scip.addCons(-4 * x_1 + 5 * x_2 <= 5, name="cons_2")
scip.setObjective(10 * x_1 + 6 * x_2, sense="maximize")
scip.optimize()

print(f"{scip.getObjVal():.2f}")
print(f"{scip.getVal(x_1):.2f}")
print(f"{scip.getVal(x_2):.1f}")