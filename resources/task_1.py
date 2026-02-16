import os

RESOURCE_DIR = "resources"
TEXT_FILE = os.path.join(RESOURCE_DIR, "text.txt")

def main():
    os.makedirs(RESOURCE_DIR, exist_ok=True)

    sample_lines = [
        "Это первая строка.",
        "Вторая строка немного длиннее.",
        "Третья строка для примера.",
        "Четвёртая строка содержит слова.",
        "А вот это - самая длинная строка в этом файле"
    ]

    with open(TEXT_FILE, "w", encoding="utf-8") as f:
        for line in sample_lines:
            f.write(line + "\n")

    with open(TEXT_FILE, "r", encoding="utf-8") as f:
        lines = f.readlines()

    num_lines = len(lines)
    num_words = sum(len(line.split()) for line in lines)
    longest_line = max(lines, key=len).strip()

    print(f"Количество строк: {num_lines}")
    print(f"Количество слов: {num_words}")
    print(f"Самая длинная строка: '{longest_line}'")

if __name__ == "__main__":
    main()