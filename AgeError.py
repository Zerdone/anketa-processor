class AgeError(Exception):
    pass


class Person:
    def __init__(self, name: str, age: int):
        if age < 0 or age > 120:
            raise AgeError(f"возраст {age} вне границ 0..120")
        self.name = name
        self.age = age


people_data = [
    ("Иванов Иван", 19),
    ("Петрова Анна", 200),
    ("Сидоров Пётр", -5),
    ("Смирнова Ольга", 25),
]

people = []
for name, age in people_data:
    try:
        people.append(Person(name, age))
    except AgeError as error:
        print(f"Не принято: {name} — {error}")

print("Принято:", len(people))
for person in people:
    print(f"  {person.name}, {person.age} лет")