import datetime

def main():
    # Cимвол для рамки
    FRAME_CHAR = '*'
    FRAME_WIDTH = 40  # ширина рамки

    # Верхняя часть
    print(FRAME_CHAR * FRAME_WIDTH)
    print(FRAME_CHAR + "           Личная визитка            " + FRAME_CHAR)
    print(FRAME_CHAR * FRAME_WIDTH)
    print() 

    # Ввод имени и фамилии
    first_name = input("Введите ваше имя: ")
    last_name = input("Введите вашу фамилию: ")

    # Ввод года рождения
    while True:
        try:
            birth_year_str = input("Введите год рождения: ")
            birth_year = int(birth_year_str)
            break
        except ValueError:
            print("Ошибка: год должен быть целым числом. Попробуйте снова.")

    # Ввод роста
    while True:
        try:
            height_str = input("Введите ваш рост (см): ")
            height = float(height_str)
            break
        except ValueError:
            print("Ошибка: рост должен быть числом (допускается дробная часть). Попробуйте снова.")

    # Получение текущего года
    current_year = datetime.datetime.now().year
    # Вычисление возраста
    age = current_year - birth_year

    # Вывод визитки
    print()
    print(FRAME_CHAR * FRAME_WIDTH)
    # Заголовок в центре
    title = "ВАША ВИЗИТКА"
    title_line = FRAME_CHAR + " " + title.center(FRAME_WIDTH - 4) + " " + FRAME_CHAR
    print(title_line)
    print(FRAME_CHAR * FRAME_WIDTH)

    # Печать строки визитки
    def print_card_line(label, value):
        # Содержимое строки
        content = f"{label}: {value}"
        # Добавление рамки и пробелов
        line = FRAME_CHAR + " " + content.ljust(FRAME_WIDTH - 4) + " " + FRAME_CHAR
        print(line)

    print_card_line("Имя", first_name)
    print_card_line("Фамилия", last_name)
    print_card_line("Год рождения", str(birth_year))
    # Вывод возраста
    if 11 <= age % 100 <= 14:
        age_word = "лет"
    elif age % 10 == 1:
        age_word = "год"
    elif 2 <= age % 10 <= 4:
        age_word = "года"
    else:
        age_word = "лет"
    print_card_line("Возраст", f"{age} {age_word}")
    print_card_line("Рост", f"{height} см")

    print(FRAME_CHAR * FRAME_WIDTH)

if __name__ == "__main__":
    main()