class Lesson:
    def __init__(self, title: str, duration_minutes: int) -> None:
        self.title = title
        self.duration_minutes = duration_minutes

    def is_long(self) -> bool:
    # def is_long() -> bool:
        return self.duration_minutes > 30


lesson1 = Lesson("Python OOOP", 45)

lesson2 = Lesson("Python Basics", 20)

print(f"{lesson1.title}: {lesson1.is_long()}")
print(f"{lesson2.title}: {lesson2.is_long()}")

# bad = Lesson(123, "abc")
# print(f"{bad.title}: {bad.is_long()}")