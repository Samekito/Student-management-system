class Student:
    def __init__(self, name, grades=None):
        self.name = name
        self.grades = grades if grades is not None else []

    def add_grade(self, grade):
        self.grades.append(grade)

    def to_dict(self):
        return {
            "name": self.name,
            "grades": self.grades
        }

    @classmethod
    def from_dict(cls, data):
        return cls(data["name"], data["grades"])
