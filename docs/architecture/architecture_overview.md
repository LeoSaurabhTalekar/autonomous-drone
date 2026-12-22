# S1.02 | Architecture baseline v0.1 (proposed)

## Scope

Stage 1: Raspberry Pi 5, ROS 2, camera integration, flight controller communication, local monitoring, simulated waypoint navigation, tests and documentation. Stage 2: laptop processing; Stage 3: NVIDIA GPU processing; Stage 4: advanced perception, SLAM, planning, voice and agentic AI. Later-stage services are extension points, not Stage 1 dependencies.

The exact roadmap workbook was not retrieved; this package follows the task screenshot and prior established scope. Link actual S1.01 requirement IDs once the approved baseline is available. No hardware compatibility, implementation, tests or remote Git commit are asserted.

## Design decisions

- Keep FC-native stabilization and failsafes local; no direct motor control by ROS 2, laptop or NVIDIA services.
- Stage 1 uses a local ROS 2 network (DDS-backed RMW where selected); external internet control is out of scope.
- Separate navigation logic from firmware-specific interfaces using an FC adapter; select protocol and transport only after confirming the exact board and firmware.
- Use separate simulation and physical hardware profiles; simulated mission tests do not authorize physical flight.
- Store diagrams as Mermaid in Markdown; review changes like source code. Solid links are baseline logical interactions, dashed links denote planned extensions or feedback as labeled.

## Open decisions

| ID | Decision | Status |
|---|---|---|
| TBD-01 | Exact flight controller, firmware and supported protocol/transport | Verify purchased hardware |
| TBD-02 | Camera driver and OS compatibility on target Pi | Verify on target |
| TBD-03 | GNSS, receiver, sensor inventory and power system ratings | Verify BOM |
| TBD-04 | Simulator and FC integration profile | Select during simulation task |
| TBD-05 | ROS 2 message types, frames, rates, QoS and safety timeout behavior | Define during interface design |

## Diagram index

- [ARCH-01 | System context](diagrams/01-system-context.md)
- [ARCH-02 | Hardware architecture](diagrams/02-hardware.md)
- [ARCH-03 | Software architecture](diagrams/03-software.md)
- [ARCH-04 | Data-flow architecture](diagrams/04-data-flow.md)
- [ARCH-05 | UML sequence view](diagrams/05-sequence.md)
- [ARCH-06 | Deployment architecture](diagrams/06-deployment.md)
- [ARCH-07 | Development and verification architecture](diagrams/07-verification.md)

## Proposed interface inventory

These are logical internal names, not firmware-defined interfaces. No message definition or rate is finalized.

| Interface | Producer | Consumer | Candidate semantics |
|---|---|---|---|
| `/camera/image_raw` | camera_node | monitor, recorder | `sensor_msgs/msg/Image` |
| `/camera/camera_info` | camera_node | monitor, recorder | `sensor_msgs/msg/CameraInfo` |
| `/vehicle/state` | fc_adapter | navigation_node, safety_supervisor | pose, velocity, timestamp; type TBD |
| `/vehicle/health` | fc_adapter | safety_supervisor, monitor | health, link status and freshness; type TBD |
| `/mission/goal` | mission_node | navigation_node | simulated waypoint intent; contract TBD |
| `/navigation/setpoint` | navigation_node | safety_supervisor | proposed high-level setpoint; type TBD |
| `/control/approved_setpoint` | safety_supervisor | fc_adapter | gated setpoint; type TBD |
| `/safety/status` | safety_supervisor | monitor, mission_node | status and reason; type TBD |

Continuous observations suit ROS 2 topics; short request/reply interactions suit services; cancellable long-running goals suit actions. Define exact QoS, frame conventions, units and failure behavior in a subsequent interface task.

## S1.02 review checklist

- [ ] Confirm architecture matches approved S1.01 scope and map actual requirement IDs to relevant views.
- [ ] Review the system context, hardware, software and data-flow diagrams.
- [ ] Verify each hardware assumption against purchased components; leave unknowns marked TBD.
- [ ] Confirm FC safety boundary and separate simulation/physical profiles.
- [ ] Preview Mermaid diagrams in GitHub; validate rendering and review the proposed interfaces.
- [ ] Commit the architecture directory on the S1.02 branch and merge through a reviewed pull request.

References: https://c4model.com/ ; https://docs.ros.org/en/rolling/ ; https://mermaid.js.org/ .
