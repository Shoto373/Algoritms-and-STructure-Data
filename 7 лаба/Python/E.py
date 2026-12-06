n = int(input())
nachalo, konec = map(int, input().split())
nachalo = nachalo - 1
konec = konec - 1

r = int(input())

g = [[] for _ in range(n)]
for _ in range(r):
    x0, t1, x1, t2 = map(int, input().split())
    g[x0 - 1].append((x1 - 1, t1, t2))

inf = 10**18
rasst = [inf] * n
posetili = [False] * n

rasst[nachalo] = 0

for _ in range(n):
    x = -1
    for i in range(n):
        if not posetili[i] and (x == -1 or rasst[i] < rasst[x]):
            x = i

    posetili[x] = True

    for tuda, t1, t2 in g[x]:
        if not posetili[tuda] and t1 >= rasst[x]:
            if t2 < rasst[tuda]:
                rasst[tuda] = t2

if rasst[konec] == inf:
    print(-1)
else:
    print(rasst[konec])
