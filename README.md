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
- Kokoro TTS API unter: **http://localhost:8880**
  - Web Player: **http://localhost:8880/web/**
  - API Docs: **http://localhost:8880/docs**
- SearXNG Websuche unter: **http://localhost:8888**
- OpenAI Edge TTS unter: **http://localhost:5050**

## 2. Kokoro TTS Service

Kokoro is a fast text-to-speech (TTS) service running locally, compatible with OpenAI's TTS API format.

### Features

- **67 voice packs** included
- **OpenAI-compatible API** (drop-in replacement)
- **Web player** interface for testing
- **FastAPI** backend with automatic docs

### Usage

**OpenAI-compatible endpoint:**
```bash
curl -X POST http://localhost:8880/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{
    "model": "kokoro",
    "input": "Hello, this is a test",
    "voice": "af_heart"
  }' \
  --output speech.mp3
```

**Available voices:** Visit http://localhost:8880/docs to see all 67 available voices.

**Integration with Open WebUI:** You can configure Open WebUI to use Kokoro for TTS by setting the TTS API URL to `http://kokoro-tts:8880` in the admin settings (use the container name for inter-container communication).

## 3. SearXNG Web Search Service

SearXNG is available as a dedicated Docker container in the same Compose stack.

### Usage

**Search endpoint:**
```bash
curl "http://localhost:8888/search?q=openwebui"
```

**Integration with Open WebUI:** Use `http://searxng:8080/search?q=<query>` as the search URL from inside the Compose network.

**Configuration note:** `websearch/config/settings.yml` keeps `html` and `json` enabled in `search.formats`, which is required for Open WebUI web search integration.

## 4. OpenAI Edge TTS Service

OpenAI Edge TTS is available as a dedicated Docker container for the Open WebUI audio stack.

### Usage

**OpenAI-compatible TTS endpoint:**
```bash
curl -X POST http://localhost:5050/v1/audio/speech \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer your_api_key_here" \
  -d '{"input":"Hello from Open WebUI","voice":"de-DE-SeraphinaMultilingualNeural"}' \
  --output test.mp3
```

**Open WebUI admin settings:**
- TTS engine: `OpenAI`
- TTS API Base URL: `http://openai-edge-tts:5050/v1`
- API key: `your_api_key_here`
- Model: `tts-1-hd`
- Voice baseline for German: `de-DE-SeraphinaMultilingualNeural`

**Container-side baseline:** the compose stack defaults to the same German voice and a `0.99` speed setting.

## 5. Container Lifecycle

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

## 6. Datenpersistenz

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

## 7. Helpful Commands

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

## 8. Additional Documentation

- **[Monitoring and Observability Tools](Monitoring%20and%20Observability%20Tools.md)** - Overview of monitoring solutions (Uptime Kuma, Open WebUI Analytics, OpenTelemetry)
- **[OpenTelemetry Concept and Setup](OpenTelemetry%20Concept%20and%20Setup.md)** - Understanding OpenTelemetry and how to configure it for Open WebUI

