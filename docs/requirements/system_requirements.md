# Stage 1 system requirements and traceability matrix

Revision 0.1 | Proposed targets | All tests NOT RUN

## Source goals

| ID | Stage 1 goal |
|---|---|
| G-01 | Onboard computing using Raspberry Pi 5 and ROS 2 |
| G-02 | Sensor acquisition (camera) |
| G-03 | Flight-controller communication |
| G-04 | Basic waypoint navigation in simulation |
| G-05 | System monitoring |
| G-06 | Professional development and verification pipeline |
| G-10 | Safety (cross-stage) |
| G-11 | Modularity and testability (cross-stage) |

## Requirements

All statements below are mandatory for the proposed baseline once approved. The goal and test columns provide bidirectional traceability with the verification plan. Numbers are initial design targets; hardware-dependent targets are subject to review.

| Requirement ID | Goal(s) | Requirement (shall) | Test ID | Status |
|---|---|---|---|---|
| SYS-REQ-001 | G-02 | The camera acquisition node shall publish timestamped ROS 2 images at an average rate of at least 15 frames/s over 60 s at the agreed Stage 1 resolution (initial target 640 × 480). | TC-001 | NOT RUN |
| SYS-REQ-002 | G-01 | The Raspberry Pi 5 shall launch the configured Stage 1 ROS 2 nodes with one documented launch command, and all expected nodes shall be discoverable within 30 s under nominal conditions. | TC-002 | NOT RUN |
| SYS-REQ-003 | G-03 | The flight-controller interface shall receive and decode the agreed minimum telemetry set (link status, armed state and flight mode where supported) and publish valid, timestamped status to ROS 2 at an average rate of at least 1 Hz over 60 s in the supported simulation or safe bench configuration. | TC-003 | NOT RUN |
| SYS-REQ-004 | G-03, G-10 | The flight-controller interface shall detect the absence of valid link-status messages within 2 s of the last valid message and publish a disconnected state. | TC-004 | NOT RUN |
| SYS-REQ-005 | G-04 | The navigation component shall accept a valid list of three simulated local-frame waypoints and reject an empty list or a waypoint containing non-finite coordinates without issuing a movement request. | TC-005 | NOT RUN |
| SYS-REQ-006 | G-04 | In a nominal SITL scenario, the system shall visit three predefined waypoints in order, enter a 2 m position tolerance around each for at least 2 consecutive seconds, and report mission completion within 180 s of mission start. | TC-006 | NOT RUN |
| SYS-REQ-007 | G-05 | The monitoring component shall display or log camera availability, flight-controller link state and mission state, reflecting each injected state change within 2 s. | TC-007 | NOT RUN |
| SYS-REQ-008 | G-05 | The system shall record timestamped mission-state changes and communication errors in a retrievable log for each simulated mission run. | TC-008 | NOT RUN |
| SYS-REQ-009 | G-10 | When the flight-controller link is declared disconnected, the companion application shall inhibit new movement requests until the link is restored and a new explicit mission-start request is accepted. | TC-009 | NOT RUN |
| SYS-REQ-010 | G-10 | In SITL, loss of the companion application shall cause the flight controller to enter its documented configured safe state within the configured timeout (initial target no greater than 5 s); the response shall not depend on a functioning companion application. | TC-010 | NOT RUN |
| SYS-REQ-011 | G-10 | Stage 1 bench verification shall require propeller removal and a documented pre-test safety checklist; actual airborne testing is outside this baseline. | TC-011 | NOT RUN |
| SYS-REQ-012 | G-11 | The application shall support a simulated flight-controller adapter and the selected hardware adapter through the same documented application-level interface, without changing navigation source code. | TC-012 | NOT RUN |
| SYS-REQ-013 | G-11 | The navigation logic shall have automated unit tests covering valid input, empty input, non-finite input and a nominal waypoint-reached transition. | TC-013 | NOT RUN |
| SYS-REQ-014 | G-06 | GitHub Actions shall build the Stage 1 software and execute the configured automated tests on every pull request targeting the main branch; a deliberately failing test shall produce a failed check. | TC-014 | NOT RUN |
| SYS-REQ-015 | G-06 | Each Stage 1 requirement shall link to at least one test case, and each test case shall link to at least one requirement. | TC-015 | NOT RUN |
| SYS-REQ-016 | G-06, G-11 | A fresh checkout at the Stage 1 release tag shall build and launch the documented simulation using the documented dependencies and commands, with no undocumented source modifications. | TC-016 | NOT RUN |
| SYS-REQ-017 | G-01, G-02 | During a 60 s nominal sensor run, the Raspberry Pi shall publish images without node termination and a separate ROS 2 subscriber on the configured local development network shall receive and decode at least one image per second. | TC-017 | NOT RUN |
| SYS-REQ-018 | G-10, G-11 | On start-up, the navigation component shall remain inactive and shall not publish movement requests until all required readiness conditions and an explicit simulated mission-start command are present. | TC-018 | NOT RUN |

## Open decisions and assumptions

| ID | Decision / dependency | Resolution point |
|---|---|---|
| TBD-01 | Confirm exact flight-controller board, firmware, supported protocol and telemetry. | Hardware/interface identification before TC-003 bench execution |
| TBD-02 | Confirm electrical levels, wiring and power supply against hardware documentation. | Before any powered bench test |
| TBD-03 | Confirm camera resolution, image encoding, QoS and achievable throughput. | Initial camera bring-up; review TC-001 targets |
| TBD-04 | Choose simulated local coordinate frame, waypoint scenario, flight-controller safe behavior and timeouts. | Simulation configuration review before TC-006 and TC-010 |
| TBD-05 | Define expected node list, readiness conditions, adapter interface, topic contracts and logging schema. | Detailed design before relevant implementation/tests |
| TBD-06 | Record exact Ubuntu/ROS 2 versions, dependencies and CI runner compatibility. | Development environment and CI setup |

No advanced SLAM, neural networks, NVIDIA processing, internet remote control or unrestricted physical flight is required for this baseline.
