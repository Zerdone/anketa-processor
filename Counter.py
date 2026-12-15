class Counter:
    def __init__(self, name: str):
        self.name = name
        self.value = 0

    def add(self, n: int = 1) -> None:
        self.value += n

    def reset(self) -> None:
        self.value = 0

    def __str__(self) -> str:
        return f"{self.name}: {self.value}"


accepted = Counter("принято")
rejected = Counter("отклонено")

for _ in range(7):
    accepted.add()
rejected.add()

print(accepted)
print(rejected)
accepted.reset()
print("после сброса:", accepted)