from pyscipopt import Model

c = float(input())

scip = Model()
scip.hideOutput()

x_1 = scip.addVar(vtype='C', lb=0, ub=None, name='x_1')
x_2 = scip.addVar(vtype='I', lb=0, ub=None, name='x_2')

cons_1 = scip.addCons(5 * x_1 + x_2 <= 100, name="cons_1")
cons_2 = scip.addCons(x_1 - x_2 <= 15, name="cons_2")
cons_3 = scip.addCons(-x_1 + 12 * x_2 <= 225, name="cons_3")
cons_4 = scip.addCons(x_1 + x_2 >= 10, name="cons_4")
cons_5 = scip.addCons(x_1 <= 20, name="cons_5")
cons_6 = scip.addCons(x_2 <= 20, name="cons_6")

scip.setObjective(c ** 2 * x_1 + c * x_2, sense="minimize")
scip.optimize()

print(round(scip.getObjVal(), 2))
print(round(scip.getVal(x_1), 2))
print(round(scip.getVal(x_2), 2))
