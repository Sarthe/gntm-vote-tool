# Scraper – GNTM Vote Tool

## Setup (lokal)

1. Python 3.10+ installieren
2. Im `scraper`-Verzeichnis: `pip install -r requirements.txt`
3. Starten: `uvicorn main:app --reload`

## Docker

1. Im `scraper`-Verzeichnis:
   - `docker build -t gntm-scraper .`
   - `docker run -p 8000:8000 gntm-scraper`

## API Endpoints

- `POST   /scrape` – Scraper manuell triggern
- `POST   /scrape/next-run` – Nächsten Scrape-Zeitpunkt setzen (ISO-String)
- `GET    /scrape/next-run` – Nächsten Scrape-Zeitpunkt abfragen
- `GET    /health` – Healthcheck

## Beispiel für POST /scrape/next-run
```json
{
  "nextRun": "2026-03-21T12:00:00"
}
```

---

> Für Firestore-Anbindung und echtes Scraping siehe weitere Implementierungsschritte.
