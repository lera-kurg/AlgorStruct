# кол-во вершин
n = int(input())

mat = []

for i in range(n):
    mat.append(list(map(int, input().split())))

# Алгоритм Флойда
for k in range(n):
    for i in range(n):
        for j in range(n):

            # Если существует путь из i в k
            # и путь из k в j
            if mat[i][k] == 1 and mat[k][j] == 1:

                # Значит, существует путь из i в j
                mat[i][j] = 1

# Выводим матрицу транзитивного замыкания
for i in range(n):
    print(*mat[i])
