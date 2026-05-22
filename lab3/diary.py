import json
from datetime import datetime
from pathlib import Path

# Путь к файлу заметок
NOTES_FILE = Path("notes.json")

def load_notes():
    # Загрузка списка заметок из JSON-файла, если файл существует, пытается прочитать и распарсить JSON
    if NOTES_FILE.exists():
        try:
            with open(NOTES_FILE, "r", encoding="utf-8") as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            # При ошибке чтения или повреждении данных создаётся новый список
            print("Ошибка чтения файла заметок. Будет создан новый.")
    # Если файла нет, возвращает пустой список
    return []

def save_notes(notes):
    # Сохранение списка заметок в JSON-файл с отступами
    with open(NOTES_FILE, "w", encoding="utf-8") as f:
        json.dump(notes, f, ensure_ascii=False, indent=2)

def create_note(notes):
    # Создание новой заметки с текущей датой и временем
    title = input("Введите заголовок заметки: ")
    text = input("Введите текст заметки: ")
    # Получение текущей даты и времени и форматирование в строку "ДД.ММ.ГГГГ ЧЧ:ММ"
    now = datetime.now()
    timestamp = now.strftime("%d.%m.%Y %H:%M")
    
    # Формирование словаря заметки
    note = {
        "title": title,
        "text": text,
        "timestamp": timestamp
    }
    # Добавление заметки в общий список и сохранение
    notes.append(note)
    save_notes(notes)
    print("Заметка успешно создана!")

def show_all_notes(notes):
   # Отображение всех заметок с нумерацией
    if not notes:
        print("Нет сохраненных заметок.")
        return
    print(f"Всего заметок: {len(notes)}")
    # Перебирание заметок и вывод в читаемом формате
    for i, note in enumerate(notes, 1):
        print(f"{i}. [{note['timestamp']}] {note['title']}")
        print(f"   {note['text']}")
        print("-" * 40)

def find_notes_by_date(notes):
    # Поиск заметок по дате в формате ДД.ММ.ГГГГ
    date_str = input("Введите дату в формате ДД.ММ.ГГГГ: ")
    # Фильтрация заметок, у которых timestamp начинается с введённой даты
    found = [note for note in notes if note["timestamp"].startswith(date_str)]
    if found:
        print(f"Найдено заметок за {date_str}: {len(found)}")
        for note in found:
            print(f"[{note['timestamp']}] {note['title']}")
            print(f"   {note['text']}")
            print("-" * 40)
    else:
        print(f"Заметок за {date_str} не найдено.")

def main():
    # Главное меню программы
    notes = load_notes()   # начальная загрузка данных
    while True:
        print("\nМеню:")
        print("1 – Создать новую заметку")
        print("2 – Показать все заметки")
        print("3 – Найти заметку по дате")
        print("4 – Выход")
        choice = input("Выберите действие: ")
        
        if choice == "1":
            create_note(notes)
        elif choice == "2":
            show_all_notes(notes)
        elif choice == "3":
            find_notes_by_date(notes)
        elif choice == "4":
            print("До свидания!")
            break
        else:
            print("Некорректный ввод. Попробуйте снова.")

if __name__ == "__main__":
    main()