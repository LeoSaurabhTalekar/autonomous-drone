# ARCH-02 | Hardware architecture

Logical electrical and physical interfaces, not a wiring or pinout guide. Verify the purchased flight controller, its firmware, connectors, voltage levels, current ratings and regulator specifications before connecting hardware. GNSS, receiver and other sensors are conditional on the final bill of materials.

```mermaid
flowchart TB
    subgraph Ground[Ground equipment]
        PC[Development laptop]
        RC[Manual RC transmitter - if supported]
    end
    subgraph Air[Drone hardware]
        CAM[Camera Module 3] -->|CSI ribbon - compatible cable| PI[Raspberry Pi 5]
        PI <-->|FC data link - protocol and port TBD| FC[Flight controller]
        IMU[Onboard IMU / barometer if equipped] --> FC
        GPS[GNSS module - if equipped] -->|Supported sensor interface| FC
        RX[RC receiver - if equipped] --> FC
        FC -->|Actuator interface - hardware dependent| ESC[ESCs]
        ESC -->|Motor phases| M[Motors and propellers]
        B[Battery] -->|Power| PD[Power distribution]
        PD -->|Rated supply| ESC
        PD -->|Rated FC power module / regulator| FC
        PD -->|Dedicated suitable regulated 5 V supply| PI
    end
    PC <-->|Local Wi-Fi / Ethernet| PI
    RC -->|Radio link| RX
    classDef power fill:#fff4de,stroke:#c88719,color:#583800;
    class B,PD power;
```
