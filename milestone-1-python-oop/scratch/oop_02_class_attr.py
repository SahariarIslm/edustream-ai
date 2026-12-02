class Lesson:
    LONG_THRESHOLD_MINUTES = 30        # class attribute (constant hishebe use)
    total_created = 0                  # class attribute (shared)
    tags = []                          # ← shob object EKTA-i list share kore

    def __init__(self, title: str, duration_minutes: int) -> None:
        self.title = title
        self.duration_minutes = duration_minutes
        self.total_created += 1

    def is_long(self) -> bool:
        return self.duration_minutes > self.LONG_THRESHOLD_MINUTES


lesson1 = Lesson("Python OOP", 45)
lesson1.tags.append("Python OOP")
lesson2 = Lesson("Python Basics", 20)
lesson3 = Lesson("Python Advanced", 50)

print(f"{lesson1.title}: {lesson1.is_long()}")
print(lesson1.total_created)
print(f"{lesson2.title}: {lesson2.is_long()}")
print(lesson2.total_created)
print(lesson2.tags)
print(f"{lesson3.title}: {lesson3.is_long()}")
print(lesson3.total_created)

print(Lesson.total_created)
