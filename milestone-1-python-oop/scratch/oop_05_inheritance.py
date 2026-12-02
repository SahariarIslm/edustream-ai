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


class VideoLesson(Lesson):
    def __init__(self, title: str, duration_minutes: int, video_url: str) -> None:
        super().__init__(title, duration_minutes)
        self.video_url = video_url

    def __repr__(self) -> str:
        return f"VideoLesson(title={self.title!r}, duration_minutes={self.duration_minutes}, video_url={self.video_url!r})"

v = VideoLesson("Intro", 30, "intro.mp4")
v2 = VideoLesson("V", 30, "x.mp4")
print(v)    # predict: VideoLesson(title='Intro', duration_minutes=30, video_url='intro.mp4')
print(v2)   # predict: VideoLesson(title='V', duration_minutes=30, video_url='x.mp4')

print(VideoLesson("A", 10, "a.mp4") == Lesson("A", 10)) # predict: True





class Base:
    def hello(self):
        print("Base")

class A(Base):
    def hello(self):
        print("A")
        super().hello()

class B(Base):
    def hello(self):
        print("B")
        super().hello()

class C(A, B):
    def hello(self):
        print("C")
        super().hello()


C().hello()          # predict order: C, A, B, Base
print(C.__mro__)