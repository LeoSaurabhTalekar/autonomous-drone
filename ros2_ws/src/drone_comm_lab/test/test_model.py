"""Unit tests for input validation and the simulated health threshold."""

import unittest

from drone_comm_lab.model import healthy, valid_battery, valid_steps


class ModelTest(unittest.TestCase):
    def test_battery_range(self):
        for value in (0.0, 20.0, 85.0, 100.0):
            self.assertTrue(valid_battery(value))
        for value in (-0.1, 100.1, float('nan'), float('inf'), -float('inf'), 85, '85', True):
            self.assertFalse(valid_battery(value))

    def test_health_threshold(self):
        self.assertFalse(healthy(19.9))
        self.assertTrue(healthy(20.0))
        self.assertTrue(healthy(85.0))

    def test_step_count(self):
        for steps in (1, 5, 20):
            self.assertTrue(valid_steps(steps))
        for steps in (-5, 0, 21, 1.0, True):
            self.assertFalse(valid_steps(steps))
