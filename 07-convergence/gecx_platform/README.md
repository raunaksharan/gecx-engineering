# GECX Multi-Stack Enterprise Platform

GECX is now treated as a reference platform with pluggable agent and retrieval
implementations. Enterprise clients receive an architecture profile rather than
a hard-coded technology stack.

Core principle:

```text
Client requirements
        ↓
Certified architecture profile
        ↓
GECX core contracts
        ↓
Selected adapters
```

The client should not need to care which framework implements the internal
agent runtime as long as the platform contract and operational guarantees hold.
