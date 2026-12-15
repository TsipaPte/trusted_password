import getpass
import sys

import questionary

import config
import functions
import utils

def main():
    print("TrustedPassword - простой, но мощный генератор паролей!")
    print("Раз видеть Вас в моей программе!")

    while True:
        menu = questionary.select("Выберите, что хотите сделать:", config.MAIN_MENU_OPTIONS, use_shortcuts=True)
        choice = menu.ask()

        if choice == config.EXIT_BUTTON:
            sys.exit()
        elif choice == "Сгенерировать пароль":
            utils.clear_screen()
            functions.generate_password()
        elif choice == "Проверить надёжность пароля":
            password = getpass.getpass("Введите Ваш пароль (в целях безопасности, отображаться в терминале НЕ будет): ")

            if password == "":
                print("[!] Невозможно передать пустую строку! Попробуйте ещё раз!")

                continue

            functions.check_password(password)

if __name__ == "__main__":
    main()
