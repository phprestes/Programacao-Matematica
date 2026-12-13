from pyscipopt import Model, quicksum

scip = Model()
scip.hideOutput()

n = int(input())
m = int(input())

mapeia = {
    'R': 'C',
    'Z': 'I',
    'B': 'B'
}

t = input().split()
x = [scip.addVar(vtype=mapeia[ti], lb=0, name=f'x{j+1}') for j, ti in enumerate(t)]

c = list(map(float, input().split()))
b = list(map(float, input().split()))

mat = []
for i in range(m):
    mat.append(list(map(float, input().split())))
    
for i in range(m):
    scip.addCons(quicksum(mat[i][j] * x[j] for j in range(n)) <= b[i], name=f'row{i+1}')

scip.setObjective(quicksum(c[j] * x[j] for j in range(n)), sense='maximize')
scip.optimize()

status = scip.getStatus()
if status in ('infeasible', 'inforunbd'):
    print('INFACTÍVEL')
elif status == 'unbounded':
    print('ILIMITADO')
else:
    print(round(scip.getObjVal(), 2))
