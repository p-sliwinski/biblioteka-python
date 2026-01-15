class Book:
    def __init__(self, title, author, year, pages, copies):
        self.title = title
        self.author = author
        self.year = year
        self.pages = pages
        self.copies = copies

    def to_dict(self):
        return {
            "title": self.title,
            "author": self.author,
            "year": self.year,
            "pages": self.pages,
            "copies": self.copies
        }

    @staticmethod
    def from_dict(data):
        return Book(
            data["title"],
            data["author"],
            data["year"],
            data["pages"],
            data["copies"]
        )