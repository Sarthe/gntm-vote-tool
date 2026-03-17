# GNTM Vote Tool

Dieses Projekt besteht aus zwei Hauptteilen:

- **Frontend:** Mobile-optimierte Angular-App für Kandidaten-Ranking, Authentifizierung, Admin-Trigger für Scraper, Übersicht aller Rankings.
- **Scraper:** Python FastAPI-Service (Dockerized), der die Kandidatenliste von Joyn abruft und Firestore aktualisiert.

## Projektstruktur

- `/frontend` – Angular Web-App (TypeScript, Angular Material, Firebase)
- `/scraper` – Python FastAPI Scraper (Docker)

## Features
- Mobile-First UI (Angular Material)
- Authentifizierung (Firebase Auth)
- Kandidaten-Ranking (Drag & Drop, getrennt nach Männern/Frauen)
- Übersicht: Beliebteste Kandidaten, alle Rankings sichtbar
- Admin-Bereich: Scraper manuell triggern & Zeitplan setzen
- Scraper: Holt Kandidaten von Joyn, aktualisiert Firestore, Dockerized

## Setup

### Frontend
Siehe `/frontend/README.md`

### Scraper
Siehe `/scraper/README.md`

### API & Admin-UI
- Scraper-API: siehe `/scraper/README.md` (Endpoints für Trigger & Zeitplan)
- Admin-UI: erreichbar unter `/admin/scraper` (nur für Admins sichtbar)

---

> Für Details zu Datenmodell und API siehe die jeweiligen Unterordner und FirestoreDataModel.md.
