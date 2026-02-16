import os
from datetime import datetime

RESOURCE_DIR = "resources"
LOG_FILE = os.path.join(RESOURCE_DIR, "calculator.log")

def read_last_logs(n=5):
    if not os.path.exists(LOG_FILE):
        return []
    with open(LOG_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()
    return lines[-n:]

def log_operation(expr, result):
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    with open(LOG_FILE, "a", encoding="utf-8") as f:
        f.write(f"[{timestamp}] {expr} = {result}\n")

def clear_log():
    if os.path.exists(LOG_FILE):
        os.remove(LOG_FILE)
        print("Лог-файл очищен.")
    else:
        print("Лог-файл не существует.")

def calculate(a, op, b):
    if op == "+": return a + b
    if op == "-": return a - b
    if op == "*": return a * b
    if op == "/":
        if b == 0:
            raise ZeroDivisionError("Деление на ноль запрещено.")
        return a / b
    raise ValueError("Неизвестная операция.")

def main():
    os.makedirs(RESOURCE_DIR, exist_ok=True)

    logs = read_last_logs()
    if logs:
        print("Последние 5 операций:")
        for log in logs:
            print(log.strip())
    else:
        print("Лог пуст.")

    print("\nКалькулятор. Введите 'clear' для очистки лога или 'exit' для выхода.")

    while True:
        user_input = input("\nВведите выражение (например: 2 + 2): ").strip()
        if user_input.lower() == "exit":
            break
        if user_input.lower() == "clear":
            clear_log()
            continue

        parts = user_input.split()
        if len(parts) != 3:
            print("Формат: <число> <операция> <число>")
            continue

        try:
            a = float(parts[0])
            op = parts[1]
            b = float(parts[2])
            result = calculate(a, op, b)
            expr = f"{a} {op} {b}"
            print(f"Результат: {result}")
            log_operation(expr, result)
        except Exception as e:
            print(f"Ошибка: {e}")

if __name__ == "__main__":
    main()