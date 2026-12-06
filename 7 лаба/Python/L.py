n, m, kol = map(int, input().split())

inf = -10**50
matr = [[inf] * (n + 1) for _ in range(n + 1)]
sled = [[-1] * (n + 1) for _ in range(n + 1)]
reisy = [[-1] * (n + 1) for _ in range(n + 1)]

for i in range(1, n + 1):
    matr[i][i] = 0

for i in range(1, m + 1):
    x0, x1, ves = map(int, input().split())
    if ves > matr[x0][x1]:
        matr[x0][x1] = ves
        sled[x0][x1] = x1
        reisy[x0][x1] = i

goroda = list(map(int, input().split()))
while len(goroda) < kol:
    goroda.extend(map(int, input().split()))

for k in range(1, n + 1):
    for i in range(1, n + 1):
        if matr[i][k] == inf:
            continue
        for j in range(1, n + 1):
            if matr[k][j] == inf:
                continue
            if matr[i][k] + matr[k][j] > matr[i][j]:
                matr[i][j] = matr[i][k] + matr[k][j]
                sled[i][j] = sled[i][k]

cycl = False
for i in range(kol - 1):
    otkuda = goroda[i]
    kuda = goroda[i + 1]
    for x in range(1, n + 1):
        if matr[otkuda][x] != inf and matr[x][kuda] != inf and matr[x][x] > 0:
            cycl = True
            break
    if cycl:
        break

if cycl:
    print("infinitely kind")
else:
    putb = []
    for i in range(kol - 1):
        cur = goroda[i]
        kuda = goroda[i + 1]
        while cur != kuda:
            tuda = sled[cur][kuda]
            putb.append(reisy[cur][tuda])
            cur = tuda
    
    print(len(putb))
    print(*putb)
