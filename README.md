# BookTracker

Web aplikacija za upravljanje osobnom knjižnicom i praćenje čitanja knjiga.

## Opis projekta

BookTracker omogućuje korisniku vođenje osobne knjižnice i praćenje napretka u čitanju. Korisnik može upravljati knjigama i autorima, pratiti status i napredak čitanja te bilježiti sesije čitanja.

Aplikacija koristi SQLite bazu podataka i omogućuje pretraživanje, filtriranje i pregled osnovne statistike čitanja.

## Funkcionalnosti

- dodavanje, pregled, uređivanje i brisanje knjiga
- dodavanje i pregled autora
- brisanje autora koji nije povezan s knjigama
- upravljanje sesijama čitanja
- praćenje statusa knjige:
  - Want to Read
  - Reading
  - Completed
  - Abandoned
- automatsko praćenje napretka čitanja
- automatska promjena statusa prema napretku
- pretraživanje knjiga prema naslovu i autoru
- filtriranje knjiga prema statusu i žanru
- ocjenjivanje knjiga od 1 do 5
- dashboard s osnovnim statistikama
- grafički prikaz statistike čitanja

## Tehnologije

- Python
- Flask
- PonyORM
- SQLite
- HTML/CSS
- Bootstrap
- JavaScript
- Chart.js
- Docker

## Pokretanje aplikacije

Za pokretanje aplikacije potrebno je imati instaliran Docker.

### 1. Kloniranje repozitorija

```bash
git clone <https://github.com/Dorotea00/BookTracker.git>
cd BookTracker