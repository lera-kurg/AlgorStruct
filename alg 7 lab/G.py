# кол-во вершин
n = int(input())

dist = []

for i in range(n):
    dist.append(list(map(int, input().split())))

# Алгоритм Флойда
for k in range(n):
    for i in range(n):
        for j in range(n):

            # Проверяем путь через промежуточную вершину k
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

# Проверяем наличие отрицательного цикла
f = 1
# Ищем минимальное расстояние между разными вершинами
answer = float('inf')

for i in range(n):
    for j in range(n):
        if i == j:
            if dist[i][j] < 0:
                print(-1)
                f = 0
                break
        elif dist[i][j] < answer:
            answer = dist[i][j]
    if not f:
        break
if f:
    print(answer)
