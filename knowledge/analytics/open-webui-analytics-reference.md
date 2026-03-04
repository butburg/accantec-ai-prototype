# Open WebUI Analytics Reference

## Purpose
Central reference for the Open WebUI analytics capability and dashboard behavior.

## Source
- https://docs.openwebui.com/features/access-security/analytics/

## Summary
Open WebUI Analytics provides usage visibility across users, groups, and models. It is based on message history in the Open WebUI database and supports time-based filtering for trend analysis.

## Key Capabilities
- Message volume analysis by model and time period
- Token usage analysis for consumption tracking
- User activity patterns and engagement trends
- Group-based filtering (if RBAC groups are configured)

## Time Filters
- Last 24 hours
- Last 7 days
- Last 30 days
- Last 90 days
- All time

## Operational Notes
- The selected period is persisted across browser sessions.
- Analytics does not include cloud-provider pricing by default.
- Cost calculation requires external price mapping (for example in Grafana or a custom dashboard).

## Access
1. Sign in as admin.
2. Open Admin Panel.
3. Go to the Analytics tab.

## Related
- ../analytics/analytics-cost-monitoring-nugget.md
- ../monitoring/monitoring-observability-tools-overview.md
