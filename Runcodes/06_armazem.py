from pyscipopt import Model, quicksum

custo = [50, 32, 28, 36]
capacidade = [35, 28, 22, 28]
custo_transporte = [[2, 5, 1, 2, 5], [4, 4, 9, 1, 4], [1, 8, 5, 6, 2], [7, 1, 2, 1, 8]]
demanda = [14, 12, 10, 12, 8]

scip = Model()
scip.hideOutput()

x = []
y = []

for i in range(len(custo)):
    y_i = scip.addVar(vtype='B', lb=0, ub=None, name=f'y_{chr(i + ord('A'))}')
    y.append(y_i)

for i in range(len(custo)):
    x.append([])
    for j in range(len(demanda)):
        x_ij = scip.addVar(vtype='C', lb=0, ub=None, name=f'x_{chr(i + ord('A'))}{chr(j + ord('a'))}')
        x[i].append(x_ij)

scip.setObjective(
    quicksum(custo[i] * y[i] for i in range(len(custo)))
    + quicksum(
        custo_transporte[i][j] * x[i][j]
        for i in range(len(custo))
        for j in range(len(demanda))
    ),
    sense="minimize"
)

for j in range(len(demanda)):
    scip.addCons(
        quicksum(x[i][j] for i in range(len(custo))) >= demanda[j],
        name=f"demanda_{chr(j + ord('a'))}"
    )

for i in range(len(custo)):
    scip.addCons(
        quicksum(x[i][j] for j in range(len(demanda))) <= capacidade[i] * y[i],
        name=f"capacidade_{chr(i + ord('A'))}"
    )

scip.optimize()
print(scip.getObjVal())