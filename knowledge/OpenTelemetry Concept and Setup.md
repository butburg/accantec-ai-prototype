# OpenTelemetry (OTel) - Concepts & Setup Guide

## Overview

OpenTelemetry is a standardized way to collect observability data from applications. It allows you to track how your application behaves at runtime—what requests are being made, how long they take, and when errors occur.

## Key Concepts

### Distributed Tracing
Tracks individual requests as they flow through your system. Each request generates a "trace" that shows:
- Which components processed the request
- How long each step took
- Where errors or bottlenecks occurred

### Metrics
Numerical measurements collected over time:
- Request counts and rates
- Response durations
- Error frequencies
- Custom application metrics

## Why It Matters

When running AI services like Open WebUI, observability helps you:
- **Debug issues** by seeing exactly what happened during a request
- **Monitor performance** to catch slowdowns early
- **Understand usage patterns** of your AI assistants
- **Identify bottlenecks** in database queries, API calls, or processing

## Integration Options

OpenTelemetry works with popular observability stacks:
- **Grafana LGTM** - All-in-one stack for logs, metrics, and traces
- **Prometheus** - Metrics collection and alerting
- **Jaeger** - Distributed tracing visualization
- **Tempo** - Trace storage and querying

## Quick Setup with Docker Compose

The fastest way to get started with observability is using the pre-configured Docker Compose:

```bash
docker compose -f docker-compose.otel.yaml up -d
```

This sets up:
- **Grafana LGTM** on port 3000 (all-in-one observability stack)
- **Open WebUI** on port 8088 with OpenTelemetry enabled

After startup, access the Grafana dashboard at `http://localhost:3000` with credentials `admin / admin`

## Environment Variables for Open WebUI

Configure OpenTelemetry in Open WebUI using environment variables:

```yaml
environment:
  - ENABLE_OTEL=true                                    # Master switch
  - ENABLE_OTEL_TRACES=true                             # Enable distributed tracing
  - ENABLE_OTEL_METRICS=true                            # Enable HTTP metrics
  - OTEL_EXPORTER_OTLP_ENDPOINT=http://grafana:4317    # Collector endpoint
  - OTEL_EXPORTER_OTLP_INSECURE=true                   # Allow insecure connection
  - OTEL_SERVICE_NAME=open-webui                        # Service name in traces
  # Optional: if your collector requires authentication
  # - OTEL_BASIC_AUTH_USERNAME=user
  # - OTEL_BASIC_AUTH_PASSWORD=password
```

## Data Collection

### What Gets Automatically Traced

Open WebUI backend automatically instruments:
- **FastAPI** routes and handlers
- **SQLAlchemy** database queries
- **Redis** operations
- **HTTP calls** (requests, httpx, aiohttp)

Each trace includes:
- Database details: `db.instance`, `db.statement`, `redis.args`
- HTTP info: `http.url`, `http.method`, `http.status_code`
- Errors: `error.message`, `error.kind`

### Metrics Exported

Open WebUI exports:
- `http.server.requests` - Counter of requests by method, route, status code
- `http.server.duration` - Histogram of response times in milliseconds

## Custom Collector Setup

To connect Open WebUI to an external OpenTelemetry Collector:

```bash
docker run -d --name open-webui \
  -p 8088:8080 \
  -e ENABLE_OTEL=true \
  -e ENABLE_OTEL_TRACES=true \
  -e ENABLE_OTEL_METRICS=true \
  -e OTEL_EXPORTER_OTLP_ENDPOINT=http://your-collector:4317 \
  -e OTEL_EXPORTER_OTLP_INSECURE=true \
  -e OTEL_SERVICE_NAME=open-webui \
  -v open-webui:/app/backend/data \
  ghcr.io/open-webui/open-webui:main
```

## Troubleshooting

**Traces/metrics not appearing?**
- Verify `ENABLE_OTEL`, `ENABLE_OTEL_TRACES`, and `ENABLE_OTEL_METRICS` are all `true`
- Check the endpoint URL is correct (`OTEL_EXPORTER_OTLP_ENDPOINT`)
- View logs: `docker logs open-webui` for OTLP errors
- Test collector reachability: `curl http://localhost:4317`

**Authentication/SSL issues?**
- Set `OTEL_BASIC_AUTH_USERNAME` and `OTEL_BASIC_AUTH_PASSWORD` if required
- Adjust `OTEL_EXPORTER_OTLP_INSECURE` for SSL/TLS connections