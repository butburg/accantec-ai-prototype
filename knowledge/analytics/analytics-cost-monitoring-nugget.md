# Analytics Cost Monitoring Nugget

## Context
This nugget captures practical project knowledge about analytics usage and cost visibility.

## What We Know
- Open WebUI exposes token and usage analytics by user, user group, and model.
- Open WebUI does not include built-in provider pricing, so direct cost display is limited.

## Practical Approach for Azure
- Export analytics data (for example to Grafana).
- Multiply token metrics with Azure model prices externally.
- Optionally display estimated live cost in chat via a custom pricing layer like bgeneto/open-webui-cost-tracker.

## Open Questions
- Which Azure usage dimensions remain available when all users share one API key?
- Which Azure logs and detail levels are sufficient for chargeback/reporting?

## Next Validation
- Confirm Azure logging granularity in the current subscription setup.
- Define a canonical pricing source for all deployed models.

## Answers
- Azure we use in sandbox right now has on budget that goes for all. No specific budgets possible.
- Later per model analytics can be tracked behind the API. Per user would not be possible without grafana implementation.