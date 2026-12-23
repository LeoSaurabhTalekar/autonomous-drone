# Stage 1 verification plan

Revision 0.1 | All cases NOT RUN | Targets subject to baseline approval

## Environments

- **UNIT:** Host-based automated tests; no hardware.
- **INT:** ROS 2 integration with mock/simulated components; selected hardware when stated.
- **SITL:** Software-in-the-loop flight-controller simulation, no physical flight.
- **BENCH:** Physical hardware, propellers removed; follow reviewed safety checklist and approved electrical setup.
- **CI:** GitHub Actions runner with documented dependencies.
- **REVIEW:** Document or configuration inspection.

A real flight controller on a bench is not automatically HIL. HIL requires the physical controller to participate in a real-time simulated plant/sensor feedback loop. This initial plan does not assert that HIL has been implemented.

## Test cases

| Test ID | Requirement | Environment | Procedure | Pass criteria / evidence |
|---|---|---|---|---|
| TC-001 | SYS-REQ-001 | BENCH | Run camera node at agreed resolution for 60 s after warm-up; count received frames and inspect timestamps. | At least 900 received frames in 60 s; valid timestamps and agreed resolution; save frame-count report. |
| TC-002 | SYS-REQ-002 | BENCH | Run documented ROS 2 launch command; query node graph within 30 s. | All nodes on approved expected-node list appear; save node list and launch log. |
| TC-003 | SYS-REQ-003 | SITL, then BENCH when interface is confirmed | Connect approved adapter; record decoded telemetry for 60 s; compare status against simulator/controller reference. | Agreed fields match reference; at least 60 valid status samples in 60 s; save recording. Bench evidence remains pending until supported. |
| TC-004 | SYS-REQ-004 | INT/SITL | Stop valid incoming link-status messages while monitoring status output. | Disconnected state emitted within 2 s of last valid status; save timestamped log. |
| TC-005 | SYS-REQ-005 | UNIT | Provide three valid waypoints, empty list, then NaN/Inf waypoint cases. | Valid list accepted; invalid inputs rejected and no movement request emitted; assertions pass. |
| TC-006 | SYS-REQ-006 | SITL | Run agreed nominal three-waypoint scenario; log ground-truth pose and mission state. | Waypoints reached in order within 2 m for 2 continuous s each; completed within 180 s; save trajectory and event log. |
| TC-007 | SYS-REQ-007 | INT | Inject changes to camera status, link status and mission status individually. | Each displayed/logged state matches injected state within 2 s; save event timestamps. |
| TC-008 | SYS-REQ-008 | SITL | Run a simulated mission; inject a communication error; retrieve the resulting log. | Timestamped mission transitions and communication error are present and retrievable; archive log. |
| TC-009 | SYS-REQ-009 | SITL | Simulate link loss during mission; restore link without restart; then issue explicit mission start with readiness satisfied. | No new movement requests while disconnected or immediately after reconnection; only allowed after explicit valid restart; save command trace. |
| TC-010 | SYS-REQ-010 | SITL | Review flight-controller failsafe config; stop companion application during simulated mission. | Flight controller independently enters documented configured safe state within approved timeout (target ≤5 s); save simulator/controller log. |
| TC-011 | SYS-REQ-011 | REVIEW/BENCH | Inspect bench checklist and verify propellers are removed before powered tests. | Checklist includes propeller removal, approved wiring/power and stop conditions; recorded completion before bench tests. |
| TC-012 | SYS-REQ-012 | INT, BENCH if needed | Launch application against simulated and supported hardware adapters using configuration, without changing navigation source. | Both satisfy approved interface contract; navigation source remains identical; save configs and integration results. |
| TC-013 | SYS-REQ-013 | UNIT/CI | Execute navigation tests for all four required behaviors. | Each required behavior has an assertion and passes; save test report. |
| TC-014 | SYS-REQ-014 | CI | Open a test PR with passing build/tests; in an isolated test PR or commit introduce a failing test. | Workflow runs in both cases; failing test produces failed check; save workflow links. |
| TC-015 | SYS-REQ-015 | REVIEW | Compare requirement IDs and test references in both documents. | No duplicate IDs, orphan requirements or orphan tests; save review record. |
| TC-016 | SYS-REQ-016 | INT | Check out release tag in a clean environment; follow documented setup, build and simulation launch instructions. | Build succeeds and expected simulation nodes start without undocumented code edits; save commands/logs. |
| TC-017 | SYS-REQ-017 | BENCH/INT | Run camera on Raspberry Pi for 60 s; subscribe from a separate host over configured LAN. | Camera node remains active; at least one decoded image received in each 1 s interval; save subscriber report. |
| TC-018 | SYS-REQ-018 | INT/SITL | Start system; observe movement-request output with missing readiness, then ready without mission start, then ready with valid start. | No movement requests in first two states; movement requests permitted in third state; save command trace. |

## Execution record template

Copy this block for each execution and keep evidence paths or links under the test record.

```yaml
test_id: TC-XXX
requirement_id: SYS-REQ-XXX
revision_or_commit: TBD
environment: TBD
configuration: TBD
executed_at: TBD
expected_result: TBD
actual_result: TBD
status: NOT_RUN # PASS, FAIL, BLOCKED
evidence: TBD
issue_or_pr: TBD
```

## Release gate

The documentation task S1.03 can be closed after traceability review and merge. The Stage 1 release requires actual execution and review of applicable tests and evidence; blocked tests must be resolved or explicitly handled via a reviewed scope change. No real-flight readiness is implied by passing simulation tests.
