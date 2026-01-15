class Student:
    def __init__(self, student_id, name):
        self.student_id = student_id
        self.name = name
        self.borrowed_books = []

    def can_borrow(self):
        return len(self.borrowed_books) < 5

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "name": self.name,
            "borrowed_books": self.borrowed_books
        }

    @staticmethod
    def from_dict(data):
        student = Student(data["student_id"], data["name"])
        student.borrowed_books = data["borrowed_books"]
        return student