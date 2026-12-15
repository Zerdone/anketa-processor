class AnketaError(Exception):
    pass


class Person:
    def __init__(self, fio: str, mail: str, phone: str):
        self.fio = self.check_fio(fio)
        self.mail = self.check_mail(mail)
        self.phone = self.check_phone(phone)

    @staticmethod
    def _capitalize_hyphenated(word: str) -> str:
        return "-".join(seg.capitalize() for seg in word.split("-"))

    @staticmethod
    def check_fio(raw: str) -> str:
        parts = raw.split()
        if len(parts) < 2:
            raise AnketaError("в ФИО меньше двух слов")
        return " ".join(Person._capitalize_hyphenated(p) for p in parts)

    @staticmethod
    def check_mail(raw: str) -> str:
        mail = raw.strip().lower()
        if " " in mail:
            raise AnketaError(f"почта неверная: {mail}")
        if mail.count("@") != 1:
            raise AnketaError(f"почта неверная: {mail}")
        left, right = mail.split("@")
        if not left or not right or "." not in right or right.startswith(".") or right.endswith("."):
            raise AnketaError(f"почта неверная: {mail}")
        return mail

    @staticmethod
    def check_phone(raw: str) -> str:
        digits = "".join(ch for ch in raw if ch.isdigit())
        if len(digits) != 11:
            raise AnketaError(f"телефон: нужно 11 цифр, получено {len(digits)}")
        if digits[0] not in ("7", "8"):
            raise AnketaError("телефон: должен начинаться с 7 или 8")
        if digits[0] == "8":
            digits = "7" + digits[1:]
        return digits

    def masked_phone(self) -> str:
        return f"+7 ({self.phone[1:4]}) ***-**-{self.phone[-2:]}"

    def short_fio(self) -> str:
        parts = self.fio.split()
        result = f"{parts[0]} {parts[1][0]}."
        if len(parts) >= 3:
            result += f" {parts[2][0]}."
        return result

    def role(self) -> str:
        return "человек"

    def extra(self) -> str:
        return "-"

    def group_key(self) -> str | None:
        return None

    def __str__(self) -> str:
        return self.fio

    @staticmethod
    def _sort_key(fio: str) -> str:
        return fio.replace("ё", "е").replace("Ё", "Е").lower()

    def __lt__(self, other: "Person") -> bool:
        return self._sort_key(self.fio) < self._sort_key(other.fio)


class Student(Person):
    def __init__(self, fio: str, mail: str, phone: str, group: str):
        super().__init__(fio, mail, phone)
        cleaned_group = group.strip().lower().replace(" ", "")
        if not cleaned_group:
            raise AnketaError("пустая группа")
        self.group = cleaned_group

    def role(self) -> str:
        return "студент"

    def extra(self) -> str:
        return self.group

    def group_key(self) -> str | None:
        return self.group


class Teacher(Person):
    def __init__(self, fio: str, mail: str, phone: str, department: str):
        super().__init__(fio, mail, phone)
        cleaned_department = department.strip()
        if not cleaned_department:
            raise AnketaError("пустая кафедра")
        self.department = cleaned_department

    def role(self) -> str:
        return "преподаватель"

    def extra(self) -> str:
        return self.department


def parse_line(line: str) -> Person:
    fields = line.split(";")
    if len(fields) != 5:
        raise AnketaError(f"полей должно быть пять (их {len(fields)})")
    kind = fields[0].strip().lower()
    if kind == "s":
        return Student(fields[1], fields[2], fields[3], fields[4])
    if kind == "t":
        return Teacher(fields[1], fields[2], fields[3], fields[4])
    raise AnketaError(f"неизвестный тип: {kind}")