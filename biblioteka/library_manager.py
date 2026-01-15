import json
import os
from book import Book
from student import Student
from loan import Loan


class Library:
    def __init__(self):
        self.books = []
        self.students = []
        self.loans = []
        self.load_data()

    def load_data(self):
        self.books = self._load_json("data/books.json", Book)
        self.students = self._load_json("data/students.json", Student)
        self.loans = self._load_json("data/loans.json", Loan)

    def save_data(self):
        self._save_json("data/books.json", self.books)
        self._save_json("data/students.json", self.students)
        self._save_json("data/loans.json", self.loans)

    def _load_json(self, path, cls):
        if not os.path.exists(path):
            return []
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            return [cls.from_dict(item) for item in data]

    def _save_json(self, path, objects):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as f:
            json.dump(
                [obj.to_dict() for obj in objects],
                f,
                indent=4,
                ensure_ascii=False
            )

    def list_books(self):
        return self.books

    def add_book(self, title, author, year, pages, copies):
        self.books.append(Book(title, author, year, pages, copies))
        self.save_data()

    def remove_book(self, title):
        self.books = [b for b in self.books if b.title != title]
        self.save_data()

    def edit_book(self, title, new_copies):
        for book in self.books:
            if book.title == title:
                book.copies = new_copies
                self.save_data()
                return True
        return False

    def add_student(self, student_id, name):
        if len(self.students) >= 15:
            return False
        self.students.append(Student(student_id, name))
        self.save_data()
        return True

    def find_student(self, student_id):
        for s in self.students:
            if s.student_id == student_id:
                return s
        return None

    def borrow_book(self, student_id, book_title, due_date):
        student = self.find_student(student_id)
        if not student or not student.can_borrow():
            return False

        for book in self.books:
            if book.title == book_title and book.copies > 0:
                book.copies -= 1
                student.borrowed_books.append(book_title)
                self.loans.append(Loan(student_id, book_title, due_date))
                self.save_data()
                return True
        return False

    def return_book(self, student_id, book_title):
        student = self.find_student(student_id)
        if not student or book_title not in student.borrowed_books:
            return False

        student.borrowed_books.remove(book_title)

        for book in self.books:
            if book.title == book_title:
                book.copies += 1

        self.loans = [
            l for l in self.loans
            if not (l.student_id == student_id and l.book_title == book_title)
        ]

        self.save_data()
        return True

    def overdue_loans(self, today):
        return [l for l in self.loans if l.due_date < today]
