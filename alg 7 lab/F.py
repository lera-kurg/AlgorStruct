# кол-во вершин, нач и конеч вершины
n, s, t = map(int, input().split())

dist = []

for i in range(n):
    dist.append(list(map(int, input().split())))

# Заменяем отсутствие ребра на бесконечность
for i in range(n):
    for j in range(n):
        if dist[i][j] == -1:
            dist[i][j] = float('inf')

# Алгоритм Флойда 
for k in range(n):
    # Начальная вершина пути
    for i in range(n):
        # Конечная вершина пути
        for j in range(n):
            # Проверяем путь через промежуточную вершину k
            if dist[i][k] + dist[k][j] < dist[i][j]:
                dist[i][j] = dist[i][k] + dist[k][j]

# Выводим кратчайшее расстояние
if dist[s - 1][t - 1] == float('inf'):
    print(-1)
else:
    print(dist[s - 1][t - 1])
