def total_salary(path):
    try:
        with open(path, encoding="utf-8") as f:
            salaries = []
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(',')
                if len(parts) != 2:
                    print(f"Пропускаємо некоректний рядок: {line!r}")
                    continue
                try:
                    salaries.append(int(parts[1]))
                except ValueError:
                    print(f"Некоректне значення зарплати у рядку: {line!r}")

        if not salaries:
            return (0, 0)

        total = sum(salaries)
        average = total // len(salaries)
        return (total, average)

    except FileNotFoundError:
        print(f"Файл не знайдено: {path!r}")
        return (0, 0)
    except OSError as e:
        print(f"Помилка при читанні файлу: {e}")
        return (0, 0)


if __name__ == "__main__":
    total, average = total_salary("texthw1.txt")
    print(f"Загальна сума заробітної плати: {total}, Середня заробітна плата: {average}")