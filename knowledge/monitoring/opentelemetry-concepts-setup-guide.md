# OpenTelemetry Concepts and Setup Guide

## Purpose
Explain OpenTelemetry fundamentals and provide a practical setup baseline.

## Core Concepts
### Distributed Tracing
Tracks a request across components and shows latency and failures per step.

### Metrics
Captures numeric signals over time, such as request rate, latency, and errors.

## Why It Matters
- Debug production issues faster
- Detect performance regressions early
- Understand system behavior under load
- Isolate bottlenecks in model calls, DB access, and integrations

## Integration Targets
- Grafana LGTM
- Prometheus
- Jaeger
- Tempo

## Quick Start (Docker Compose)
```bash
docker compose -f docker-compose.otel.yaml up -d
```

## Expected Result
- Grafana LGTM available on port 3000
- Open WebUI with OTel enabled (compose-dependent)

## Verification Checklist
- Traces are visible in tracing backend.
- Metrics are scraped and queryable.
- Dashboards receive data from Open WebUI.
