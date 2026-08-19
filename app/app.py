from datetime import date, datetime
from pathlib import Path

from flask import Flask, abort, flash, jsonify, redirect, render_template, request, url_for
from pony.orm import db_session, desc, select

from database import db
from models import Author, Book, ReadingSession, seed_demo_data

BASE_DIR = Path(__file__).resolve().parent.parent
app = Flask(__name__)
app.config["SECRET_KEY"] = "booktracker-development-secret"

with db_session:
    seed_demo_data()


def get_book_or_404(book_id):
    book = Book.get(id=book_id)
    if not book:
        abort(404)
    return book


def parse_book_form(form):
    errors = []
    title = form.get("title", "").strip()
    genre = form.get("genre", "").strip()
    author_id = form.get("author_id", "").strip()
    status = form.get("status", "Want to Read")
    rating_raw = form.get("rating", "").strip()
    year_raw = form.get("year", "").strip()
    pages_raw = form.get("pages", "").strip()
    current_page_raw = form.get("current_page", "0").strip()

    if not title:
        errors.append("Naslov knjige je obavezan.")
    if not genre:
        errors.append("Žanr je obavezan.")

    try:
        author_id = int(author_id)
        author = Author.get(id=author_id)
        if not author:
            errors.append("Odabrani autor ne postoji.")
    except ValueError:
        author = None
        errors.append("Autor nije valjan.")

    try:
        year = int(year_raw)
        if year < 0 or year > date.today().year + 1:
            errors.append("Godina izdanja nije valjana.")
    except ValueError:
        year = 0
        errors.append("Godina mora biti cijeli broj.")

    try:
        pages = int(pages_raw)
        if pages <= 0:
            errors.append("Broj stranica mora biti veći od 0.")
    except ValueError:
        pages = 0
        errors.append("Broj stranica mora biti cijeli broj.")

    try:
        current_page = int(current_page_raw)
        if current_page < 0 or current_page > pages:
            errors.append("Trenutna stranica mora biti između 0 i ukupnog broja stranica.")
    except ValueError:
        current_page = 0
        errors.append("Trenutna stranica mora biti cijeli broj.")

    rating = None
    if rating_raw:
        try:
            rating = float(rating_raw)
            if rating < 1 or rating > 5:
                errors.append("Ocjena mora biti između 1 i 5.")
        except ValueError:
            errors.append("Ocjena mora biti broj između 1 i 5.")

    if status not in {"Want to Read", "Reading", "Completed", "Abandoned"}:
        errors.append("Odabran je neispravan status.")

    return {
        "title": title,
        "author": author,
        "genre": genre,
        "year": year,
        "pages": pages,
        "status": status,
        "rating": rating,
        "current_page": current_page,
    }, errors


@app.get("/")
@db_session
def index():
    books = list(select(b for b in Book).order_by(desc(Book.date_added))[:6])
    total_books = select(b for b in Book).count()
    completed = select(b for b in Book if b.status == "Completed").count()
    reading = select(b for b in Book if b.status == "Reading").count()
    total_pages = sum(b.pages for b in Book.select())
    read_pages = sum(b.current_page for b in Book.select())
    overall_progress = round(read_pages / total_pages * 100, 1) if total_pages else 0
    return render_template(
        "index.html",
        books=books,
        total_books=total_books,
        completed=completed,
        reading=reading,
        total_pages=total_pages,
        read_pages=read_pages,
        overall_progress=overall_progress,
    )


@app.get("/books")
@db_session
def books():
    query = request.args.get("q", "").strip()
    status = request.args.get("status", "").strip()
    genre = request.args.get("genre", "").strip()

    book_list = list(select(b for b in Book).order_by(Book.title))
    if query:
        q = query.lower()
        book_list = [b for b in book_list if q in b.title.lower() or q in b.author.name.lower() or q in b.author.surname.lower()]
    if status:
        book_list = [b for b in book_list if b.status == status]
    if genre:
        book_list = [b for b in book_list if b.genre == genre]

    genres = sorted({b.genre for b in Book.select()})
    authors = list(select(a for a in Author).order_by(Author.surname, Author.name))
    return render_template("books.html", books=book_list, genres=genres, authors=authors, query=query, status=status, genre=genre)


@app.get("/books/new")
@db_session
def new_book():
    authors = list(select(a for a in Author).order_by(Author.surname, Author.name))
    return render_template("book_form.html", book=None, authors=authors, page_title="Dodaj knjigu")


@app.post("/books")
@db_session
def create_book():
    data, errors = parse_book_form(request.form)
    authors = list(select(a for a in Author).order_by(Author.surname, Author.name))
    if errors:
        for error in errors:
            flash(error, "danger")
        return render_template("book_form.html", book=None, authors=authors, page_title="Dodaj knjigu", form=request.form), 400

    Book(**data)
    flash("Knjiga je uspješno dodana.", "success")
    return redirect(url_for("books"))


@app.get("/books/<int:book_id>")
@db_session
def book_detail(book_id):
    book = get_book_or_404(book_id)
    sessions = list(select(s for s in ReadingSession if s.book == book).order_by(desc(ReadingSession.date)))
    return render_template("book_detail.html", book=book, sessions=sessions, current_date=date.today().isoformat())


@app.get("/books/<int:book_id>/edit")
@db_session
def edit_book(book_id):
    book = get_book_or_404(book_id)
    authors = list(select(a for a in Author).order_by(Author.surname, Author.name))
    return render_template("book_form.html", book=book, authors=authors, page_title="Uredi knjigu")


@app.post("/books/<int:book_id>")
@db_session
def update_book(book_id):
    book = get_book_or_404(book_id)
    data, errors = parse_book_form(request.form)
    authors = list(select(a for a in Author).order_by(Author.surname, Author.name))
    if errors:
        for error in errors:
            flash(error, "danger")
        return render_template("book_form.html", book=book, authors=authors, page_title="Uredi knjigu", form=request.form), 400

    book.set(**data)
    flash("Knjiga je uspješno ažurirana.", "success")
    return redirect(url_for("book_detail", book_id=book.id))


@app.post("/books/<int:book_id>/delete")
@db_session
def delete_book(book_id):
    book = get_book_or_404(book_id)
    for session in list(book.reading_sessions):
        session.delete()
    book.delete()
    flash("Knjiga je obrisana.", "success")
    return redirect(url_for("books"))


@app.get("/authors")
@db_session
def authors():
    author_list = list(select(a for a in Author).order_by(Author.surname, Author.name))
    return render_template("authors.html", authors=author_list)


@app.post("/authors")
@db_session
def create_author():
    name = request.form.get("name", "").strip()
    surname = request.form.get("surname", "").strip()
    if not name or not surname:
        flash("Ime i prezime autora su obavezni.", "danger")
        return redirect(url_for("authors"))
    Author(name=name, surname=surname)
    flash("Autor je uspješno dodan.", "success")
    return redirect(url_for("authors"))


@app.post("/authors/<int:author_id>/delete")
@db_session
def delete_author(author_id):
    author = Author.get(id=author_id)
    if not author:
        abort(404)
    if author.books:
        flash("Autor se ne može obrisati dok ima povezane knjige.", "danger")
        return redirect(url_for("authors"))
    author.delete()
    flash("Autor je obrisan.", "success")
    return redirect(url_for("authors"))


@app.post("/reading-sessions")
@db_session
def create_reading_session():
    book_id = request.form.get("book_id", "").strip()
    pages_raw = request.form.get("pages_read", "").strip()
    date_raw = request.form.get("date", "").strip()
    minutes_raw = request.form.get("minutes", "").strip()

    try:
        book = Book.get(id=int(book_id))
        pages_read = int(pages_raw)
        reading_date = datetime.strptime(date_raw, "%Y-%m-%d").date()
        minutes = int(minutes_raw)
    except (ValueError, TypeError):
        flash("Podaci sesije čitanja nisu valjani.", "danger")
        return redirect(url_for("books"))

    if not book or pages_read <= 0 or minutes <= 0:
        flash("Knjiga, broj stranica i trajanje moraju biti valjani.", "danger")
        return redirect(url_for("book_detail", book_id=book.id if book else 0))

    new_page = min(book.pages, book.current_page + pages_read)
    actual_pages = new_page - book.current_page
    ReadingSession(book=book, pages_read=actual_pages, date=reading_date, minutes=minutes)
    book.current_page = new_page

    if book.current_page == book.pages:
        book.status = "Completed"
    elif book.status == "Want to Read":
        book.status = "Reading"

    flash("Sesija čitanja je spremljena i napredak je ažuriran.", "success")
    return redirect(url_for("book_detail", book_id=book.id))


@app.post("/reading-sessions/<int:session_id>/delete")
@db_session
def delete_reading_session(session_id):
    session = ReadingSession.get(id=session_id)
    if not session:
        abort(404)
    book_id = session.book.id
    book = session.book
    book.current_page = max(0, book.current_page - session.pages_read)
    if book.current_page < book.pages and book.status == "Completed":
        book.status = "Reading"
    session.delete()
    flash("Sesija čitanja je obrisana.", "success")
    return redirect(url_for("book_detail", book_id=book_id))


@app.get("/statistics")
@db_session
def statistics():
    return render_template("statistics.html")


@app.get("/api/statistics")
@db_session
def statistics_api():
    status_order = ["Want to Read", "Reading", "Completed", "Abandoned"]
    status_counts = {status: select(b for b in Book if b.status == status).count() for status in status_order}
    genre_counts = {}
    for book in select(b for b in Book):
        genre_counts[book.genre] = genre_counts.get(book.genre, 0) + 1
    genre_rows = sorted(genre_counts.items(), key=lambda item: item[1], reverse=True)

    sessions = list(select(s for s in ReadingSession).order_by(ReadingSession.date))
    cumulative = 0
    dates = []
    page_values = []
    for session in sessions:
        cumulative += session.pages_read
        dates.append(session.date.isoformat())
        page_values.append(cumulative)

    return jsonify(
        status_labels=status_order,
        status_values=[status_counts[s] for s in status_order],
        genre_labels=[row[0] for row in genre_rows],
        genre_values=[row[1] for row in genre_rows],
        reading_dates=dates,
        reading_pages=page_values,
    )


@app.get("/api/books")
@db_session
def books_api():
    return jsonify([
        {
            "id": b.id,
            "title": b.title,
            "author": b.author.full_name(),
            "genre": b.genre,
            "year": b.year,
            "pages": b.pages,
            "current_page": b.current_page,
            "progress": b.progress_percent(),
            "status": b.status,
            "rating": b.rating,
        }
        for b in select(b for b in Book).order_by(Book.title)
    ])


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)

@app.post("/api/books")
@db_session
def api_create_book():
    payload = request.get_json(silent=True) or {}
    required = ["title", "author_id", "genre", "year", "pages"]
    missing = [key for key in required if key not in payload]
    if missing:
        return jsonify(error=f"Nedostaju polja: {', '.join(missing)}"), 400
    try:
        author = Author.get(id=int(payload["author_id"]))
        book = Book(
            title=str(payload["title"]).strip(),
            author=author,
            genre=str(payload["genre"]).strip(),
            year=int(payload["year"]),
            pages=int(payload["pages"]),
            status=str(payload.get("status", "Want to Read")),
            rating=float(payload["rating"]) if payload.get("rating") is not None else None,
            current_page=int(payload.get("current_page", 0)),
        )
    except (ValueError, TypeError):
        return jsonify(error="Podaci knjige nisu valjani."), 400
    if not author or not book.title or not book.genre or book.pages <= 0 or book.current_page < 0 or book.current_page > book.pages:
        return jsonify(error="Podaci knjige nisu valjani."), 400
    return jsonify({"id": book.id, "message": "Knjiga je dodana."}), 201


@app.route("/api/books/<int:book_id>", methods=["PUT", "PATCH"])
@db_session
def api_update_book(book_id):
    book = Book.get(id=book_id)
    if not book:
        return jsonify(error="Knjiga ne postoji."), 404
    payload = request.get_json(silent=True) or {}
    try:
        if "title" in payload:
            book.title = str(payload["title"]).strip()
        if "author_id" in payload:
            author = Author.get(id=int(payload["author_id"]))
            if not author:
                return jsonify(error="Autor ne postoji."), 400
            book.author = author
        if "genre" in payload:
            book.genre = str(payload["genre"]).strip()
        if "year" in payload:
            book.year = int(payload["year"])
        if "pages" in payload:
            book.pages = int(payload["pages"])
        if "status" in payload:
            book.status = str(payload["status"])
        if "rating" in payload:
            book.rating = float(payload["rating"]) if payload["rating"] is not None else None
        if "current_page" in payload:
            book.current_page = int(payload["current_page"])
    except (ValueError, TypeError):
        return jsonify(error="Podaci nisu valjani."), 400
    if not book.title or not book.genre or book.pages <= 0 or book.current_page < 0 or book.current_page > book.pages:
        return jsonify(error="Podaci knjige nisu valjani."), 400
    return jsonify({"message": "Knjiga je ažurirana.", "id": book.id})


@app.delete("/api/books/<int:book_id>")
@db_session
def api_delete_book(book_id):
    book = Book.get(id=book_id)
    if not book:
        return jsonify(error="Knjiga ne postoji."), 404
    book.delete()
    return jsonify(message="Knjiga je obrisana.")


@app.get("/api/authors")
@db_session
def api_authors():
    return jsonify([{"id": a.id, "name": a.name, "surname": a.surname, "book_count": len(a.books)} for a in select(a for a in Author).order_by(Author.surname, Author.name)])


@app.post("/api/authors")
@db_session
def api_create_author():
    payload = request.get_json(silent=True) or {}
    name = str(payload.get("name", "")).strip()
    surname = str(payload.get("surname", "")).strip()
    if not name or not surname:
        return jsonify(error="Ime i prezime su obavezni."), 400
    author = Author(name=name, surname=surname)
    return jsonify({"id": author.id, "message": "Autor je dodan."}), 201


@app.delete("/api/authors/<int:author_id>")
@db_session
def api_delete_author(author_id):
    author = Author.get(id=author_id)
    if not author:
        return jsonify(error="Autor ne postoji."), 404
    if author.books:
        return jsonify(error="Autor se ne može obrisati dok ima povezane knjige."), 409
    author.delete()
    return jsonify(message="Autor je obrisan.")
