FILE_INPUT = "anketa.txt"
FILE_OK = "ok.txt"
FILE_ERRORS = "errors.txt"


def load_anketas(filename: str = FILE_INPUT) -> list[str] | None:
    try:
        with open(filename, "r", encoding="utf-8") as f:
            return f.readlines()
    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден.")
        return None


def save_results(good: list, errors: list) -> None:
    with open(FILE_OK, "w", encoding="utf-8") as f:
        for item in good:
            f.write(f"{item['fio']};{item['email']};{item['phone']};{item['group']}\n")

    with open(FILE_ERRORS, "w", encoding="utf-8") as f:
        for err in errors:
            f.write(f"Строка {err['line_num']} [{err['reason']}]: {err['raw_line']}\n")