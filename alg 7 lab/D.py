# n стоимостей бензина
n = int(input())

price = list(map(int, input().split()))

# кол-во дорог
m = int(input())

# города, которые соеденены дорогой
g = [[] for _ in range(n)]

for i in range(m):
    a, b = map(int, input().split())

    g[a - 1].append(b - 1)
    g[b - 1].append(a - 1)

dist = [float('inf')]*n
vis = [0]*n

# Начальная стоимость поездки равна нулю
dist[0] = 0

for i in range(n):
    # пока не выбрана вершина для обработки
    v = -1

    # ищем необработанную город,
    # если город ещё не выбран или 
    # стоимость  i города меньше чем у v
    # берём i-ый город
    for j in range(n):
        if vis[j] == 0:
            if v == -1 or dist[j] < dist[v]:
                v = j

    # если не ост необработан городов или
    # ближайш из них не достигнут
    if v == -1 or dist[v] == float('inf'):
        break

    # помечаем выбран город
    vis[v] = 1
    
    # Перебираем города, соединённые дорогой с v
    # Покупаем бензин в городе v
    for k in g[v]:
        if vis[k] == 0:
            if dist[v] + price[v] < dist[k]:
                dist[k] = dist[v] + price[v]

if dist[n-1] == float('inf'):
    print(-1)
else:
    print(dist[n-1])