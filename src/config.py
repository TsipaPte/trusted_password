import string

import questionary

# Меню
EXIT_BUTTON = "Выход"

MAIN_MENU_OPTIONS = ("Сгенерировать пароль", "Проверить надёжность пароля", EXIT_BUTTON)
SYMBOLS_MENU = (questionary.Choice("Буквы нижнего регистра", string.ascii_lowercase),
                questionary.Choice("Буквы верхнего регистра", string.ascii_uppercase),
                questionary.Choice("Цифры", string.digits),
                questionary.Choice("Спец. символы", string.punctuation),
                questionary.Choice("Пробел", " "),
                )
