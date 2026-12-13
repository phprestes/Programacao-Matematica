from pyscipopt import Model

m = int(input())
mat = []

for i in range(m):
    mat.append(list(map(float, input().split())))

scip = Model()
scip.hideOutput()

x1 = scip.addVar(vtype='C', lb=0, name='x1')
x2 = scip.addVar(vtype='C', lb=0, name='x2')
x3 = scip.addVar(vtype='I', lb=0, name='x3')

for i in range(m):
    scip.addCons(mat[i][0] * x1 + mat[i][1] * x2 + mat[i][2] * x3 <= 0, name=f'row{i+1}')

scip.setObjective(10 * x1 + 5 * x2 + x3, sense='maximize')
scip.optimize()

status = scip.getStatus()
if status in ('infeasible', 'inforunbd'):
    print('INFACTÍVEL')
elif status in ('unbounded'):
    print('ILIMITADO')
else:
    print(round(scip.getObjVal(), 2))
