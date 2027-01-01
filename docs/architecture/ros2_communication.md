# S1.06 | ROS 2 / DDS communication

## Scope and design

Software-only lab for ROS 2 Lyrical on Ubuntu laptop and Raspberry Pi 5.
Existing S1.05 C++ telemetry and Python monitoring packages are unchanged.
No camera, flight controller, motor, real health inference or movement commands.

```mermaid
flowchart LR
  CLI["CLI / test client (laptop)"]
  DDS["ROS 2 / RMW / DDS"]
  LAB["drone_lab_node (Pi or laptop)"]
  CLI <-->|"Topics, service, action, parameters"| DDS
  DDS <--> LAB
```

The DDS-based RMW handles discovery, serialization and distribution; compatible
local nodes can communicate without internet. DDS is not a central server.
Both supplied doctor screenshots report Lyrical and
`ROS_AUTOMATIC_DISCOVERY_RANGE=SUBNET`; the RMW implementation is not pinned
by those shown environment variables. Record the actual middleware from the
full report on each device. An empty action list is expected when no action
nodes are running.

| Interface | Type | Contract |
|---|---|---|
| /lab/battery | std_msgs/msg/Float32 | 1 Hz simulated percentage; reliable, volatile, Keep Last 10 |
| /lab/battery_best_effort | std_msgs/msg/Float32 | Same sample; best effort, volatile, Keep Last 2 |
| /lab/last_status | std_msgs/msg/String | Publish once on startup; reliable, transient local, depth 1 |
| /lab/volatile_status | std_msgs/msg/String | Publish once on startup; reliable, volatile, depth 1 |
| /lab/get_health | std_srvs/srv/Trigger | success iff simulated battery >= 20% |
| /lab/inspect | drone_lab_interfaces/action/Inspect | 1–20 simulated steps, feedback in %, result completed steps, cancellable; one accepted goal at a time |
| battery_percent | double | Default 85.0; finite inclusive range 0–100; updates at runtime |

The action is not a mission executor. It uses a reentrant callback group,
a three-thread executor and a lock-protected goal reservation to allow other
callbacks and prevent simultaneous work. Cancellation is cooperative; a request
arriving as work completes may legitimately get a terminal success instead.
A step is simulated with a 0.5 s wait. No real-time guarantees are made.

## Decisions

- Separate generated interfaces (ament_cmake) from runtime implementation
  (ament_python), so later C++ or Python clients can share contracts.
- Use explicit per-topic QoS to compare offered/requested reliability and
  late-join durability; do not infer actual network loss from compatibility.
- Use a lab-specific domain (42) and namespace (/lab), not a security boundary.
- Validate battery parameters at the node; actual telemetry is hardware-derived
  in a later task. The simulated health threshold is not a safety decision.
- Verify locally before running the node remotely. No system-level requirements
  are declared passed by this lab.

## Further references

- [ROS 2 documentation](https://docs.ros.org/)
- [ROS 2 action design](https://design.ros2.org/articles/actions.html)
- [S1.06 verification and commands](../requirements/s1_06_verification.md)
