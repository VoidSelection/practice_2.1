import os

RESOURCE_DIR = "resources"
INPUT_FILE = os.path.join(RESOURCE_DIR, "students.txt")
OUTPUT_FILE = os.path.join(RESOURCE_DIR, "result.txt")

def parse_grades(grade_str):
    return list(map(int, grade_str.split(',')))

def main():
    os.makedirs(RESOURCE_DIR, exist_ok=True)

    if not os.path.exists(INPUT_FILE):
        sample_data = """Иванов Иван:5,4,3,5
Петров Петр:4,3,4,4
Сидоров Сидр:5,5,5,5"""
        with open(INPUT_FILE, "w", encoding="utf-8") as f:
            f.write(sample_data)

    students = []
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            name, grades_str = line.split(":")
            grades = parse_grades(grades_str)
            avg = sum(grades) / len(grades)
            students.append((name, avg))

    good_students = [s for s in students if s[1] > 4.0]

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        for name, avg in good_students:
            f.write(f"{name}: {avg:.2f}\n")

    best_student = max(students, key=lambda x: x[1])
    print(f"Студент с наивысшим средним баллом: {best_student[0]} ({best_student[1]:.2f})")

if __name__ == "__main__":
    main()