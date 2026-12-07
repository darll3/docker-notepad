import os

FILE_NAME = "notepad.txt"


def read_notes():
    if not os.path.exists(FILE_NAME):
        print("\nБлокнот пока пуст.")
        return
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        content = f.read().strip()
    if not content:
        print("\nБлокнот пока пуст.")
    else:
        print("\n--- Содержимое блокнота ---")
        print(content)
        print("---------------------------")


def add_note():
    text = input("Введите строку для записи: ").strip()
    if not text:
        print("Пустая строка не добавлена.")
        return
    with open(FILE_NAME, "a", encoding="utf-8") as f:
        f.write(text + "\n")
    print("Запись сохранена в notepad.txt")


def main():
    while True:
        print("\n1 — Показать записи")
        print("2 — Добавить запись")
        print("0 — Выход")
        choice = input("Выберите действие: ").strip()
        if choice == "1":
            read_notes()
        elif choice == "2":
            add_note()
        elif choice == "0":
            print("Выход из блокнота.")
            break
        else:
            print("Введите 1, 2 или 0.")


if __name__ == "__main__":
    main()
