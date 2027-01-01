# S1.06 | Verification instructions and evidence

Status: NOT RUN on target ROS 2 hardware. Software-only; do not connect or
power motors or the flight controller for this lab.

Run from the root of the repository on each host. In a fresh terminal:

```bash
cd ~/autonomous-drone/ros2_ws
source /opt/ros/lyrical/setup.bash
export ROS_DOMAIN_ID=42
export ROS_AUTOMATIC_DISCOVERY_RANGE=SUBNET
ros2 doctor --report
# If rosdep is initialized, resolve missing package dependencies:
rosdep install --from-paths src --ignore-src -r -y
colcon build --symlink-install --packages-up-to drone_comm_lab
source install/setup.bash
ros2 interface show drone_lab_interfaces/action/Inspect
```

Use the same sourcing and domain in every terminal. Stop any previous lab
instance. For first tests, run the lab only on the laptop:

```bash
ros2 run drone_comm_lab lab_node
```

To use a parameter file instead, stop that instance and run:

```bash
ros2 run drone_comm_lab lab_node --ros-args --params-file \
  "$(ros2 pkg prefix drone_comm_lab)/share/drone_comm_lab/config/lab.yaml"
```

## Manual tests (new terminal unless stated)

| Test ID | Expected evidence |
|---|---|
| TC-106-01 | Battery topic 85.0 at approximately 1 Hz; two subscribers receive it |
| TC-106-02 | Health service true at 85.0, false at 15.0 |
| TC-106-03 | Valid action goal returns feedback and success, completed_steps=5 |
| TC-106-04 | Invalid and concurrent goals are rejected |
| TC-106-05 | Cancellation returns CANCELED and fewer than 20 completed steps; a new goal is accepted afterward |
| TC-106-06 | Valid parameter changes topic/service; invalid value rejected and prior value retained |
| TC-106-07 | Reliable publisher → best effort subscriber works; best effort publisher → reliable subscriber does not |
| TC-106-08 | Late transient-local reader receives retained status; late volatile reader receives no old sample |
| TC-106-09 | Pi publisher → laptop client; topics, service and action work across WLAN |
| TC-106-10 | Different domain prevents discovery; restoring domain restores discovery |
| TC-106-11 | Automated model and ROS integration checks pass |
| TC-106-12 | Graph and package/source review; no physical movement interfaces |

### Topics and service

```bash
ros2 node list
ros2 topic list
ros2 topic info /lab/battery --verbose
ros2 topic echo /lab/battery
# In another terminal, concurrently:
ros2 topic hz /lab/battery
ros2 service call /lab/get_health std_srvs/srv/Trigger '{}'
```

### Parameters

```bash
ros2 param get /drone_lab_node battery_percent
ros2 param set /drone_lab_node battery_percent 15.0
ros2 service call /lab/get_health std_srvs/srv/Trigger '{}'
ros2 param set /drone_lab_node battery_percent 101.0
ros2 param get /drone_lab_node battery_percent
ros2 param set /drone_lab_node battery_percent 85.0
```

Expected 15.0 after the rejected 101.0 update. Health returns false at 15.0.
Restore 85.0 for subsequent demonstrations.

### Action

```bash
ros2 action list -t
ros2 action info /lab/inspect
ros2 action send_goal /lab/inspect drone_lab_interfaces/action/Inspect '{steps: 5}' --feedback
ros2 action send_goal /lab/inspect drone_lab_interfaces/action/Inspect '{steps: -5}' --feedback
```

For cancellation, keep two prepared terminals open. Start a 20-step goal:

```bash
ros2 action send_goal /lab/inspect drone_lab_interfaces/action/Inspect '{steps: 20}' --feedback
```

During the roughly ten-second run, from the other terminal, send a concurrent
goal (rejected) or cancel; run separate long goals if needed:

```bash
ros2 action send_goal /lab/inspect drone_lab_interfaces/action/Inspect '{steps: 1}'
ros2 service call /lab/inspect/_action/cancel_goal action_msgs/srv/CancelGoal '{goal_info: {}}'
```

The cancellation service requests cancellation of all goals at this isolated
lab action server. The automated test instead cancels its own goal using its
goal handle. If the CLI request arrives too late, retry the test.

### QoS

Keep the server running; stop each echo using Ctrl+C before the next test.

```bash
# Compatible (publisher offers reliable):
ros2 topic echo /lab/battery std_msgs/msg/Float32 --qos-reliability best_effort
# Compatible (same best effort policy):
ros2 topic echo /lab/battery_best_effort std_msgs/msg/Float32 --qos-reliability best_effort
# Incompatible (subscriber requests reliable from best effort publisher):
ros2 topic echo /lab/battery_best_effort std_msgs/msg/Float32 --qos-reliability reliable
# Inspect actual QoS from another terminal:
ros2 topic info /lab/battery_best_effort --verbose

# Late join: run well after lab startup, with the publisher still alive.
ros2 topic echo /lab/last_status std_msgs/msg/String --qos-durability transient_local --qos-reliability reliable
ros2 topic echo /lab/volatile_status std_msgs/msg/String --qos-durability volatile --qos-reliability reliable
```

For incompatible/volatile tests, wait about five seconds after endpoint discovery
then stop the echo. No data is expected; the transient-local subscriber should
receive the previous status once. Reliability policy compatibility is different
from packet-loss recovery; formal network performance tests belong later.

### Distributed test

Build and source the same branch on both devices. Stop the laptop lab node
before starting it on the Pi (only one server/publisher instance).
Use `ip -br addr` to obtain the Pi address and ping it from the laptop.
On the Pi run `ros2 run drone_comm_lab lab_node`. Repeat the laptop commands
for topic, service, parameter and action. The same domain and compatible RMW
implementations are required. If discovery fails, compare the full doctor
reports, discovery settings and WLAN client isolation/firewall.

To demonstrate isolation on the laptop, stop its subscribers, then use:

```bash
export ROS_DOMAIN_ID=43
ros2 daemon stop
ros2 topic list
# /lab/battery should be absent after discovery time.
export ROS_DOMAIN_ID=42
ros2 daemon stop
ros2 topic list
```

On laptop, optionally inspect the topic graph with `ros2 run rqt_graph rqt_graph`
(if installed).

### Automated checks

Stop all running lab nodes first. In a sourced terminal on either host:

```bash
cd ~/autonomous-drone/ros2_ws
# Test uses fixed /lab names; isolate it from the manual lab.
export ROS_DOMAIN_ID=44
colcon test --packages-select drone_comm_lab --event-handlers console_direct+
colcon test-result --verbose
export ROS_DOMAIN_ID=42
```

Tests include pure validation/threshold rules and ROS integration (topic,
service, parameter, action acceptance, feedback, result, cancellation and QoS).
The integration test needs ROS 2, generated interfaces and working DDS discovery.
It does not replace the real two-host experiment.

## Traceability and evidence

These are task-level checks supporting the proposed Stage 1 goals G-01
(computing), G-05 (monitoring), G-06 (verification) and G-11 (modularity).
They provide preliminary evidence for SYS-REQ-002, SYS-REQ-007,
SYS-REQ-016 and SYS-REQ-017 but do not fulfill those end-to-end requirements.
The existing system requirements and verification plan remain unchanged.
For each TC-106 test record commit, device, ROS distro/RMW, expected result,
observed result, PASS/FAIL/BLOCKED, and terminal log/screenshot link.

- [ ] Explain: interfaces, DDS/RMW and QoS
- [ ] Demonstrate: local and distributed communication
- [ ] Verify: test cases executed and evidence recorded
- [ ] Document: source, commands and findings in repo
- [ ] Review: owner approval and merge

Do not mark S1.06 complete until the owner verifies the task and approves the PR.
