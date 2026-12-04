FREE = "Вільне вікно"
groups = ["ІПЗ-21", "ІПЗ-22", "КН-21"]
days = ["Пн", "Вт", "Ср", "Чт", "Пт"]

# Масив [3][5][4] (Групи × Дні × Пари)
sched = [[[FREE] * 4 for _ in range(5)] for _ in range(3)]

# Заповнюємо тестові пари
sched[0][0] = ["Алгоритми", "Математика", "ООП", "БД"]  # 4 пари
sched[0][2] = ["ООП", FREE, "Англійська", FREE]         # є вікно на 2-й парі
sched[1][0][0] = "Алгоритми"                            # потік з ІПЗ-21
sched[2][0][0] = "Алгоритми"                            # потік з ІПЗ-21

g = 0  # Обрана група (ІПЗ-21)

# 1. День із найбільшим навантаженням
heaviest = max(range(5), key=lambda d: sum(s != FREE for s in sched[g][d]))
print(f"Найбільше пар ({groups[g]}): {days[heaviest]}")

# 2. Дні з «вікнами»
gap_days = [
    days[d] for d in range(5)
    if FREE in "".join(sched[g][d]).strip(FREE)  # вікно всередині між першою і останньою парою
]
# Більш точний варіант для списку слів:
gap_days = []
for d in range(5):
    busy = [p for p, s in enumerate(sched[g][d]) if s != FREE]
    if busy and any(sched[g][d][p] == FREE for p in range(busy[0], busy[-1])):
        gap_days.append(days[d])
print(f"Дні з вікнами ({groups[g]}):", gap_days)

# 3. Перевірка потокових занять
for d in range(5):
    for p in range(4):
        subs = [sched[gr][d][p] for gr in range(3) if sched[gr][d][p] != FREE]
        for s in set(subs):
            if subs.count(s) > 1:
                print(f"Потік: {days[d]}, {p+1} пара — {s}")
