import secrets

import zxcvbn

import utils

def generate_password() -> None:
    length = utils.read_int("[?] Введите длину пароля: ")
    count = utils.read_int("[?] Сколько паролей сгенерировать: ")
    symbols = utils.get_symbols()

    passwords = ""

    for i in range(1, count + 1):
        password = ""

        for _ in range(length):
            password += secrets.choice(symbols)

        passwords += f"{i}. {password}\n"

    print(passwords.rstrip())

def check_password(password: str) -> None:
    result = zxcvbn.zxcvbn(password)

    print("=" * 50)

    score = result["score"]

    web_limit = utils.russify(result["crack_times_display"]["online_throttling_100_per_hour"])
    web_no_limit = utils.russify(result["crack_times_display"]["online_no_throttling_10_per_second"])

    offline_slow = utils.russify(result["crack_times_display"]["offline_slow_hashing_1e4_per_second"])
    offline_fast = utils.russify(result["crack_times_display"]["offline_fast_hashing_1e10_per_second"])

    print(f"Лучший вариант: хакер атакует защищённую веб-страницу авторизации: {web_limit}")
    print(f"Хороший вариант: хакер атакует незащищённую станицу веб-логина: {web_no_limit}")
    print(f"Плохой вариант: хакер атакует стойкий хеш пароля (медленный алгоритм): {offline_slow}")
    print(f"Худший вариант: хакер атакует нестойкий хеш пароля (быстрый алгоритм): {offline_fast}")

    print("=" * 50)

    print(f"ОБЩАЯ ОЦЕНКА: {score + 1}/5")
