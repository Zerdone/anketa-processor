from registry import Registry

INPUT_FILE = "anketa.txt"


def main() -> None:
    registry = Registry()
    if not registry.load(INPUT_FILE):
        print(f"Файл {INPUT_FILE} не найден")
        return

    print(f"{'№':<4}{'ФИО':<30}{'Роль':<16}{'Группа/кафедра':<22}{'Телефон':<22}")
    print("-" * 94)
    for number, person in enumerate(registry.people, 1):
        print(
            f"{number:<4}{person.fio[:28]:<30}"
            f"{person.role():<16}{person.extra():<22}"
            f"{person.masked_phone():<22}"
        )
    print("-" * 94)

    print(f"Принято: {len(registry)} | Отклонено: {len(registry.bad)}")

    print("\nПо ролям:")
    for role, count in sorted(registry.role_stats().items()):
        print(f"  {role:<16}{count}")

    print("\nПо группам:")
    for group, count in sorted(registry.group_stats().items()):
        print(f"  {group:<16}{count}")

    print("\nОтклонено строк:", len(registry.bad))
    for number, raw, reason in registry.bad:
        print(f"  строка {number}: {reason}")
        print(f"    {raw}")

    registry.save()
    print("\nРезультаты сохранены в ok.txt и errors.txt")


if __name__ == "__main__":
    main()