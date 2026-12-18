grades = []
bad_lines = 0

try:
    with open("grades.txt", encoding="utf-8") as file:
        for line in file:
            try:
                grades.append(float(line))
            except ValueError:
                bad_lines += 1
except FileNotFoundError:
    print("Файл grades.txt не знайдено")
else:
    print("Пропущено некоректних рядків:", bad_lines)
    if grades:
        print("Середній бал:", round(sum(grades) / len(grades), 2))
    else:
        print("Немає жодної оцінки")