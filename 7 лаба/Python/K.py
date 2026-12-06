n, konec = map(int, input().split())
nachalo = 0
konec = konec - 1

m = int(input())

g = [[] for _ in range(n)]
for _ in range(m):
    a = list(map(int, input().split()))
    while len(a) < 2 * a[0]:
        a.extend(map(int, input().split()))
    k = a[0]
    for i in range(k - 1):
        x0 = a[1 + 2 * i] - 1
        t1 = a[2 + 2 * i]
        x1 = a[3 + 2 * i] - 1
        t2 = a[4 + 2 * i]
        g[x0].append((x1, t1, t2))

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
