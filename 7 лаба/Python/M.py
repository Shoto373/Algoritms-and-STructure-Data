from heapq import heappush, heappop

n, m = map(int, input().split())

g = [[] for _ in range(n + 1)]
for _ in range(m):
    x0, x1, vremya, max_ves = map(int, input().split())
    g[x0].append((x1, vremya, max_ves))
    g[x1].append((x0, vremya, max_ves))

def mozhno(kruzhek):
    ves_gruza = 3000000 + kruzhek * 100
    inf = 1441
    rasst = [inf] * (n + 1)
    rasst[1] = 0
    heapp = [(0, 1)]

    while heapp:
        rasst_x, x = heappop(heapp)
        if x == n:
            break
        if rasst_x > rasst[x]:
            continue
        for tuda, vremya, max_ves in g[x]:
            if max_ves >= ves_gruza and rasst[x] + vremya < rasst[tuda]:
                rasst[tuda] = rasst[x] + vremya
                if rasst[tuda] <= 1440:
                    heappush(heapp, (rasst[tuda], tuda))

    return rasst[n] <= 1440

l = -1
r = 10000000
kruzhek = 0

while l <= r:
    mid = (l + r) // 2
    if mozhno(mid):
        kruzhek = mid
        l = mid + 1
    else:
        r = mid - 1

print(kruzhek)