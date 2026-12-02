class Lesson:
    LONG_THRESHOLD_MINUTES = 30        # class attribute (constant hishebe use)
    total_created = 0                  # class attribute (shared)
    

    def __init__(self, title: str, duration_minutes: int) -> None:
        self.title = title
        self.duration_minutes = duration_minutes
        Lesson.total_created += 1
        self.tags = []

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
lesson1.tags.append("Python OOP")
lesson2 = Lesson("Python Basics", 20)
lesson3 = Lesson("Python Advanced", 50)

print(f"{lesson1.title}: {lesson1.is_long}")
print(lesson1.total_created) #predicted 3
print(lesson1.tags) #predicted ['Python OOP']
print(f"{lesson2.title}: {lesson2.is_long}")
print(lesson2.total_created) #predicted 3
print(lesson2.tags) #predicted []
print(f"{lesson3.title}: {lesson3.is_long}")
print(lesson3.total_created) #predicted 3
print(lesson3.tags) #predicted []

print(Lesson.total_created) #predicted 3


# bad = Lesson("Bad", -5)          # a) predict: negative value error raise hobe
# lesson1.is_long = True           # b) predict: not assignable, because is_long is a read-only property
print(lesson1._duration_minutes) # c) predict: 45