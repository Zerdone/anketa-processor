from report import print_report
from storage import FILE_ERRORS, FILE_INPUT, FILE_OK, load_anketas, save_results
from validators import parse_line


def main() -> None:
    lines = load_anketas(FILE_INPUT)
    if lines is None:
        return

    good_anketas = []
    error_anketas = []
    total_processed = 0

    for line_num, line in enumerate(lines, 1):
        raw_line = line.strip()
        if not raw_line:
            continue

        total_processed += 1
        anketa, reason = parse_line(raw_line)

        if anketa:
            good_anketas.append(anketa)
        else:
            error_anketas.append({"line_num": line_num, "raw_line": raw_line, "reason": reason})

    good_anketas.sort(key=lambda x: x["fio"])

    print_report(good_anketas, error_anketas, total_processed)
    save_results(good_anketas, error_anketas)
    print(f"Сохранено: {FILE_OK} и {FILE_ERRORS}")


if __name__ == "__main__":
    main()