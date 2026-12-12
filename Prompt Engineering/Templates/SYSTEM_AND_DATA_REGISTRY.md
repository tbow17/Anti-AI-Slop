# System, data and workflow registry — template

## System register
| Project system ID | Responsibility | Exact path / entry point | Public interfaces | Depends on / used by | Data ownership | REQ / TEST / ISSUE links |
|---|---|---|---|---|---|---|

## Data register
| Model ID | Authoritative store / location | Fields / types / constraints | Relationships | Read/write ownership and permissions | Retention / deletion | Backup / recovery |
|---|---|---|---|---|---|---|

## Workflow record
- Workflow ID / goal / associated requirements:
- Actors and entry point:
- Ordered steps, systems and data movements:
- Validations, permissions and state transitions:
- Failure points, recovery and cancellation:
- Implementation locations and tests:
- Evidence of actual flow (or planned/unverified status):

If a database or data model is not relevant, record the reason. Never use actual sensitive data values as documentation examples.
