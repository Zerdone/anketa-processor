import json
from pathlib import Path

import client
from people import AnketaError, Person, Student, Teacher
from registry import Registry

BASE_DIR = Path(__file__).resolve().parent
ANKETA_FILE = BASE_DIR / "anketa.txt"
OTCHET_FILE = BASE_DIR / "otchet.json"


def load_from_fallback(path: Path) -> list[dict] | None:
    """Читает запасной файл anketa.txt в формате: тип;ФИО;почта;телефон;группа_или_кафедра."""
    if not path.exists():
        return None

    lines = [
        line.strip()
        for line in path.read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    records: list[dict] = []

    for nomer, line in enumerate(lines, start=1):
        # Убираем висячий ';' в конце строки, если он есть, чтобы не получить лишнее пустое поле
        clean_line = line[:-1].strip() if line.endswith(";") else line
        parts = [p.strip() for p in clean_line.split(";")]

        tip = parts[0].lower() if len(parts) > 0 else ""
        fio = parts[1] if len(parts) > 1 else ""
        mail = parts[2] if len(parts) > 2 else ""
        phone = parts[3] if len(parts) > 3 else ""
        extra = parts[4] if len(parts) > 4 else ""

        record: dict = {
            "nomer": nomer,
            "tip": tip,
            "fio": fio,
            "mail": mail,
            "phone": phone,
        }
        if tip == "s":
            record["group"] = extra
        elif tip == "t":
            record["department"] = extra

        records.append(record)

    return records


def build_person(item: dict) -> Person:
    tip = str(item.get("tip", "")).strip().lower()
    fio = str(item.get("fio", ""))
    mail = str(item.get("mail", ""))
    phone = str(item.get("phone", ""))

    if tip == "s":
        group = str(item.get("group") or item.get("gruppa") or "")
        return Student(fio=fio, mail=mail, phone=phone, group=group)
    if tip == "t":
        department = str(item.get("department") or item.get("kafedra") or item.get("gruppa") or "")
        return Teacher(fio=fio, mail=mail, phone=phone, department=department)

    raise AnketaError(f"неизвестный тип записи: {tip!r}")


def person_to_dict(person: Person) -> dict:
    return {
        "role": person.role(),
        "fio": person.fio,
        "short_fio": person.short_fio(),
        "mail": person.mail,
        "phone": person.masked_phone(),
        "extra": person.extra(),
    }


def main() -> None:
    istochnik = "server"
    server_stat = None
    raw_anketi: list[dict] | None = None

    try:
        raw_anketi = client.poluchit_anketi()
        try:
            server_stat = client.poluchit_statistiku()
        except client.ServerNedostupen as exc:
            print(f"Статистика сервера недоступна: {exc}")
    except client.ServerNedostupen as exc:
        print(f"Сервер недоступен ({exc}). Переключаюсь на запасной файл {ANKETA_FILE}...")
        raw_anketi = load_from_fallback(ANKETA_FILE)
        if raw_anketi is None:
            print(f"Ошибка: ни сервер, ни запасной файл '{ANKETA_FILE}' недоступны. Завершение работы.")
            return
        istochnik = str(ANKETA_FILE)

    print(f"Источник данных: {istochnik}")

    registry = Registry()
    brak: list[dict] = []

    for idx, item in enumerate(raw_anketi, start=1):
        nomer = item.get("nomer", idx)
        try:
            person = build_person(item)
            registry.add(person)
        except AnketaError as err:
            brak.append({"nomer": nomer, "prichina": str(err)})

    registry.people.sort()

    print("\nПринятые анкеты")
    for person in registry.people:
        print(
            f"{person.role():13} | {person.fio:30} | {person.mail:25} | "
            f"{person.masked_phone():18} | {person.extra()}"
        )

    prinyato_count = len(registry.people)
    otkloneno_count = len(brak)
    print(f"\nПринято: {prinyato_count} | Отклонено: {otkloneno_count}")

    print("\nОтклонённые анкеты")
    for item in brak:
        print(f"№{item['nomer']}: {item['prichina']}")

    role_stats = registry.role_stats()
    print("\nСводка по ролям (локальная):", role_stats)

    if server_stat is not None:
        print("Статистика сервера:", server_stat)

    proverki_pochty: list[dict] = []
    if istochnik == "server":
        print("\nПроверка почты на сервере")
        for person in registry.people:
            try:
                ok = client.proverit_pochtu(person.mail)
                print(f"{person.mail}: {'принята' if ok else 'отклонена'}")
                proverki_pochty.append({"mail": person.mail, "prinyato": ok})
            except client.ServerNedostupen as exc:
                print(f"{person.mail}: ошибка проверки ({exc})")
                proverki_pochty.append({"mail": person.mail, "prinyato": None, "oshibka": str(exc)})

    otchet = {
        "istochnik": istochnik,
        "itog": {
            "prinyato": prinyato_count,
            "otkloneno": otkloneno_count,
        },
        "svodka_po_rolyam": role_stats,
        "statistika_servera": server_stat,
        "prinyatie": [person_to_dict(p) for p in registry.people],
        "otklonennie": brak,
        "proverka_pochty": proverki_pochty,
    }

    OTCHET_FILE.write_text(
        json.dumps(otchet, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )
    print(f"\nИтог сохранён в {OTCHET_FILE}")


if __name__ == "__main__":
    main()