# Web servis – API pregled

BookTracker koristi Flask kao Python web servis. HTML stranice koriste iste backend rute, a JSON API je dostupan za CRUD operacije i dohvat statistike.

## Books

- `GET /api/books` – dohvat svih knjiga
- `POST /api/books` – kreiranje knjige
- `PUT /api/books/<id>` – ažuriranje knjige
- `PATCH /api/books/<id>` – parcijalno ažuriranje knjige
- `DELETE /api/books/<id>` – brisanje knjige

## Authors

- `GET /api/authors`
- `POST /api/authors`
- `DELETE /api/authors/<id>`

## Statistics

- `GET /api/statistics` – podaci za Chart.js vizualizacije

## Specifične funkcionalnosti

- praćenje trenutne stranice i postotka napretka
- sesije čitanja koje automatski ažuriraju napredak
- automatska promjena statusa `Want to Read` → `Reading` → `Completed`
- pretraživanje i filtriranje knjiga
- statistika po statusu i žanru
- kumulativni broj pročitanih stranica kroz vrijeme
