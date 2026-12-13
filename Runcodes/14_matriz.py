from pyscipopt import Model

a11, a12, a13 = map(float, input().split())
a21, a22, a23 = map(float, input().split())

scip = Model()
scip.hideOutput()

x1 = scip.addVar(vtype='C', lb=0, name='x1')
x2 = scip.addVar(vtype='C', lb=0, name='x2')
x3 = scip.addVar(vtype='I', lb=0, name='x3')

scip.addCons(a11 * x1 + a12 * x2 + a13 * x3 <= 8, name='row1')
scip.addCons(a21 * x1 + a22 * x2 + a23 * x3 >= 1, name='row2')

scip.setObjective(x1 - 0.99 * x2 + 1.01 * x3, sense='maximize')
scip.optimize()

status = scip.getStatus()
if status in ('infeasible', 'inforunbd'):
    print('INFACTÍVEL')
elif status in ('unbounded'):
    print('ILIMITADO')
else:
    print(round(scip.getObjVal(), 2))
