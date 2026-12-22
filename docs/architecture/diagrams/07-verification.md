# ARCH-07 | Development and verification architecture

Proposed engineering workflow, not an already configured CI pipeline. SIL/SITL and HIL have different test objectives. A passed simulation is not evidence of safe physical flight.

```mermaid
flowchart TB
    R[Requirements and acceptance criteria] --> A[Architecture and interfaces]
    A --> C[Implementation on feature branch]
    C --> PR[Pull request]
    PR --> CI[GitHub Actions - planned]
    CI --> B[Build and static checks]
    B --> U[Unit tests]
    U --> I[Integration tests]
    I --> SI[SIL / SITL simulation tests]
    SI --> G{All required checks pass?}
    G -->|No| C
    G -->|Yes| MR[Review and merge]
    MR --> H[Controlled bench / HIL tests when available]
    H --> EV[Evidence and test report]
    EV --> TR[Requirements traceability]
    TR -.->|Review gaps| R
    classDef check fill:#e5f5ec,stroke:#168354,color:#105436;
    class B,U,I,SI,EV check;
```
