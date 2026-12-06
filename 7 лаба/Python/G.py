n = int(input())

matr = []
for _ in range(n):
    matr.append(list(map(int, input().split())))

for k in range(n):
    for i in range(n):
        for j in range(n):
            if matr[i][k] + matr[k][j] < matr[i][j]:
                matr[i][j] = matr[i][k] + matr[k][j]

cycl = False
for i in range(n):
    if matr[i][i] < 0:
        cycl = True
        break

if cycl:
    print(-1)
else:
    min_putb = 10**18
    for i in range(n):
        for j in range(n):
            if i != j and matr[i][j] < min_putb:
                min_putb = matr[i][j]
    print(min_putb)
