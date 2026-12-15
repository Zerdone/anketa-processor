from people import AnketaError, Person, parse_line


class Registry:
    def __init__(self):
        self.people: list[Person] = []
        self.bad: list[tuple[int, str, str]] = []

    def add(self, person: Person) -> None:
        self.people.append(person)

    def load(self, filename: str) -> bool:
        try:
            with open(filename, "r", encoding="utf-8") as file:
                lines = file.readlines()
        except FileNotFoundError:
            return False

        for number, line in enumerate(lines, 1):
            if not line.strip():
                continue
            try:
                person = parse_line(line.rstrip("\n"))
                self.add(person)
            except AnketaError as error:
                self.bad.append((number, line.strip(), str(error)))

        self.people.sort()
        return True

    def __len__(self) -> int:
        return len(self.people)

    def role_stats(self) -> dict[str, int]:
        result: dict[str, int] = {}
        for person in self.people:
            role = person.role()
            result[role] = result.get(role, 0) + 1
        return result

    def group_stats(self) -> dict[str, int]:
        result: dict[str, int] = {}
        for person in self.people:
            group = person.group_key()
            if group is not None:
                result[group] = result.get(group, 0) + 1
        return result

    def save(self) -> None:
        with open("ok.txt", "w", encoding="utf-8") as file:
            for person in self.people:
                file.write(
                    f"{person.role()};{person.fio};{person.mail};"
                    f"{person.masked_phone()};{person.extra()}\n"
                )

        with open("errors.txt", "w", encoding="utf-8") as file:
            for number, raw, reason in self.bad:
                file.write(f"Строка {number}: {reason}\n{raw}\n\n")