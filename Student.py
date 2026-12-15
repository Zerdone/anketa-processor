class Student:
    def __init__(self, fio: str, group: str):
        self.fio = fio
        self.group = group

    def short(self) -> str:
        parts = self.fio.split()
        if len(parts) == 1:
            return parts[0]
        result = f"{parts[0]} {parts[1][0]}."
        if len(parts) >= 3:
            result += f" {parts[2][0]}."
        return result


student1 = Student("Хабоянц Даниил Вартанович", "09с34")
student2 = Student("Петрова Анна", "09с33")

print(student1.fio)
print(student1.group)
print(student1.short())
print(student2.short(), "|", student2.group)