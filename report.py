import re


def mask_phone(phone: str) -> str:
    return re.sub(r"\d{3}-\d{2}", "***-**", phone)


def print_report(good: list, errors: list, total_lines: int) -> None:
    print(f"{'№':>3}  {'ФИО':<28} {'Почта':<22} {'Телефон':<19} {'Группа':<8}")
    print("-" * 84)

    for i, item in enumerate(good, 1):
        fio_truncated = item["fio"][:25] + "..." if len(item["fio"]) > 28 else item["fio"]
        masked_ph = mask_phone(item["phone"])
        print(f"{i:>3}  {fio_truncated:<28} {item['email']:<22} {masked_ph:<19} {item['group']:<8}")

    print("-" * 84)
    print()

    if errors:
        print(f"Отклонено строк: {len(errors)}")
        for err in errors:
            print(f"  строка {err['line_num']}: {err['reason']}")
            print(f"    {err['raw_line']}")
        print()

    print(f"Всего строк в файле: {total_lines}")
    print(f"Принято: {len(good)} | Отклонено: {len(errors)}")
    print()

    print("По группам:")
    groups_stat: dict[str, int] = {}
    for item in good:
        groups_stat[item["group"]] = groups_stat.get(item["group"], 0) + 1

    for grp, count in sorted(groups_stat.items()):
        print(f"  {grp:<8} {count}")
    print()