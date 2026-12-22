# ARCH-01 | System context

C4-inspired system context and future system landscape. The laptop is a Stage 1 engineering/monitoring tool; runtime offloading begins in Stage 2.

```mermaid
flowchart TB
    O[Operator / developer] <-->|Supervision and status| S[Autonomous drone system - Stage 1]
    E[Physical environment] <-->|Sensing and physical motion| S
    L[Development laptop] <-->|Local monitoring and diagnostics| S
    S <-.->|Stage 2 - processing requests and results| P[Laptop processing service]
    S <-.->|Stage 3 - perception requests and results| G[NVIDIA processing service]
    A[Stage 4 advanced autonomy] -.->|Logical capabilities hosted within the system| S
    classDef future fill:#fff4de,stroke:#c88719,color:#583800,stroke-dasharray: 5 4;
    class P,G,A future;
```
