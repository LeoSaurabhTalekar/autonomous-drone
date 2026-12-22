# ARCH-06 | Deployment architecture

Deployment views distinguish compute hosts from software. Stage 1: local development/SITL profile and separate hardware integration profile. Future services are optional and outside the current acceptance gate.

```mermaid
flowchart TB
    subgraph Dev[Stage 1 - laptop development profile]
        IDE[Ubuntu / ROS 2]
        SIM[Simulator + SITL]
        DAPP[Autonomy application - simulation instance]
        IDE --> DAPP
        DAPP <-->|Simulated FC interface| SIM
    end
    subgraph HW[Stage 1 - hardware integration profile]
        PI[RPi 5 - ROS 2 autonomy application]
        F[FC - embedded firmware]
        PI <-->|Supported FC link - TBD| F
    end
    MON[Local monitoring tools] <-->|ROS 2 local network| PI
    PI <-.->|Stage 2 - request and result| CPU[Laptop CPU service]
    PI <-.->|Stage 3 - request and result| GPU[NVIDIA GPU service]
    classDef future fill:#fff4de,stroke:#c88719,color:#583800,stroke-dasharray: 5 4;
    class CPU,GPU future;
```
