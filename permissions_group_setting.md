# Rollen & Berechtigungen – Architekt & Operator
Basierend auf den vollständigen Berechtigungslisten aus *permissions.md*.
Alle Permissions sind vollständig erfasst. ✔

---

# 🧱 Rolle: Architekt
*Power‑User – kann eigene LLM‑API‑Keys, lokale LLMs, Tools, Modelle & Prompts verwalten. Eingeschränkte Freigabe (keine Public‑Freigaben).*

## Beschreibung
Kann selbst eigene LLM‑API‑Keys einbinden und lokale LLMs anbinden.
Hat weitreichende Arbeitsbereich-, Sharing-, Chat- und Feature‑Rechte.
Kann jedoch **keine Public‑Freigaben** tätigen.

---

## Workspace Permissions
| Permission | Wert |
|-----------|-------|
| Models Access | true |
| Models Import | true |
| Models Export | true |
| Knowledge Access | true |
| Prompts Access | true |
| Prompts Import | true |
| Prompts Export | true |
| Tools Access | true |
| Tools Import | true |
| Tools Export | true |
| Skills Access | true |

---

## Sharing Permissions
*(Architekt darf teilen, aber nichts öffentlich machen)*

| Permission | Wert |
|-----------|-------|
| Share Models | true |
| Public Models | false |
| Share Knowledge | true |
| Public Knowledge | false |
| Share Prompts | true |
| Public Prompts | false |
| Share Tools | true |
| Public Tools | false |
| Share Skills | true |
| Public Skills | false |
| Share Notes | true |
| Public Notes | false |

---

## Chat Permissions
| Permission | Wert |
|-----------|-------|
| Chat Controls | true |
| Model Valves | true |
| System Prompt | true |
| Parameters | true |
| File Upload | true |
| Delete Chat | true |
| Delete Message | true |
| Edit Message | true |
| Continue Response | true |
| Regenerate Response | true |
| Rate Response | true |
| Share Chat | true |
| Export Chat | true |
| Speech-to-Text (STT) | true |
| Text-to-Speech (TTS) | true |
| Audio Call | true |
| Multiple Models | true |
| Temporary Chat | true |
| Enforced Temporary | false |

---

## Features Permissions
| Permission | Wert |
|-----------|-------|
| API Keys | true |
| Notes | true |
| Channels | true |
| Folders | true |
| Web Search | true |
| Image Generation | true |
| Code Interpreter | true |
| Direct Tool Servers | true |
| Memories | true |

---

## Settings Permissions
| Permission | Wert |
|-----------|-------|
| Interface Settings Access | true |

---

# 🛠️ Rolle: Operator
*Kann lokale LLMs & eigene API‑Modelle nutzen, aber wenig konfigurieren. Keine Importe/Exporte, keine Freigaben, keine tiefen Chat‑Kontrollen.*

## Beschreibung
Operatoren können Modelle nutzen, lokale LLMs verbinden und produktiv arbeiten.
Sie können jedoch **nichts importieren/exportieren**, **keine Ressourcen teilen**,
und haben keine erweiterten Chat‑Kontrollen.

---

## Workspace Permissions
| Permission | Wert |
|-----------|-------|
| Models Access | true |
| Models Import | false |
| Models Export | false |
| Knowledge Access | true |
| Prompts Access | true |
| Prompts Import | false |
| Prompts Export | false |
| Tools Access | true |
| Tools Import | false |
| Tools Export | false |
| Skills Access | true |

---

## Sharing Permissions
*(Operator darf nichts teilen)*

| Permission | Wert |
|-----------|-------|
| Share Models | false |
| Public Models | false |
| Share Knowledge | false |
| Public Knowledge | false |
| Share Prompts | false |
| Public Prompts | false |
| Share Tools | false |
| Public Tools | false |
| Share Skills | false |
| Public Skills | false |
| Share Notes | false |
| Public Notes | false |

---

## Chat Permissions
| Permission | Wert |
|-----------|-------|
| Chat Controls | false |
| Model Valves | false |
| System Prompt | false |
| Parameters | false |
| File Upload | true |
| Delete Chat | false |
| Delete Message | true |
| Edit Message | true |
| Continue Response | true |
| Regenerate Response | true |
| Rate Response | true |
| Share Chat | true |
| Export Chat | true |
| Speech-to-Text (STT) | true |
| Text-to-Speech (TTS) | true |
| Audio Call | true |
| Multiple Models | true |
| Temporary Chat | false |
| Enforced Temporary | false |

---

## Features Permissions
| Permission | Wert |
|-----------|-------|
| API Keys | false |
| Notes | true |
| Channels | true |
| Folders | true |
| Web Search | true |
| Image Generation | true |
| Code Interpreter | false |
| Direct Tool Servers | false |
| Memories | true |

---

## Settings Permissions
| Permission | Wert |
|-----------|-------|
| Interface Settings Access | false |

---

# ✔ Vollständigkeit bestätigt
Alle Permissions aus *permissions.md* wurden vollständig verarbeitet
und für beide Rollen einzeln mit **true/false** dargestellt.
``