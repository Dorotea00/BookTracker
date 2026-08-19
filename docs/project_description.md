# BookTracker – opis projekta za prijavu teme

## Naziv projekta

**BookTracker – web aplikacija za upravljanje osobnom knjižnicom i praćenje čitanja**

## Kratki opis

BookTracker je web aplikacija namijenjena korisnicima koji žele imati pregled nad svojom osobnom knjižnicom i napretkom čitanja. Aplikacija omogućuje evidenciju knjiga i autora, praćenje statusa knjiga te bilježenje pojedinačnih sesija čitanja.

Korisnik može dodati novu knjigu, urediti ili obrisati postojeću knjigu, upravljati autorima, pretraživati i filtrirati knjige, dodijeliti ocjenu te bilježiti broj pročitanih stranica i vrijeme provedeno u čitanju.

Aplikacija koristi SQLite bazu podataka i PonyORM za rad s podacima. Posebne funkcionalnosti uključuju automatski izračun postotka napretka knjige, automatsku promjenu statusa knjige te statistički prikaz podataka pomoću Chart.js biblioteke.

## Cilj

Cilj projekta je izraditi vlastiti web servis koji demonstrira povezivanje backend dijela, relacijske baze podataka, ORM-a i HTML/CSS frontenda. Projekt omogućuje primjenu CRUD operacija i dodatnih funkcionalnosti na stvarnom primjeru osobne knjižnice.

## Korisnik i poslovni kontekst

Glavni korisnik je osoba koja čita veći broj knjiga i želi zamijeniti bilješke u bilježnici ili zasebnim dokumentima jednom centraliziranom aplikacijom. Aplikacija može biti korisna i maloj knjižari, čitateljskom klubu ili knjižničnom projektu kao jednostavan alat za praćenje knjižnog fonda i aktivnosti čitanja.

## Funkcionalnosti

- CRUD nad knjigama
- CRUD nad autorima u opsegu potrebnom za aplikaciju
- CRUD nad sesijama čitanja
- pretraživanje knjiga
- filtriranje prema statusu i žanru
- ocjenjivanje knjiga
- praćenje napretka po stranicama
- automatsko upravljanje statusom knjige
- dashboard s osnovnim pokazateljima
- statistika pomoću Chart.js
- JSON API rute za knjige i autore
- Dockerizirano pokretanje aplikacije
