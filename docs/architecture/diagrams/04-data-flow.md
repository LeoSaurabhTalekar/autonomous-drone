# ARCH-04 | Data-flow architecture

All interface names are illustrative internal contracts. The flight controller estimates its state using available sensors and owns stabilization and its native failsafes. Stage 1 camera frames are for observation and recording, not required for waypoint navigation.

```mermaid
flowchart TB
    CAM[Camera device] -->|Frames| C[camera_node]
    C -->|/camera/image_raw| V[Monitor / recorder]
    C -->|/camera/camera_info| V
    FC[FC or simulator] -->|State and health telemetry| A[fc_adapter]
    A -->|/vehicle/state| N[navigation_node]
    M[mission_node] -->|/mission/goal| N
    N -->|/navigation/setpoint| S[safety_supervisor]
    A -->|/vehicle/state and /vehicle/health| S
    S -->|/control/approved_setpoint| A
    A -->|Profile-dependent interface| FC
    A -->|Telemetry| V
    S -->|/safety/status| V
    M -->|Mission status| V
    classDef gate fill:#fff4de,stroke:#c88719,color:#583800;
    class S gate;
```
