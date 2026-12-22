# ARCH-05 | UML sequence view

Illustrative simulated waypoint interaction. The application cannot override native flight-controller safety behavior. Real powered-flight testing is outside this task.

```mermaid
sequenceDiagram
    actor O as Operator
    participant M as mission_node
    participant N as navigation_node
    participant S as safety_supervisor
    participant A as fc_adapter
    participant F as SITL flight controller
    O->>M: Submit simulated mission
    M->>N: Provide goal
    loop Simulation update
        F-->>A: State and health
        A-->>N: Vehicle state
        A-->>S: Vehicle state and health
        N->>S: Proposed setpoint
        alt Simulation conditions valid
            S->>A: Approved setpoint
            A->>F: Translate simulated command
        else Invalid or stale state
            S-->>M: Fault / stop mission
            S-->>A: Inhibit new mission setpoints
            Note over A,F: Configured FC-native failsafe remains authoritative
        end
    end
    M-->>O: Mission result / diagnostic status
```
