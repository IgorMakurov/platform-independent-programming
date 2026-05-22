from pathlib import Path
from datetime import datetime
import sys

# Имя файла и папки для хранения данных
DATA_DIR = Path.cwd() / "data"          # кросс-платформенный путь
JOURNAL_FILE = DATA_DIR / "journal.txt" # файл журнала

def ensure_data_dir():
    # Создание папки data, если её нет
    DATA_DIR.mkdir(exist_ok=True)

def is_valid_date(date_str: str) -> bool:
    # Проверка соответствия строки формату ГГГГ-ММ-ДД.
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False

def add_entry():
    # Добавление новой записи в журнал
    print("\n--- Добавление новой записи ---")
    
    # Ввод даты с проверкой
    while True:
        date = input("Введите дату (ГГГГ-ММ-ДД): ").strip()
        if is_valid_date(date):
            break
        print("Ошибка: неверный формат даты. Используйте ГГГГ-ММ-ДД.")
    
    # Ввод текста наблюдения
    text = input("Введите текст наблюдения: ").strip()
    if not text:
        text = "-"
    
    # Ввод оценки с проверкой диапазона
    while True:
        try:
            rating = int(input("Введите оценку (1-10): "))
            if 1 <= rating <= 10:
                break
            else:
                print("Ошибка: оценка должна быть от 1 до 10.")
        except ValueError:
            print("Ошибка: введите целое число.")
    
    # Сохранение записи в файл
    ensure_data_dir()
    with open(JOURNAL_FILE, "a", encoding="utf-8") as f:
        f.write(f"{date} | {rating} | {text}\n")
    
    print("\nЗапись успешно добавлена!")

def show_entries():
    # Вывод всех записей в виде таблицы со статистикой.
    print("\n--- Все записи ---")
    ensure_data_dir()
    
    if not JOURNAL_FILE.is_file():
        print("Журнал пуст. Записей пока нет.")
        return
    
    entries = []
    with open(JOURNAL_FILE, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            parts = line.split(" | ")
            if len(parts) == 3:
                entries.append((parts[0], parts[1], parts[2]))
    
    if not entries:
        print("Журнал пуст. Записей пока нет.")
        return
    
    # Расчёт ширины столбцов
    date_width = max(len("Дата"), max(len(e[0]) for e in entries))
    rating_width = max(len("Оценка"), max(len(e[1]) for e in entries))
    text_width = max(len("Текст"), max(len(e[2]) for e in entries))
    
    # Вывод таблицы
    sep = f"+{'-'*(date_width+2)}+{'-'*(rating_width+2)}+{'-'*(text_width+2)}+"
    header = (f"| {'Дата':<{date_width}} "
              f"| {'Оценка':<{rating_width}} "
              f"| {'Текст':<{text_width}} |")
    
    print(sep)
    print(header)
    print(sep)
    
    total_rating = 0
    for date, rating, text in entries:
        print(f"| {date:<{date_width}} | {rating:>{rating_width}} | {text:<{text_width}} |")
        total_rating += int(rating)
    
    print(sep)
    
    # Статистика
    count = len(entries)
    avg = total_rating / count
    print(f"\nСтатистика:")
    print(f"Всего записей: {count}")
    print(f"Средняя оценка: {avg:.2f}")

def clear_journal():
    # Очистка журнала: удаление файла и создание новой пустой папки
    confirm = input("\nВы уверены, что хотите удалить все записи? (да/нет): ").strip().lower()
    if confirm in ("да", "yes", "y"):
        if JOURNAL_FILE.is_file():
            JOURNAL_FILE.unlink()  # удаление файла
            print("Журнал очищен.")
        else:
            print("Журнал и так пуст.")
    else:
        print("Очистка отменена.")

def main():
    # Главное меню
    while True:
        print("\n" + "="*40)
        print("        ЖУРНАЛ НАБЛЮДЕНИЙ")
        print("="*40)
        print("Выберите действие:")
        print("1. Добавить запись")
        print("2. Показать все записи")
        print("3. Очистить журнал")
        print("4. Выход")
        
        choice = input("\nВаш выбор: ").strip()
        
        if choice == "1":
            add_entry()
        elif choice == "2":
            show_entries()
        elif choice == "3":
            clear_journal()
        elif choice == "4":
            print("Журнал закрыт")
            sys.exit(0)
        else:
            print("Неверный пункт меню. Пожалуйста, введите число от 1 до 4.")

if __name__ == "__main__":
    main()