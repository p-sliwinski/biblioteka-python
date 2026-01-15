class Loan:
    def __init__(self, student_id, book_title, due_date):
        self.student_id = student_id
        self.book_title = book_title
        self.due_date = due_date

    def to_dict(self):
        return {
            "student_id": self.student_id,
            "book_title": self.book_title,
            "due_date": self.due_date
        }

    @staticmethod
    def from_dict(data):
        return Loan(
            data["student_id"],
            data["book_title"],
            data["due_date"]
        )