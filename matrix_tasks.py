import random

# Підготовка: генерація та виведення матриці
def gen_matrix(m, n, a, b):
    return [[random.randint(a, b) for _ in range(n)] for _ in range(m)]

def show_matrix(mat):
    if not mat or not mat[0]:
        return print("Порожня матриця")
    print("\t" + "\t".join(f"стовпець {j+1}" for j in range(len(mat[0]))))
    for i, row in enumerate(mat):
        vals = "\t".join(f"{x:.1f}" if isinstance(x, float) else str(x) for x in row)
        print(f"рядок {i+1}\t{vals}")

# 1. Відняти середнє арифметичне кожного рядка
def sub_row_avg(mat):
    return [[x - sum(row) / len(row) for x in row] for row in mat]

# 2. Циклічний зсув на k вправо та на k догори
def shift(mat, k):
    r, c = len(mat), len(mat[0])
    return [[mat[(i + k) % r][(j - k) % c] for j in range(c)] for i in range(r)]

# 3. Видалити рядки та стовпці з максимальними елементами
def remove_max(mat):
    mx = max(max(row) for row in mat)
    bad_r = {i for i, row in enumerate(mat) for x in row if x == mx}
    bad_c = {j for row in mat for j, x in enumerate(row) if x == mx}
    return [[x for j, x in enumerate(row) if j not in bad_c] for i, row in enumerate(mat) if i not in bad_r]

# 4. Обертання квадратної матриці на 90° за годинниковою стрілкою (in-place)
def rotate_90(mat):
    n = len(mat)
    for i in range(n):
        for j in range(i + 1, n):
            mat[i][j], mat[j][i] = mat[j][i], mat[i][j]
    for row in mat:
        row.reverse()

# Перевірка
M = gen_matrix(4, 4, 1, 9)
print("Початкова:")
show_matrix(M)

print("\n1. Мінус середнє:")
show_matrix(sub_row_avg(M))

print("\n2. Зсув на 1 вправо і догори:")
show_matrix(shift(M, 1))

print("\n3. Без рядків/стовпців з максимумом:")
show_matrix(remove_max(M))

rotate_90(M)
print("\n4. Поворот на 90° (in-place):")
show_matrix(M)
