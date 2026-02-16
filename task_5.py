import os
import json

RESOURCE_DIR = "resources"
LIBRARY_FILE = os.path.join(RESOURCE_DIR, "library.json")
AVAILABLE_BOOKS_FILE = os.path.join(RESOURCE_DIR, "available_books.txt")

def load_library():
    if os.path.exists(LIBRARY_FILE):
        with open(LIBRARY_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    else:
        initial = [
            {"id": 1, "title": "1984", "author": "Джордж Оруэлл", "available": True},
            {"id": 2, "title": "Мастер и Маргарита", "author": "Михаил Булгаков", "available": False}
        ]
        save_library(initial)
        return initial

def save_library(books):
    with open(LIBRARY_FILE, "w", encoding="utf-8") as f:
        json.dump(books, f, ensure_ascii=False, indent=4)

def export_available_books(books):
    available = [b for b in books if b["available"]]
    with open(AVAILABLE_BOOKS_FILE, "w", encoding="utf-8") as f:
        for book in available:
            f.write(f"{book['id']}. {book['title']} — {book['author']}\n")
    print(f"Экспортировано {len(available)} доступных книг в {AVAILABLE_BOOKS_FILE}")

def view_all(books):
    if not books:
        print("Библиотека пуста.")
        return
    for book in books:
        status = "Доступна" if book["available"] else "Взята"
        print(f"[{book['id']}] {book['title']} — {book['author']} ({status})")

def search_books(books):
    query = input("Поиск по названию или автору: ").strip().lower()
    results = [
        b for b in books
        if query in b["title"].lower() or query in b["author"].lower()
    ]
    if results:
        for b in results:
            status = "Доступна" if b["available"] else "Взята"
            print(f"[{b['id']}] {b['title']} — {b['author']} ({status})")
    else:
        print("Ничего не найдено.")

def add_book(books):
    title = input("Название книги: ").strip()
    author = input("Автор: ").strip()
    new_id = max([b["id"] for b in books], default=0) + 1
    books.append({"id": new_id, "title": title, "author": author, "available": True})
    print(f"Книга добавлена с ID {new_id}.")

def update_status(books):
    try:
        book_id = int(input("Введите ID книги: "))
        book = next((b for b in books if b["id"] == book_id), None)
        if not book:
            print("Книга с таким ID не найдена.")
            return
        current = "доступна" if book["available"] else "взята"
        print(f"Текущий статус: {current}")
        new_status = input("Изменить на (взята/возвращена): ").strip().lower()
        if new_status == "взята":
            book["available"] = False
        elif new_status == "возвращена":
            book["available"] = True
        else:
            print("Неверный статус.")
            return
        print("Статус обновлён.")
    except ValueError:
        print("ID должен быть числом.")

def delete_book(books):
    try:
        book_id = int(input("Введите ID книги для удаления: "))
        book = next((b for b in books if b["id"] == book_id), None)
        if book:
            books.remove(book)
            print("Книга удалена.")
        else:
            print("Книга не найдена.")
    except ValueError:
        print("ID должен быть числом.")

def main():
    os.makedirs(RESOURCE_DIR, exist_ok=True)
    books = load_library()

    while True:
        print("\n--- Библиотека ---")
        print("1. Просмотр всех книг")
        print("2. Поиск по автору/названию")
        print("3. Добавить книгу")
        print("4. Изменить статус (взята/возвращена)")
        print("5. Удалить книгу по ID")
        print("6. Экспорт доступных книг в файл")
        print("7. Сохранить и выйти")
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            view_all(books)
        elif choice == "2":
            search_books(books)
        elif choice == "3":
            add_book(books)
        elif choice == "4":
            update_status(books)
        elif choice == "5":
            delete_book(books)
        elif choice == "6":
            export_available_books(books)
        elif choice == "7":
            save_library(books)
            print("Данные сохранены. До свидания!")
            break
        else:
            print("Неверный выбор.")

if __name__ == "__main__":
    main()