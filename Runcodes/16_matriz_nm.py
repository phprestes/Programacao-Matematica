from pyscipopt import Model, quicksum

n = int(input())
m = int(input())
mat = []

for i in range(m):
    mat.append(list(map(float, input().split())))

scip = Model()
scip.hideOutput()

x = [scip.addVar(vtype='C', lb=0, name=f'x{j+1}') for j in range(n)]

for i in range(m):
    scip.addCons(quicksum(mat[i][j] * x[j] for j in range(n)) <= 10, name=f'row{i+1}')

scip.setObjective(quicksum(x[j] for j in range(n)), sense='maximize')
scip.optimize()

status = scip.getStatus()
if status in ('infeasible', 'inforunbd'):
    print('INFACTÍVEL')
elif status == 'unbounded':
    print('ILIMITADO')
else:
    print(round(scip.getObjVal(), 2))
