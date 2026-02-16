# Open WebUI Setup

Open WebUI läuft als Docker Compose Stack und verbindet sich mit deinem lokalen Ollama.

## 1. Installation & Setup

### Prerequisites

- Docker Desktop installiert
- Ollama lokal am laufen (auf Port 11434)

### Environment konfigurieren

Rename `.env.example` zu `.env` und füge deine eigenen Werte ein:

```bash
cp .env.example .env
```

Bearbeite `.env` und setze:
- `OLLAMA_BASE_URL` (bereits konfiguriert: `http://host.docker.internal:11434`)
- Custom API Keys für Tools/Funktionen (falls benötigt)

**Wichtig:** API Keys für LLM-Provider (OpenAI, Anthropic, etc.) werden **direkt in Open WebUI** gesetzt unter Settings → Connections/Admin Settings.

### Stack starten

```bash
docker-compose up -d
```

- Open WebUI ist verfügbar unter: **http://localhost:8088**
- Grafana (LGTM Observability) unter: **http://localhost:3000**

## 2. Container Lifecycle

### Nach `.env` Änderungen

Docker Compose erkennt Änderungen automatisch und startet nur betroffene Services neu:

```bash
docker-compose up -d
```

Dies:
- Startet neue Services
- Startet Services mit geänderten ENV-Variablen neu
- Lässt unveränderte Services laufen

### Stack stoppen/starten

```bash
# Stoppen (Container werden gestoppt, aber nicht gelöscht)
docker-compose stop

# Starten (ohne neu zu bauen)
docker-compose start

# Komplett herunterfahren (Container werden gelöscht, Volumes bleiben)
docker-compose down
```

### Update auf neue Version

```bash
# 1. Neue Images ziehen
docker-compose pull

# 2. Stack mit neuen Images neu starten
docker-compose up -d
```

Compose erstellt automatisch neue Container aus den neuen Images und ersetzt die alten.

## 3. Datenpersistenz

**Alle Daten** (Chats, Prompts, User-Einstellungen) werden im Docker Volume `open-webui` gespeichert.

**Wichtig:**
- `docker-compose down` = Container weg, **Daten bleiben**
- `docker-compose down -v` = Container **und Volumes** (Daten) werden gelöscht ⚠️

### Backup/Restore

```bash
# Backup erstellen
docker run --rm -v open-webui:/data -v $(pwd):/backup alpine tar czf /backup/open-webui-backup.tar.gz -C /data .

# Backup wiederherstellen
docker run --rm -v open-webui:/data -v $(pwd):/backup alpine sh -c "cd /data && tar xzf /backup/open-webui-backup.tar.gz"
```

## 4. Helpful Commands

### Logs anzeigen

```bash
# Live Logs aller Services
docker-compose logs -f

# Live Logs nur Open WebUI
docker-compose logs -f open-webui

# Letzte 100 Zeilen
docker-compose logs --tail 100 open-webui
```

### Status prüfen

```bash
# Alle laufenden Container
docker-compose ps

# System-weit
docker ps
```

### Umgebungsvariablen checken

```bash
docker exec open-webui env | grep -E 'OLLAMA|OTEL'
```

### Ollama Status (lokal)

```bash
# Installierte Modelle
ollama list

# Aktuell laufende Modelle
ollama ps

# Modell stoppen (um VRAM freizugeben)
ollama stop <model-name>
```

**Tipp:** Bei lokalen LLMs sollte nur **ein Modell gleichzeitig** laufen, sonst blockieren sie sich gegenseitig (VRAM/Memory).

### In Container shell springen

```bash
docker exec -it open-webui sh
```

## 5. Additional Documentation

- **[Monitoring and Observability Tools](Monitoring%20and%20Observability%20Tools.md)** - Overview of monitoring solutions (Uptime Kuma, Open WebUI Analytics, OpenTelemetry)
- **[OpenTelemetry Concept and Setup](OpenTelemetry%20Concept%20and%20Setup.md)** - Understanding OpenTelemetry and how to configure it for Open WebUI

