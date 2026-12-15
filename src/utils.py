import os
import sys

import questionary

import config

def read_int(input_message: str = "[?] Введите число: ", not_int_message: str = "[!] Введено не число! Попробуйте ещё раз!"):
    while True:
        try:
            return int(input(input_message))
        except ValueError:
            print(not_int_message)

def get_symbols():
    while True:
        menu = questionary.checkbox("Выберите символы, которые использовать при генерации пароля. ENTER - выбрать/отключить", config.SYMBOLS_MENU)
        symbols = menu.ask()

        if (symbols is None) or (len(symbols) == 0):
            print("[!] Ничего не выбрано! Попробуйте ещё раз!")

            continue

        return "".join(symbols)

def clear_screen():
    platform = sys.platform

    if platform == "win32":
        os.system("cls")
    else:
        os.system("clear")

def russify(text: str) -> str:
    if text == "less than a second":
        return "меньше секунды"
    elif text == "centuries":
        return "века"

    splited = text.split()

    number = splited[0]
    number_length = len(number)
    last_digit = number[-1]
    interval = splited[1]

    if number_length == 2 and number[0] == "1":
        if interval == "hours": interval = "часов"
        elif interval == "minutes": interval = "минут"
        elif interval == "seconds": interval = "секунд"
        elif interval == "years": interval = "лет"
        elif interval == "months": interval = "месяцев"
        elif interval == "days": interval = "дней"
    elif (number_length == 2 and number[0] != "1") or (number_length >= 3):
        if last_digit in ("2", "3", "4"):
            if interval == "hours": interval = "часа"
            elif interval == "minutes": interval = "минуты"
            elif interval == "seconds": interval = "секунды"
            elif interval == "years": interval = "года"
            elif interval == "months": interval = "месяца"
            elif interval == "days": interval = "дня"
        elif last_digit in ("0", "5", "6", "7", "8", "9"):
            if interval == "hours": interval = "часов"
            elif interval == "minutes": interval = "минут"
            elif interval == "seconds": interval = "секунд"
            elif interval == "years": interval = "лет"
            elif interval == "months": interval = "месяцев"
            elif interval == "days": interval = "дней"
        elif last_digit == "1":
            if interval == "hours": interval = "час"
            elif interval == "minutes": interval = "минута"
            elif interval == "seconds": interval = "секунда"
            elif interval == "years": interval = "год"
            elif interval == "months": interval = "месяц"
            elif interval == "days": interval = "день"
    elif number_length == 1:
        if last_digit in ("2", "3", "4"):
            if interval == "hours": interval = "часа"
            elif interval == "minutes": interval = "минуты"
            elif interval == "seconds": interval = "секунды"
            elif interval == "years": interval = "года"
            elif interval == "months": interval = "месяца"
            elif interval == "days": interval = "дня"
        elif last_digit in ("5", "6", "7", "8", "9"):
            if interval == "hours": interval = "часов"
            elif interval == "minutes": interval = "минут"
            elif interval == "seconds": interval = "секунд"
            elif interval == "years": interval = "лет"
            elif interval == "months": interval = "месяцев"
            elif interval == "days": interval = "дней"
        elif last_digit == "1":
            if interval == "hour": interval = "час"
            elif interval == "minute": interval = "минута"
            elif interval == "second": interval = "секунда"
            elif interval == "year": interval = "год"
            elif interval == "month": interval = "месяц"
            elif interval == "day": interval = "день"
    else:
        print("Критическая ошибка: длина строки расчёта времени подбора меньше единицы!")
        print("Критическая ошибка: это не нормально, пожалуйста сообщите об этом разработчикам!")
        print("Критическая ошибка: работа программы будет завершена!")

        sys.exit(1)

    return f"{number} {interval}"
