n, nachalo, konec = map(int, input().split())
nachalo = nachalo - 1
konec = konec - 1

matr = []
for _ in range(n):
    matr.append(list(map(int, input().split())))

inf = 10**9
rasst = [inf] * n
pred = [-1] * n
posetili = [False] * n

rasst[nachalo] = 0

for _ in range(n):
    x = -1
    for i in range(n):
        if not posetili[i] and (x == -1 or rasst[i] < rasst[x]):
            x = i


    posetili[x] = True

    for tuda in range(n):
        if matr[x][tuda] != -1 and not posetili[tuda]:
            if rasst[x] + matr[x][tuda] < rasst[tuda]:
                rasst[tuda] = rasst[x] + matr[x][tuda]
                pred[tuda] = x

if rasst[konec] == inf:
    print(-1)
else:
    putb = []
    cur = konec
    while cur != -1:
        putb.append(cur + 1)
        cur = pred[cur]
    print(*putb[::-1])
