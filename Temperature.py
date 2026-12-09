class Temperature:
    def __init__(self, celsius: float):
        self.celsius = celsius

    @property
    def fahrenheit(self) -> float:
        return self.celsius * 9 / 5 + 32

    def __str__(self) -> str:
        return f"{self.celsius:.1f} C = {self.fahrenheit:.1f} F"

    def __lt__(self, other: "Temperature") -> bool:
        return self.celsius < other.celsius


temps = [Temperature(21.5), Temperature(-3.0), Temperature(10.0)]

print("По возрастанию:")
for temp in sorted(temps):
    print(temp)

print("Самый тёплый:", max(temps))