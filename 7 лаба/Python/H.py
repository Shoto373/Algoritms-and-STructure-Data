n = int(input())

matr = []
for _ in range(n):
    matr.append(list(map(int, input().split())))

for k in range(n):
    for i in range(n):
        if matr[i][k] == 1:
            for j in range(n):
                if matr[k][j] == 1:
                    matr[i][j] = 1

for i in range(n):
    print(*matr[i])
