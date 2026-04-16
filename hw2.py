def get_cats_info(path):
    try:
        with open(path, encoding="utf-8") as f:
            cats_info = []
            for line in f:
                line = line.strip()
                if not line:
                    continue
                parts = line.split(',')
                if len(parts) != 3:
                    print(f"Пропускаємо некоректний рядок: {line!r}")
                    continue
                cat_id, name, age = parts
                cats_info.append({"id": cat_id, "name": name, "age": age})
            return cats_info

    except FileNotFoundError:
        print(f"Файл не знайдено: {path!r}")
        return []
    except OSError as e:
        print(f"Помилка при читанні файлу: {e}")
        return []


if __name__ == "__main__":
    cats = get_cats_info("texthw2.txt")
    for cat in cats:
        print(cat)