# Role Profiles: Architect and Operator

## Purpose
Define practical role baselines for Open WebUI with clear true/false expectations.

## Role: Architect
### Description
Power user with broad workspace control, model/tool/prompt management, and private sharing. No public sharing.

### Key Policy
- Can manage and operate most features.
- Can share internally.
- Cannot publish resources publicly.

### Permission Matrix
| Permission Group | Architect |
|---|---|
| Workspace Access and Import/Export | true |
| Sharing (Share*) | true |
| Sharing (Public*) | false |
| Advanced Chat Controls | true |
| API Keys | true |
| Code Interpreter | true |
| Direct Tool Servers | true |
| Interface Settings Access | true |

## Role: Operator
### Description
Execution-focused user who can work productively but has limited governance and configuration rights.

### Key Policy
- Can use available resources.
- Cannot import/export assets.
- Cannot share resources.
- Has limited admin-like controls.

### Permission Matrix
| Permission Group | Operator |
|---|---|
| Workspace Access (base) | true |
| Workspace Import/Export | false |
| Sharing (Share*/Public*) | false |
| Advanced Chat Controls | false |
| File Upload | true |
| Edit/Delete message (limited) | true |
| API Keys | false |
| Code Interpreter | false |
| Direct Tool Servers | false |
| Interface Settings Access | false |

## Notes
- These profiles are implementation baselines and should be adjusted per tenant policy.
- Public sharing remains disabled in both baseline profiles by default.
