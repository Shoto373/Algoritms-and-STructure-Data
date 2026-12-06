n, m = map(int, input().split())

inf = 10**9
matr = [[inf] * n for _ in range(n)]
for i in range(n):
    matr[i][i] = 0

for _ in range(m):
    x0, x1, dlina = map(int, input().split())
    x0 = x0 - 1
    x1 = x1 - 1
    if dlina < matr[x0][x1]:
        matr[x0][x1] = dlina
        matr[x1][x0] = dlina

for k in range(n):
    for i in range(n):
        for j in range(n):
            if matr[i][k] + matr[k][j] < matr[i][j]:
                matr[i][j] = matr[i][k] + matr[k][j]

zdanie = 1
min_rasst = 10**12

for i in range(n):
    maxx = 0
    for j in range(n):
        if matr[i][j] > maxx:
            maxx = matr[i][j]
    if maxx < min_rasst:
        min_rasst = maxx
        zdanie = i + 1

print(zdanie)
