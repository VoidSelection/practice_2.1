import os
import csv

RESOURCE_DIR = "resources"
CSV_FILE = os.path.join(RESOURCE_DIR, "products.csv")

def load_products():
    products = []
    if os.path.exists(CSV_FILE):
        with open(CSV_FILE, "r", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                products.append({
                    "Название": row["Название"].strip(),
                    "Цена": int(row["Цена"]),
                    "Количество": int(row["Количество"])
                })
    else:
        initial = [
            {"Название": "Яблоки", "Цена": 100, "Количество": 50},
            {"Название": "Бананы", "Цена": 80, "Количество": 30},
            {"Название": "Молоко", "Цена": 120, "Количество": 20},
            {"Название": "Хлеб", "Цена": 40, "Количество": 100}
        ]
        save_products(initial)
        return initial
    return products

def save_products(products):
    with open(CSV_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["Название", "Цена", "Количество"])
        writer.writeheader()
        writer.writerows(products)

def add_product(products):
    name = input("Введите название товара: ").strip()
    try:
        price = int(input("Введите цену: "))
        qty = int(input("Введите количество: "))
        products.append({"Название": name, "Цена": price, "Количество": qty})
        print("Товар добавлен.")
    except ValueError:
        print("Ошибка: цена и количество должны быть числами.")

def find_product(products):
    name = input("Введите название для поиска: ").strip().lower()
    found = [p for p in products if p["Название"].lower() == name]
    if found:
        for p in found:
            print(f"Найдено: {p['Название']} — Цена: {p['Цена']}, Кол-во: {p['Количество']}")
    else:
        print("Товар не найден.")

def total_value(products):
    total = sum(p["Цена"] * p["Количество"] for p in products)
    print(f"Общая стоимость всех товаров: {total}")

def main():
    os.makedirs(RESOURCE_DIR, exist_ok=True)
    products = load_products()

    while True:
        print("\n Меню ")
        print("1. Добавить товар")
        print("2. Найти товар")
        print("3. Общая стоимость склада")
        print("4. Сохранить и выйти")
        choice = input("Выберите действие: ").strip()

        if choice == "1":
            add_product(products)
        elif choice == "2":
            find_product(products)
        elif choice == "3":
            total_value(products)
        elif choice == "4":
            save_products(products)
            print("Данные сохранены.")
            break
        else:
            print("Неверный выбор.")

if __name__ == "__main__":
    main()