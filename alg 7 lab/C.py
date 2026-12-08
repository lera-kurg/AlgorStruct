# кол-во вершин, начало, конец
N, S, F = map(int, input().split())

mst = []

for i in range(N):
    mst.append(list(map(int, input().split())))

dist = [float('inf')]*N
vis = [0]*N
dist[S-1] = 0
pred = [-1]*N

# алгоритм дейкстра

for i in range(N):
    # пока не выбрана вершина для обработки
    v = -1

    # ищем необработанную вершины,
    # если вершина ещё не выбрана или 
    # расстояние до i вершины меньше чем до v
    # берём i-ую вершину
    for j in range(N):
        if vis[j] == 0:
            if v == -1 or dist[j] < dist[v]:
                v = j

    # если не ост необработан вершин или
    # ближайшая из них не достигнута
    if v == -1 or dist[v] == float('inf'):
        break

    # помечаем выбранную верину
    # (её кратчайшее расстояние уже найдено)
    vis[v] = 1
    
    # проверяем, есть ли путь от v в k вершины и обработана ли она
    # сравниваем ранее найденное расстояние с 
    # длиной пути до вершины k через вершину v
    for k in range(N):
        if mst[v][k] != -1 and vis[k] == 0:
            if dist[v] + mst[v][k] < dist[k]:
                dist[k] = dist[v] + mst[v][k]
                pred[k] = v
                

if dist[F-1] == float('inf'):
    print(-1)
else:

    # список пути нач с финиша
    path = [F-1]

    ver = pred[F-1]
    # запоминаем путь от конца до нач
    # у нач pred[start] = -1
    while ver != -1:
        path.append(ver)
        ver = pred[ver]

    path.reverse()
    print(*(i + 1 for i in path))