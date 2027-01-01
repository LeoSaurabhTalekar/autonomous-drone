"""Pure rules for the simulated communication lab."""

import math

MIN_STEPS = 1
MAX_STEPS = 20
HEALTH_THRESHOLD = 20.0


def valid_battery(value):
    """Accept only finite double percentages in the simulated sensor range."""
    return isinstance(value, float) and math.isfinite(value) and 0.0 <= value <= 100.0


def healthy(battery):
    """Return the simulated health status, not a physical flight readiness signal."""
    return battery >= HEALTH_THRESHOLD


def valid_steps(steps):
    """Accept only supported positive inspection step counts."""
    return type(steps) is int and MIN_STEPS <= steps <= MAX_STEPS
