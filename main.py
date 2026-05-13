import datetime
import json
import os


class Base:
    def __init__(self):

        now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

        self.created_at = now
        self.updated_at = now

    def update_time(self):
        self.updated_at = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")


class Book(Base):

    @staticmethod
    def get_next_book_number():

        count = 0

        for file in os.listdir():

            if file.startswith("book") and file.endswith(".json"):
                count += 1

        return count + 1

    def __init__(self, title, author, year, genre):

        super().__init__()

        self.title = title
        self.author = author
        self.year = year
        self.genre = genre
        self.isborrowed = False

        self.book_id = f"B{Book.get_next_book_number():03}"

        self.filename = f"{self.book_id}.json"

        self.save_to_json()

    def save_to_json(self):

        data = {

            "book_id": self.book_id,
            "created_at": self.created_at,
            "updated_at": self.updated_at,

            "title": self.title,
            "author": self.author,
            "year": self.year,
            "genre": self.genre,
            "isborrowed": self.isborrowed
        }

        with open(self.filename, "w") as file:
            json.dump(data, file, indent=4)

    @classmethod
    def load_book(cls, filename):

        with open(filename, "r") as file:
            data = json.load(file)

        book = cls.__new__(cls)

        book.book_id = data["book_id"]
        book.created_at = data["created_at"]
        book.updated_at = data["updated_at"]

        book.title = data["title"]
        book.author = data["author"]
        book.year = data["year"]
        book.genre = data["genre"]
        book.isborrowed = data["isborrowed"]

        book.filename = filename

        return book

    def display_info(self):

        status = "Borrowed" if self.isborrowed else "Available"

        print(f"Book ID: {self.book_id}")
        print(f"Title: {self.title}")
        print(f"Author: {self.author}")
        print(f"Year: {self.year}")
        print(f"Genre: {self.genre}")
        print(f"Status: {status}")

    def borrow_book(self):

        self.isborrowed = True

        self.update_time()

        self.save_to_json()



book1 = Book("1984", "George Orwell", 1949, "Dystopian")

book1.display_info()

print()

loaded_book = Book.load_book("B001.json")

print("Loaded Book:")
loaded_book.display_info()