# Firestore Datenmodell – GNTM Vote Tool

## Collections & Felder

### 1. candidates
- **id**: string (Firestore-Dokument-ID)
- **name**: string
- **gender**: 'male' | 'female'
- **photoUrl**: string
- **active**: boolean (true = bewertbar, false = ausgeschieden)
- **createdAt**: timestamp
- **updatedAt**: timestamp

### 2. rankings
- **id**: string (Firestore-Dokument-ID)
- **userId**: string (Referenz auf User)
- **gender**: 'male' | 'female'
- **ranking**: string[] (Array von candidateIds, sortiert nach Platzierung)
- **timestamp**: timestamp (Zeitpunkt der Abgabe/Änderung)

### 3. users
- **id**: string (Firestore-Dokument-ID)
- **displayName**: string
- **email**: string
- **isAdmin**: boolean (optional, für Admin-Bereich)
- **createdAt**: timestamp

---

## Hinweise
- Nur Kandidaten mit `active: true` sind bewertbar.
- Pro User und Geschlecht gibt es immer nur eine aktuelle Rangfolge (alte können archiviert werden, falls gewünscht).
- Admins können Scraper triggern und Zeitplan setzen (`isAdmin: true`).
- Zeitstempel werden für Historie und Auswertungen genutzt.

---

> Dieses Datenmodell dient als Grundlage für die Firestore-Implementierung im Frontend und für den Scraper.
