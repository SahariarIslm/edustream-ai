class Lesson:
    LONG_THRESHOLD_MINUTES = 30        # class attribute (constant hishebe use)
    total_created = 0                  # class attribute (shared)
    

    def __init__(self, title: str, duration_minutes: int) -> None:
        self.title = title
        self.duration_minutes = duration_minutes
        Lesson.total_created += 1

    def __repr__(self) -> str:
        return f"Lesson(title={self.title!r}, duration_minutes={self.duration_minutes})"

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, Lesson):
            return NotImplemented
        return self.title == other.title and self.duration_minutes == other.duration_minutes

    def __hash__(self) -> int: 
        return hash ((self.title, self.duration_minutes))

    @property
    def duration_minutes(self) -> int:
        return self._duration_minutes

    @duration_minutes.setter
    def duration_minutes(self, value: int) -> None:
        if value <= 0:
            raise ValueError("Duration cannot be zero or negative")
        self._duration_minutes = value

    @property
    def is_long(self) -> bool:
        return self.duration_minutes > self.LONG_THRESHOLD_MINUTES

lesson1 = Lesson("Python OOP", 45)
lesson2 = Lesson("Python Basics", 20)
lesson3 = Lesson("Python Advanced", 50)

print([lesson1, lesson2, lesson3])

print(Lesson("A", 10) == Lesson("A", 10))
print(Lesson("B", 10) == Lesson("B", 11))

print({lesson1, lesson2})


s = {lesson1}

lesson1.duration_minutes = 50     # predict: print(lesson1 in s) ki dibe? Lesson(title='Python OOP', duration_minutes=50)
print(s)
print(lesson1 in s)