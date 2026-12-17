from functools import reduce

# ==========================================
# 1. НАБІР ДАНИХ
# ==========================================

inventory = [
    {"name": "Срібний меч", "category": "Зброя", "price": 1200, "quantity": 1},
    {"name": "Сталевий меч", "category": "Зброя", "price": 800, "quantity": 1},
    {"name": "Відьмацький арбалет", "category": "Зброя", "price": 650, "quantity": 1},
    {"name": "Шкіряна броня", "category": "Броня", "price": 900, "quantity": 1},
    {"name": "Важкий обладунок", "category": "Броня", "price": 1500, "quantity": 1},
    {"name": "Рукавиці", "category": "Броня", "price": 250, "quantity": 2},
    {"name": "Зілля Ластівка", "category": "Зілля", "price": 80, "quantity": 5},
    {"name": "Зілля Грім", "category": "Зілля", "price": 100, "quantity": 3},
    {"name": "Біла рафардка", "category": "Зілля", "price": 120, "quantity": 2},
    {"name": "Кішка", "category": "Зілля", "price": 60, "quantity": 4},
    {"name": "Ластівчина трава", "category": "Інгредієнти", "price": 25, "quantity": 10},
    {"name": "Вербена", "category": "Інгредієнти", "price": 30, "quantity": 8},
    {"name": "Пелюстки чемериці", "category": "Інгредієнти", "price": 20, "quantity": 12},
    {"name": "Мандрагора", "category": "Інгредієнти", "price": 90, "quantity": 3},
    {"name": "Вовча шкура", "category": "Матеріали", "price": 150, "quantity": 2},
    {"name": "Залізна руда", "category": "Матеріали", "price": 50, "quantity": 15},
    {"name": "Шкіра чудовиська", "category": "Матеріали", "price": 200, "quantity": 4},
    {"name": "Ремонтний набір", "category": "Інструменти", "price": 110, "quantity": 2},
    {"name": "Смолоскип", "category": "Інструменти", "price": 15, "quantity": 6},
    {"name": "Ключ від скрині", "category": "Інструменти", "price": 40, "quantity": 1}
]


# ==========================================
# 2. ЗВИЧАЙНІ ФУНКЦІЇ
# ==========================================

# Функція виведення всіх предметів
def show_inventory():
    print("\n========== ІНВЕНТАР ==========")

    for item in inventory:
        print(
            f"{item['name']} | "
            f"{item['category']} | "
            f"Ціна: {item['price']} | "
            f"Кількість: {item['quantity']}"
        )


# Функція пошуку предмета за назвою
def search_item(name):
    for item in inventory:
        if item["name"].lower() == name.lower():
            return item

    return None


# ==========================================
# 3. ФУНКЦІЯ З ПАРАМЕТРОМ ЗА ЗАМОВЧУВАННЯМ
# ==========================================

# Пошук предметів дорожчих за вказану ціну
def find_expensive_items(min_price=100):
    return [
        item for item in inventory
        if item["price"] >= min_price
    ]


# ==========================================
# 4. ФУНКЦІЯ ЗІ ЗМІННОЮ КІЛЬКІСТЮ АРГУМЕНТІВ
# ==========================================

# Обчислення загальної вартості придбаних предметів
def calculate_purchase(*prices):
    return sum(prices)


# ==========================================
# 5. ЛЯМБДА-ФУНКЦІЇ
# ==========================================

# Сортування предметів за ціною
sort_by_price = lambda item: item["price"]

# Обчислення повної вартості предметів з урахуванням кількості
item_total_value = lambda item: item["price"] * item["quantity"]


# ==========================================
# 6. РЕКУРСИВНА ФУНКЦІЯ
# ==========================================

# Підрахунок загальної вартості інвентарю рекурсивно
def recursive_total(items, index=0):
    if index >= len(items):
        return 0

    current_value = (
        items[index]["price"] * items[index]["quantity"]
    )

    return current_value + recursive_total(items, index + 1)


# ==========================================
# 7. ФУНКЦІОНАЛЬНЕ ПРОГРАМУВАННЯ
# ==========================================

# map() - отримання назв усіх предметів
def get_item_names():
    return list(map(lambda item: item["name"], inventory))


# filter() - пошук предметів певної категорії
def filter_by_category(category):
    return list(
        filter(
            lambda item: item["category"].lower() == category.lower(),
            inventory
        )
    )


# reduce() - обчислення загальної кількості предметів
def count_all_items():
    return reduce(
        lambda total, item: total + item["quantity"],
        inventory,
        0
    )


# Власна функція вищого порядку
def apply_operation(items, operation):
    return list(map(operation, items))


# ==========================================
# 8. ДОДАТКОВІ ФУНКЦІЇ ДЛЯ МЕНЮ
# ==========================================

def print_items(items):
    if not items:
        print("Предметів не знайдено.")
        return

    for item in items:
        print(
            f"{item['name']} | "
            f"{item['category']} | "
            f"Ціна: {item['price']} | "
            f"Кількість: {item['quantity']}"
        )


def add_item():
    name = input("Назва предмета: ").strip()

    if not name or search_item(name):
        print("Помилка: назва порожня або такий предмет вже існує.")
        return

    category = input("Категорія: ").strip()

    if not category:
        print("Помилка: категорія не може бути порожньою.")
        return

    try:
        price = int(input("Ціна: "))
        quantity = int(input("Кількість: "))

        if price <= 0 or quantity <= 0:
            print("Ціна та кількість повинні бути більшими за нуль.")
            return

    except ValueError:
        print("Помилка: потрібно вводити цілі числа.")
        return

    inventory.append({
        "name": name,
        "category": category,
        "price": price,
        "quantity": quantity
    })

    print("Предмет успішно додано!")


# ==========================================
# 9. ГОЛОВНЕ МЕНЮ ПРОГРАМИ
# ==========================================

def main():
    while True:
        print("\n========== ВІДЬМАК: ІНВЕНТАР ==========")
        print("1. Переглянути інвентар")
        print("2. Знайти предмет")
        print("3. Показати дорогі предмети")
        print("4. Розрахувати вартість покупки")
        print("5. Обчислити загальну вартість інвентарю")
        print("6. Показати назви всіх предметів")
        print("7. Фільтрація за категорією")
        print("8. Порахувати кількість предметів")
        print("9. Сортувати предмети за ціною")
        print("10. Додати новий предмет")
        print("11. Рекурсивний підрахунок вартості")
        print("0. Вийти")

        choice = input("Оберіть дію: ").strip()

        try:
            if choice == "1":
                show_inventory()

            elif choice == "2":
                name = input("Введіть назву предмета: ").strip()
                item = search_item(name)

                if item:
                    print_items([item])
                else:
                    print("Предмет не знайдено.")

            elif choice == "3":
                price = input(
                    "Мінімальна ціна (Enter = 100): "
                ).strip()

                min_price = 100 if price == "" else int(price)

                if min_price < 0:
                    raise ValueError

                print_items(find_expensive_items(min_price))

            elif choice == "4":
                prices = input(
                    "Введіть ціни через пробіл: "
                ).split()

                if not prices:
                    print("Список цін порожній.")
                    continue

                values = [int(price) for price in prices]

                if any(price < 0 for price in values):
                    raise ValueError

                print("Загальна вартість:", calculate_purchase(*values))

            elif choice == "5":
                total = recursive_total(inventory)
                print("Вартість інвентарю:", total, "крон")

            elif choice == "6":
                print("\nНазви предметів:")
                for name in get_item_names():
                    print("-", name)

            elif choice == "7":
                category = input("Введіть категорію: ").strip()
                print_items(filter_by_category(category))

            elif choice == "8":
                print("Загальна кількість предметів:", count_all_items())

            elif choice == "9":
                sorted_items = sorted(inventory, key=sort_by_price)
                print_items(sorted_items)

            elif choice == "10":
                add_item()

            elif choice == "11":
                total = apply_operation(
                    inventory,
                    item_total_value
                )
                print("Вартість кожної позиції:", total)
                print("Загальна вартість:", sum(total), "крон")

            elif choice == "0":
                print("До зустрічі, відьмаче!")
                break

            else:
                print("Невірний пункт меню.")

        except ValueError:
            print("Помилка: введіть коректні числові дані.")


if __name__ == "__main__":
    main()