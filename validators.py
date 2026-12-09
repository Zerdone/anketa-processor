import re


def clean_fio(fio_str: str) -> tuple[str | None, str | None]:
    words = fio_str.strip().split()
    if len(words) < 2:
        return None, "в ФИО меньше двух слов"
    formatted_fio = " ".join(word.capitalize() for word in words)
    return formatted_fio, None


def clean_email(email_str: str) -> tuple[str | None, str | None]:
    email = email_str.strip().lower()
    if email.count("@") != 1:
        return None, f"почта неверная (собака): {email}"

    local_part, domain = email.split("@")
    if not local_part or not domain:
        return None, f"почта неверная (пустая часть): {email}"

    if "." not in domain or domain.startswith(".") or domain.endswith("."):
        return None, f"почта неверная (домен): {email}"

    return email, None


def clean_phone(phone_str: str) -> tuple[str | None, str | None]:
    digits = re.sub(r"\D", "", phone_str)
    if len(digits) != 11:
        return None, f"телефон содержит не 11 цифр: {phone_str.strip()}"
    if digits[0] not in ("7", "8"):
        return None, f"телефон начинается не с 7 или 8: {phone_str.strip()}"

    normalized_phone = f"+7 ({digits[1:4]}) {digits[4:7]}-{digits[7:9]}-{digits[9:11]}"
    return normalized_phone, None


def clean_group(group_str: str) -> tuple[str | None, str | None]:
    group = group_str.strip().lower()
    if not group:
        return None, "пустое поле группы"
    return group, None


def parse_line(line: str) -> tuple[dict | None, str | None]:
    parts = line.strip().split(";")
    if len(parts) != 4:
        return None, f"неверное количество полей ({len(parts)} из 4)"

    fio, err = clean_fio(parts[0])
    if err:
        return None, err

    email, err = clean_email(parts[1])
    if err:
        return None, err

    phone, err = clean_phone(parts[2])
    if err:
        return None, err

    group, err = clean_group(parts[3])
    if err:
        return None, err

    return {"fio": fio, "email": email, "phone": phone, "group": group}, None