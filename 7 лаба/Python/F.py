n, nachalo, konec = map(int, input().split())
nachalo = nachalo - 1
konec = konec - 1

matr = []
for _ in range(n):
    matr.append(list(map(int, input().split())))

inf = 10**12
for i in range(n):
    for j in range(n):
        if matr[i][j] == -1:
            matr[i][j] = inf

for k in range(n):
    for i in range(n):
        for j in range(n):
            if matr[i][k] + matr[k][j] < matr[i][j]:
                matr[i][j] = matr[i][k] + matr[k][j]

if matr[nachalo][konec] == inf:
    print(-1)
else:
    print(matr[nachalo][konec])
