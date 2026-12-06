import heapq

n, k = map(int, input().split())

g = [[] for _ in range(n + 1)]
dliny = [[] for _ in range(n + 1)]
for _ in range(k):
    x0, x1, dlina = map(int, input().split())
    g[x0].append(x1)
    dliny[x0].append(dlina)
    g[x1].append(x0)
    dliny[x1].append(dlina)

nachalo, konec = map(int, input().split())

inf = 10**18
rasst = [inf] * (n + 1)
rasst[nachalo] = 0
heapp = [(0, nachalo)]

while heapp:
    d, x = heapq.heappop(heapp)
    if x == konec:
        break
    if d > rasst[x]:
        continue
    for i in range(len(g[x])):
        tuda = g[x][i]
        dlina = dliny[x][i]
        if rasst[x] + dlina < rasst[tuda]:
            rasst[tuda] = rasst[x] + dlina
            heapq.heappush(heapp, (rasst[tuda], tuda))

if rasst[konec] == inf:
    print(-1)
else:
    print(rasst[konec])
