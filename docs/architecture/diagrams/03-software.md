# ARCH-03 | Software architecture

C4-inspired runtime/container view plus a logical ROS 2 component view. Node names are proposals, not implemented packages. The FC is a separate firmware runtime. The simulator replaces the physical vehicle only in a test profile.

```mermaid
flowchart TB
    subgraph Onboard[Onboard software system]
        APP[ROS 2 autonomy application - C++ / Python]
        LOG[(Local logs / rosbag2)]
        FW[Flight controller firmware]
        APP <-->|FC adapter interface| FW
        APP -->|Recorded observations| LOG
    end
    PC[Monitoring / diagnostics on laptop] <-->|ROS 2 middleware - local network| APP
    classDef core fill:#e8f0ff,stroke:#2563eb,color:#15336b;
    class APP,FW core;
```

## Logical component view

```mermaid
flowchart TB
    subgraph App[ROS 2 autonomy application - logical components]
        C[camera_node] --> V[Monitoring / recording]
        M[mission_node] --> N[navigation_node]
        A[fc_adapter] --> N
        N --> S[safety_supervisor]
        A --> S
        S --> A
        A --> V
        S --> V
        M --> V
    end
    CAM[Camera driver / device] --> C
    FC[FC firmware or simulated FC] <--> A
    O[Operator tools] --> M
    V --> L[(Local recording)]
    V --> MON[Local monitor]
```
