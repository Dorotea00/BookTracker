# Model baze podataka

BookTracker koristi SQLite bazu i PonyORM.

## Author

- `id` – primarni ključ
- `name` – ime autora
- `surname` – prezime autora

## Book

- `id` – primarni ključ
- `title` – naslov
- `author_id` – strani ključ prema autoru
- `genre` – žanr
- `year` – godina izdanja
- `pages` – ukupan broj stranica
- `status` – Want to Read / Reading / Completed / Abandoned
- `rating` – ocjena 1–5
- `current_page` – trenutno pročitana stranica
- `date_added` – datum dodavanja

## ReadingSession

- `id` – primarni ključ
- `book_id` – strani ključ prema knjizi
- `pages_read` – broj pročitanih stranica u sesiji
- `date` – datum sesije
- `minutes` – trajanje sesije u minutama

## Relacije

- Jedan autor ima više knjiga: `Author 1:N Book`
- Jedna knjiga ima više sesija čitanja: `Book 1:N ReadingSession`
