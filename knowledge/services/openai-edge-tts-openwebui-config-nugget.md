# openai-edge-tts Open WebUI Config Nugget

## Purpose
Capture the Open WebUI-side configuration needed for TTS with `openai-edge-tts`.

## Open WebUI Configuration Scope
This section is about Open WebUI admin settings, not Docker compose wiring for other services.

Configure under domain admin settings for audio.

### Recommended Baseline
- Text-to-Speech engine URL (OpenAI): `http://host.docker.internal:5050`
- API key: `your_api_key_here` (keep the string as is, otherwise adopt in container)
- TTS model: `tts-1-hd`
- Additional parameters: `{"speed": "0.99"}`

## Voice Candidates (German, prefer multilingual)
| Voice | Gender | Domain | Style |
|---|---|---|---|
| **de-DE-SeraphinaMultilingualNeural** | Female | General | Friendly, Positive |
| **de-DE-FlorianMultilingualNeural** | Male | General | Friendly, Positive |
| de-AT-IngridNeural | Female | General | Friendly, Positive |
| de-AT-JonasNeural | Male | General | Friendly, Positive |
| de-CH-JanNeural | Male | General | Friendly, Positive |
| de-CH-LeniNeural | Female | General | Friendly, Positive |
| de-DE-AmalaNeural | Female | General | Friendly, Positive |
| de-DE-ConradNeural | Male | General | Friendly, Positive |
| de-DE-KatjaNeural | Female | General | Friendly, Positive |
| de-DE-KillianNeural | Male | General | Friendly, Positive |

## Boundary Clarification
- Belongs to Open WebUI config: engine URL, API key, model, runtime parameters, selected voice.
- Belongs to container/compose (separate): service deployment, network/service availability.
