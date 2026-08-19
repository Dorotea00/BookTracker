from datetime import date
from pony.orm import PrimaryKey, Required, Optional, Set, db_session, select

from database import db


class Author(db.Entity):
    id = PrimaryKey(int, auto=True)
    name = Required(str, 80)
    surname = Required(str, 80)
    books = Set("Book")

    def full_name(self):
        return f"{self.name} {self.surname}"


class Book(db.Entity):
    id = PrimaryKey(int, auto=True)
    title = Required(str, 200)
    author = Required(Author, column="author_id")
    genre = Required(str, 80)
    year = Required(int, size=16)
    pages = Required(int)
    status = Required(str, default="Want to Read")
    rating = Optional(float)
    current_page = Required(int, default=0)
    date_added = Required(date, default=date.today)
    reading_sessions = Set("ReadingSession")

    def progress_percent(self):
        if self.pages <= 0:
            return 0
        return round(min(max(self.current_page / self.pages * 100, 0), 100), 1)


class ReadingSession(db.Entity):
    id = PrimaryKey(int, auto=True)
    book = Required(Book, column="book_id")
    pages_read = Required(int)
    date = Required(date)
    minutes = Required(int)


db.generate_mapping(create_tables=True)


@db_session
def seed_demo_data():
    if select(a for a in Author).count() > 0:
        return

    authors = [
        Author(name="George", surname="Orwell"),
        Author(name="J.R.R.", surname="Tolkien"),
        Author(name="Frank", surname="Herbert"),
        Author(name="Jane", surname="Austen"),
    ]

    books = [
        Book(title="1984", author=authors[0], genre="Dystopian", year=1949, pages=328, status="Completed", rating=5, current_page=328),
        Book(title="The Hobbit", author=authors[1], genre="Fantasy", year=1937, pages=310, status="Reading", rating=None, current_page=176),
        Book(title="Dune", author=authors[2], genre="Science Fiction", year=1965, pages=412, status="Want to Read", rating=None, current_page=0),
        Book(title="Pride and Prejudice", author=authors[3], genre="Romance", year=1813, pages=432, status="Completed", rating=4.5, current_page=432),
    ]

    ReadingSession(book=books[0], pages_read=60, date=date(2026, 8, 10), minutes=80)
    ReadingSession(book=books[0], pages_read=75, date=date(2026, 8, 11), minutes=95)
    ReadingSession(book=books[1], pages_read=45, date=date(2026, 8, 14), minutes=55)
    ReadingSession(book=books[1], pages_read=50, date=date(2026, 8, 17), minutes=65)
