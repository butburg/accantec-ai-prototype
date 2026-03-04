# SearXNG Dedicated Container Nugget

## Purpose
Keep Web Search deployment and required SearXNG configuration explicit for containerized setups.

## Container / Compose Scope
This section is about infrastructure (Docker container and compose), not Open WebUI UI settings.

- Run SearXNG in a dedicated Docker container.
- Ensure the Open WebUI stack can reach the SearXNG service endpoint over the compose network.

## Required SearXNG Configuration
In SearXNG `settings.yml`, **add `json`** to supported `formats` next to `html`.

Example intent:
```yaml
search:
  formats:
    - html
    - json
```

## Why This Matters
Open WebUI web search integrations depend on machine-readable results; without `json`, integration behavior is limited or fails.

## Boundary Clarification
- Belongs to container/compose: SearXNG service, networking, `settings.yml`.
