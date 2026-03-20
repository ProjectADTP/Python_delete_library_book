YES = "yes"
NO = "no"

def book_list_view(current_library):
    if not current_library:
        print("Библиотека пуста!")
    else:
        print("В библиотеке имеются следующие книги: " + ", ".join(book for book in current_library.keys()))


def add_book(name, author, year, library):
    if not validate_book_data(name, author, year):
        return

    if name in library:
        if not can_update_info(name):
            print("Отменена изменений!")
            return
        else:
            library[name] = {"author": author, "year": year}
            print("Информация о книге обновлена!")
            return

    library[name] = {"author": author, "year": year}
    print(f"Книга '{name}' успешно добавлена в библиотеку!")

    return


def remove_book(book_name, library):
    if book_name in library:
        del library[book_name]

        print(f"Книга \"{book_name}\" успешно удалена из библиотеки!")
    else:
        print(f"Книги \"{book_name}\" нет в библиотеке!")


def can_update_info(name):
    while True:
        answer = input(
            f"Книга \"{name}\" уже имеется в библиотеке!\n"
            "Желаете обновить информацию о ней? (yes/no): "
        ).lower()
        if answer == YES:
            return True
        elif answer == NO:
            return False
        else:
            print("Введите корректный ответ(yes/no)")


def validate_book_data(name, author, year):
    if not isinstance(name, str) or not name.strip():
        print("Ошибка! Название должно быть строкой!")
        return False

    if not isinstance(author, str) or not author.strip():
        print("Ошибка! Автор должен быть строкой!")
        return False

    if not isinstance(year, int) or year < 0:
        print("Ошибка! Год должен быть положительным числом!")
        return False

    return True


def get_library():
    library = {
        "Преступление и наказание": {
            "author": "Фёдор Достоевский",
            "year": 1866,
            "available": True,
        },
        "Война и мир": {
            "author": "Лев Толстой",
            "year": 1869,
            "available": True,
        },
        "Мастер и Маргарита": {
            "author": "Михаил Булгаков",
            "year": 1967,
            "available": False,
        },
        "1984": {
            "author": "Джордж Оруэлл",
            "year": 1949,
            "available": True,
        },
        "Гарри Поттер и философский камень": {
            "author": "Дж. К. Роулинг",
            "year": 1997,
            "available": True,
        },
        "Властелин колец": {
            "author": "Дж. Р. Р. Толкин",
            "year": 1954,
            "available": False,
        },
    }

    return library


def program():
    library = get_library()
    book_list_view(library)

    add_book("Гарри Поттер и философский камень", "Дж. К. Роулинг", 1111, library)
    book_list_view(library)

    add_book("Гарри Поттер и Тайная комната", "Дж. К. Роулинг", 1998, library)
    book_list_view(library)

    remove_book("Абоба", library)
    remove_book("Гарри Поттер и Тайная комната", library)
    book_list_view(library)

program()