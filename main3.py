
from functools import reduce

# База даних
books = [
    {"id": 1, "title": "Кобзар", "author": "Шевченко",
     "genre": "Поезія", "year": 1840, "available": True},
    {"id": 2, "title": "1984", "author": "Орвелл",
     "genre": "Фантастика", "year": 1949, "available": True},
    {"id": 3, "title": "Гаррі Поттер", "author": "Роулінг",
     "genre": "Фентезі", "year": 1997, "available": True}
]

readers = [
    {"id": 1, "name": "Андрій"},
    {"id": 2, "name": "Марія"}
]

loans = []


# Додавання та видалення книг
def add_book():
    books.append({
        "id": max([b["id"] for b in books], default=0) + 1,
        "title": input("Назва: "),
        "author": input("Автор: "),
        "genre": input("Жанр: "),
        "year": int(input("Рік: ")),
        "available": True
    })
    print("Книгу додано!")


def delete_book():
    book_id = int(input("ID книги: "))
    book = next((b for b in books if b["id"] == book_id), None)

    if book and book["available"]:
        books.remove(book)
        print("Книгу видалено!")
    else:
        print("Книгу не знайдено або вона видана!")


# Оновлення інформації
def update_book():
    book_id = int(input("ID книги: "))
    book = next((b for b in books if b["id"] == book_id), None)

    if book:
        book["title"] = input("Нова назва: ")
        book["author"] = input("Новий автор: ")
        print("Інформацію оновлено!")
    else:
        print("Книгу не знайдено!")


# Перегляд книг і читачів
def show_data():
    print("\nКНИГИ:")
    for b in books:
        print(b["id"], b["title"], b["author"],
              b["genre"], "Доступна" if b["available"] else "Видана")

    print("\nЧИТАЧІ:")
    for r in readers:
        print(r["id"], r["name"])


# Пошук і фільтрація
def search_book():
    query = input("Введіть назву або жанр: ").lower()
    result = list(filter(
        lambda b: query in b["title"].lower()
        or query in b["genre"].lower(), books
    ))

    for b in result:
        print(b["title"], b["author"])

    if not result:
        print("Нічого не знайдено!")


# Реєстрація читача
def add_reader():
    readers.append({
        "id": max([r["id"] for r in readers], default=0) + 1,
        "name": input("Ім'я читача: ")
    })
    print("Читача додано!")


# Видача та повернення книг
def issue_book():
    book_id = int(input("ID книги: "))
    reader_id = int(input("ID читача: "))

    book = next((b for b in books if b["id"] == book_id), None)
    reader = next((r for r in readers if r["id"] == reader_id), None)

    if book and reader and book["available"]:
        book["available"] = False
        loans.append({"book": book_id, "reader": reader_id})
        print("Книгу видано!")
    else:
        print("Помилка видачі!")


def return_book():
    book_id = int(input("ID книги: "))
    loan = next((l for l in loans if l["book"] == book_id), None)

    if loan:
        book = next(b for b in books if b["id"] == book_id)
        book["available"] = True
        loans.remove(loan)
        print("Книгу повернуто!")
    else:
        print("Видачу не знайдено!")


# Статистика та групування
def statistics():
    years = list(map(lambda b: b["year"], books))

    if years:
        print("Усього книг:", len(books))
        print("Доступних:", len(list(filter(
            lambda b: b["available"], books
        ))))
        print("Середній рік:", reduce(lambda a, b: a + b, years) / len(years))
        print("Найстаріша:", min(years))
        print("Найновіша:", max(years))
    else:
        print("Бібліотека порожня!")

    groups = {}
    for b in books:
        groups[b["genre"]] = groups.get(b["genre"], 0) + 1

    print("Книги за жанрами:", groups)
    print("Активних видач:", len(loans))


# Множини та словники
def collections():
    genres = {b["genre"] for b in books}
    preferred = {"Фентезі", "Роман"}

    print("Усі жанри:", genres)
    print("Об'єднання:", genres | preferred)
    print("Перетин:", genres & preferred)
    print("Різниця:", genres - preferred)

    # Індекс книг за авторами
    authors = {}
    for b in books:
        authors.setdefault(b["author"], []).append(b["title"])

    print("Індекс авторів:", authors)


# Сортування, зрізи та map/filter/reduce
def data_processing():
    titles = list(map(lambda b: b["title"], books))
    modern = list(filter(lambda b: b["year"] > 1950, books))
    total = reduce(lambda a, b: a + b, map(
        lambda b: b["year"], books
    ), 0)

    sorted_books = sorted(books, key=lambda b: b["year"])

    print("Назви книг:", titles)
    print("Книги після 1950 року:", modern)
    print("Сума років видання:", total)
    print("Перші дві книги:", sorted_books[:2])


# Головне меню
while True:
    print("""
    --- БІБЛІОТЕКА ---
    1. Показати книги та читачів
    2. Додати книгу
    3. Видалити книгу
    4. Оновити книгу
    5. Додати читача
    6. Видати книгу
    7. Повернути книгу
    8. Пошук книги
    9. Статистика та групування
    10. Множини та словники
    11. Обробка даних
    0. Вихід
    """)

    choice = input("Ваш вибір: ")

    if choice == "1":
        show_data()
    elif choice == "2":
        add_book()
    elif choice == "3":
        delete_book()
    elif choice == "4":
        update_book()
    elif choice == "5":
        add_reader()
    elif choice == "6":
        issue_book()
    elif choice == "7":
        return_book()
    elif choice == "8":
        search_book()
    elif choice == "9":
        statistics()
    elif choice == "10":
        collections()
    elif choice == "11":
        data_processing()
    elif choice == "0":
        print("Завершення роботи!")
        break
    else:
        print("Неправильний вибір!")
