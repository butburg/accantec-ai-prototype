# Technical Rollout Notes – Open Web UI

## 1. Kontext & Zielsetzung

Ziel ist ein iterativer interner Rollout von Open Web UI. In der ersten Phase liegt der Fokus auf Hosting, technischer Validierung und der Bewertung von Architektur‑, Kosten‑ und Governance-Aspekten. Ein produktiver Endnutzerbetrieb ist in dieser Phase nicht vorgesehen.

Open Web UI soll entweder On-Premise oder in Azure als Docker-basierte Lösung betrieben werden. Deployment, Infrastruktur und Zugänge werden durch dedizierte Kolleg\:innen verantwortet. Dieses Dokument bündelt technische Erkenntnisse aus der Testphase als Entscheidungs- und Diskussionsgrundlage für Architects, Clusterleitung und technisch affine Stakeholder.

---

## 2. Architektur & Deployment-Implikationen

### 2.1 Lokale Modelle und Skalierung

Open Web UI erlaubt den Einsatz leistungsfähiger lokaler LLMs. Die nutzbare Modellgröße und Performance hängen direkt von der verfügbaren Hardware bzw. vom Cloud-Budget ab. Dadurch ergibt sich ein großer Gestaltungsspielraum hinsichtlich Kosten, Latenz und Datenhoheit.

Die Skalierbarkeit der Laufzeitumgebung ist ein zentraler Faktor für die Deployment-Entscheidung:

- On-Premise: **Abhängig von vorhandener Server-Hardware (derzeit unbekannt)**
- Azure: Skalierung über Budget steuerbar

Neben Textgenerierung lassen sich auch weitere KI-Funktionen (z. B. Text-to-Speech, Speech-to-Text, Bildgenerierung) integrieren, teils über zusätzliche Docker-Container.

---

## 3. LLM-Integration & Protokolle

### 3.1 Lokale Modelle

- Anbindung lokaler Modelle über Ollama funktioniert stabil
- Modelle können zentral definiert, konfiguriert und gespeichert werden

### 3.2 Externe Modelle

- Einbindung externer Modelle erfolgt über API-Keys
- Nutzung des klassischen OpenAI-Chat-Protokolls
- Das neuere ChatGPT-Protokoll ist nicht nutzbar, da nicht Open Source

### 3.3 Modellverwaltung

- Mehrere LLM-Konfigurationen speicherbar
- Modelle können Gruppen zugewiesen und geteilt werden

---

## 4. Kosten- & Key-Management

Open Web UI bietet mehrere Möglichkeiten im Umgang mit API-Keys:

- Ein globaler Key für alle Nutzer
- Nutzer bringen eigene API-Keys mit
- Restriktive Mischformen (z. B. gruppenbasiert)
### 4.1 OpenAI API Key Strategie

**Aktueller Zustand:**
- Einsatz eines persönlichen OpenAI API Keys (nur nano Modell, öffentlich einsehbar)

**Geplante Lösung:**
- Dedizierter **OpenAI Organization API Key** statt persönlichem Key
- Alle OpenAI Modelle zugänglich für alle Open Web UI Nutzer
- Zentrale Kostenkontrolle und Nutzungsauswertung über OpenAI Dashboard
- Sichere Verwaltung durch Deployment-/Hosting-Team

**Budget-/Limit-Strategie:**
- Da Open Web UI nur **einen globalen API Key** zulässt, müssen Limits auf OpenAI-Seite gesetzt werden:
  - Monatliches Budget-Limit (z. B. USD 100/Monat)
  - Usage-Alerts bei Schwellwerten
  - Rate-Limits pro Minute (wenn nötig)
- Kosten sollten durch kostenlose Kontingente der ersten Stunden/Monat überschaubar bleiben
**Offene Fragestellungen:**

- **Wie erfolgt Kostenaufteilung und -zuordnung?**
- **Gibt es interne Statistiken oder Nutzungsanalysen in Open Web UI?**
- **Alternativ: Nutzung externer Monitoring- und Abrechnungsmechanismen (z. B. OpenAI-seitig)**

Diese Punkte sind für Governance, Controlling und spätere Skalierung relevant.

---

## 5. Integrierte Chat-Funktionen (Speech-to-Text, Bildgenerierung, Websuche)

### 5.1 Speech-to-Text Integration (Roadmap)

- Browserbasierte Standard-TTS-Ausgaben sind qualitativ unzureichend
- Das in Open Web UI vorhandene Default-TTS-Modell war im Test nicht lauffähig
- Erfolgreich getestet wurde ein separates lokales TTS-Modell: **Kokoro**
   - Betrieb in einem eigenen Docker-Container
   - Anbindung über Schnittstelle an Open Web UI
   - Stabile Funktion im Test

Die modulare Architektur erlaubt den parallelen Betrieb mehrerer spezialisierter KI-Services.

Open Web UI unterstützt lokal Whisper für STT-Funktionalität. Als erste Phase ist eine STT-Integration geplant:

**Phase 1: Lokale Whisper-Integration**
- Open Web UI nutzt lokal Whisper über Docker-Container
- Keine zusätzlichen API-Kosten
- Funktioniert vollständig offline/on-premise
- Engpässe: CPU-Last bei gleichzeitigen Anfragen

**Phase 2: Cloud-basierte STT (optional, später)**
- OpenAI Whisper API als Fallback/Alternative
- Benötigt dedizierten OpenAI API Key (siehe Abschnitt 6.3)
- Vorteile: Höhere Verarbeitungsgeschwindigkeit, bessere Spracherkennung
- Nachteil: Kosten-/Datenschutz-Abwägung notwendig

### 5.2 Bildgenerierung (API-basiert)

Für Rich-Chat-Anwendungsfälle mit Bildausgabe wird die Bildgenerierung über einen externen API-Provider angebunden.

**Setup (Phase 1):**
- Nutzung eines zentral verwalteten API Keys (kein persönlicher Key)
- Hinterlegung des Keys als Secret/Environment-Variable im Deployment
- Konfiguration des Image-Providers im Open Web UI Admin-Panel
- Modell-/Provider-Freigabe gruppenbasiert über das Rechtekonzept

**Betriebsimplikationen:**
- Kosten fallen nutzungsabhängig pro Bildanfrage an
- Monitoring und Limitierung erfolgen primär beim API-Provider
- Key-Rotation und Secret-Handling liegen beim Deployment-/Hosting-Team

### 5.3 Websuche (Docker + SearXNG)

Für Websearch im Chat wird ein separater SearXNG-Service als Docker-Container betrieben und in Open Web UI als externes Tool angebunden.

**Setup (Phase 1):**
- Betrieb von SearXNG in einem dedizierten Docker-Container
   - **WICHTIG**: `settings.yml` muss `html` und `json` unter `search.formats` enthalten
- Erreichbarkeit über interne Service-URL (z. B. Docker-Netzwerk)
- Anbindung in Open Web UI als Websearch-Tool/HTTP-Endpoint
- Für die Compose-Integration wird als interne URL `http://searxng:8080/search?q=<query>` verwendet

**Betriebsimplikationen:**
- Entkopplung von Chat- und Search-Laufzeit vereinfacht Skalierung und Fehlerisolation
- Suchqualität und Antwortlatenz hängen von SearXNG-Konfiguration und Ressourcen ab
- Zugriffsrechte auf Websearch können über Open Web UI Gruppen/Tools gesteuert werden

### 5.4 Text-to-Speech (OpenAI Edge TTS)

Für TTS im Chat wird ein separater `openai-edge-tts`-Service als Docker-Container betrieben und in Open Web UI als OpenAI-kompatibler Audio-Provider angebunden.

**Setup (Phase 1):**
- Betrieb von `openai-edge-tts` in einem dedizierten Docker-Container
- Open Web UI nutzt die Audio-Admin-Settings mit `AUDIO_TTS_ENGINE=openai`
- Interne Service-URL: `http://openai-edge-tts:5050/v1`
- API-Key-Baseline: `your_api_key_here`
- Sprach-Baseline für Deutsch: `de-DE-SeraphinaMultilingualNeural`
- Modell-Baseline: `tts-1-hd`

**Betriebsimplikationen:**
- Die Audio-Konfiguration muss im Admin-Panel konsistent zu Compose und Dokumentation bleiben
- Voice-Auswahl und Modellwahl sollten für Testzwecke stabil vorgegeben werden
- Die Container-URL muss innerhalb des Compose-Netzwerks auflösbar sein

---

## 6. Benutzerdefinierte Tools & API-Integrationen

- Eigene Tools können als Skripte eingebunden werden
- Tools können externe APIs ansprechen
- API-Keys werden als Docker-Environment-Variablen hinterlegt

Getestetes Beispiel:

- OpenWeatherMap API
  - API-Key als Environment-Variable
  - Erfolgreicher Zugriff aus Tool-Skript

Implikation:

- Sicherheitsrelevante Secrets müssen durch das Hosting-/Deployment-Team verwaltet werden
- Klare Prozesse zur Übergabe und Pflege von API-Keys notwendig

---

## 7. User-, Gruppen- & Rechtekonzept

- Nutzer können Gruppen zugeordnet werden
- Rechte werden gruppenbasiert vergeben und addieren sich
- Admins können:
  - Modelle freigeben oder einschränken
  - Tools aktivieren/deaktivieren
  - API-Key-Nutzung steuern

Das System erlaubt sowohl restriktive als auch flexible Governance-Modelle.

---

## 8. Storage & Nutzlast

- Nutzer können Notizen und Dateien innerhalb der Anwendung speichern
- Der Speicherbedarf steigt mit der Anzahl aktiver Nutzer und deren Nutzung
- Persistenter Speicher ist erforderlich
- Skalierbarkeit des Storage sollte früh berücksichtigt werden

---

## 9. Evaluierte Alternativen

### 9.1 LibreChat

- Schwerer zu deployen als Open Web UI
- Benötigt eine externe Datenbank
- Keine feingranularen Rollen- und Berechtigungskonzepte
- Alle Nutzer sehen dieselben Modelle und Tools

### 9.2 AnythingLLM

- Komplexer und schwergewichtiger für einfache Chat-Anwendungsfälle
- Nutzt standardmäßig SQLite, was für größere Teams limitierend sein kann
- Agentensystem wirkt starr
- Weniger mächtig in der Individualisierung für einzelne Nutzer

### 9.3 LobeChat

- Komplexeres Setup als Open Web UI
- Kleinere und jüngere Community

---

## 10. Konfiguration & Deployment-Details

### 10.1 Open Web UI Konfiguration

**URL & Zugang:**
- Produktions-URL: `chat.accantec.com`
- Admin-Chat-Zugang: `ENABLE_ADMIN_CHAT_ACCESS=false` (in Docker-Compose/Environment-Variablen setzen)
  - Admin können über Admin-Panel auf alle Services zugreifen
  - Chat-Interface ist administratorenexklusiv (wird deaktiviert)

**Environment-Variablen für Deployment:**
```bash
ENABLE_ADMIN_CHAT_ACCESS=false
```

### 10.2 OpenAI API Key Setup – Technischer Fahrplan

**Für den Organisator / Administratoren:**

1. **OpenAI Organization erstellen**
   - Falls noch nicht vorhanden: [https://platform.openai.com/account/org-overview](https://platform.openai.com/account/org-overview)
   - Organization-Namen: `Accantec` (oder nach interner Naming-Convention)

2. **API Key generieren (Organization-Level)**
   - In Organization-Settings: `Settings → API Keys`
   - Neuen API Key generieren mit Namen: `openwebui-production` oder ähnlich
   - **Wichtig:** Nicht den persönlichen API Key verwenden
   - Key speichern (wird nur einmal angezeigt)

3. **Budget & Usage Limits setzen**
   - In Organization-Settings: `Billing → Usage limits`
   - Hard limit: z. B. USD 100/Monat
   - Alerts: z. B. bei 80% Verbrauch konfigurieren
   - Tägliches Limit: Optional (z. B. USD 5 pro Tag)

4. **Monitoring einrichten**
   - Organization-Dashboard: `Usage → API calls`
   - Modelle, Kosten und Anfragemengen einsehbar
   - Basis für spätere Kostenanalysen und Nutzer-Attribution

5. **API Key in Open Web UI eintragen**
   - Open Web UI Admin-Panel → `Settings → Models`
   - Provider: `OpenAI`
   - API Key: Den erstellten Organization API Key eintragen
   - Verfügbare Modelle: `gpt-4-turbo`, `gpt-4`, `gpt-3.5-turbo` etc.

6. **Deployment-Team: Secrets verwalten**
   - API Key als Environment-Variable in Docker-Compose / Container speichern
   - Nicht hardcodiert oder in Git-Repo
   - Zugriff nur für autorisiertes Deployment-Team

**Kosten-Übersicht:**
- OpenAI gibt monatlich **kostenlose Kontingente** für neue Nutzer/Keys

---

## 11. Offene Punkte & nächste Schritte

- **Klärung verfügbarer On-Premise-Hardware**
- **Entscheidung über bevorzugtes Hosting-Modell**
- **OpenAI Organization & API Key Setup** ← **Fahrplan in 10.2 verfügbar**
- **Deployment von lokalem Whisper-Container für STT**
- **Bewertung von Monitoring-, Logging- und Statistikfunktionen**
- **Definition des Zielbilds für Iteration 2 (TTS, erweiterte STT)**



