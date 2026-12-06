n = int(input())
cena = list(map(int, input().split()))
m = int(input())

g = [[] for _ in range(n)]
for _ in range(m):
    x0, x1 = map(int, input().split())
    x0 = x0 - 1
    x1 = x1 - 1
    g[x0].append(x1)
    g[x1].append(x0)

inf = 10**9
rasst = [inf] * n
posetili = [False] * n

rasst[0] = 0

for _ in range(n):
    x = -1
    for i in range(n):
        if not posetili[i] and (x == -1 or rasst[i] < rasst[x]):
            x = i


    posetili[x] = True

    for tuda in g[x]:
        if not posetili[tuda]:
            if rasst[x] + cena[x] < rasst[tuda]:
                rasst[tuda] = rasst[x] + cena[x]

if rasst[n - 1] == inf:
    print(-1)
else:
    print(rasst[n - 1])
