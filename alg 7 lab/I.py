# кол-во зданий, дорог
n, m = map(int, input().split())

dist = [[float('inf')] * n for _ in range(n)]

for i in range(n):
    dist[i][i] = 0

# Считываем дороги
for i in range(m):
    # здания, с к-ых нач и заканч дорога, длина дороги
    a, b, w = map(int, input().split())

    dist[a-1][b-1] = min(dist[a-1][b-1], w)
    dist[b-1][a-1] = min(dist[b-1][a-1], w)

# Алгоритм Флойда 
for k in range(n):
    for i in range(n):
        for j in range(n):
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

# Ищем здание с минимальным максимальным расстоянием
answer = 1
best = float('inf')

for i in range(n):
    c_max = max(dist[i])

    if c_max < best:
        best = c_max
        answer = i + 1

print(answer)
