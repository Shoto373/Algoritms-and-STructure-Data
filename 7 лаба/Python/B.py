import heapq

num = int(input())
inf = 2009000999

for _ in range(num):
    line = input().split()
    while not line:
        line = input().split()
    n, m = map(int, line)

    g = [[] for _ in range(n)]
    dliny = [[] for _ in range(n)]
    for _ in range(m):
        x0, x1, dlina = map(int, input().split())
        g[x0].append(x1)
        dliny[x0].append(dlina)
        g[x1].append(x0)
        dliny[x1].append(dlina)

    nachalo = int(input())

    rasst = [inf] * n
    rasst[nachalo] = 0
    heapp = [(0, nachalo)]

    while heapp:
        d, x = heapq.heappop(heapp)
        if d > rasst[x]:
            continue
        for i in range(len(g[x])):
            tuda = g[x][i]
            dlina = dliny[x][i]
            if rasst[x] + dlina < rasst[tuda]:
                rasst[tuda] = rasst[x] + dlina
                heapq.heappush(heapp, (rasst[tuda], tuda))

    print(  *rasst)
    
