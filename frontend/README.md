# Frontend – GNTM Vote Tool

## Setup

1. Node.js & npm installieren
2. Angular CLI installieren: `npm install -g @angular/cli`
3. Im `frontend`-Verzeichnis: `npm install`
4. Firebase-Projekt konfigurieren (siehe `.env` oder `environment.ts`)
5. Starten: `ng serve`

## Features
- Mobile-First UI (Angular Material)
- Authentifizierung (Firebase Auth)
- Kandidaten-Ranking (Drag & Drop, getrennt nach Männern/Frauen)
- Übersicht: Beliebteste Kandidaten, alle Rankings sichtbar
- Admin-Bereich: Scraper manuell triggern & Zeitplan setzen

## Ordnerstruktur
- `/src/app/auth` – Authentifizierung
- `/src/app/candidates` – Kandidaten-Logik
- `/src/app/rankings` – Rangfolgen-Logik
- `/src/app/overview` – Übersicht
- `/src/app/admin` – Admin-Bereich

---

> Platzhalter für weitere Details und Konfigurationshinweise.
