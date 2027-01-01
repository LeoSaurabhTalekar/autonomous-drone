"""ROS 2 integration checks; run after colcon build in an isolated domain."""

import time
import unittest

import rclpy
from action_msgs.msg import GoalStatus
from rcl_interfaces.srv import SetParameters
from rclpy.action import ActionClient
from rclpy.executors import MultiThreadedExecutor
from rclpy.node import Node
from rclpy.parameter import Parameter
from rclpy.qos import DurabilityPolicy, ReliabilityPolicy
from std_msgs.msg import Float32, String
from std_srvs.srv import Trigger

from drone_comm_lab.lab_node import DroneLabNode, communication_qos
from drone_lab_interfaces.action import Inspect


class CommunicationTest(unittest.TestCase):
    def setUp(self):
        rclpy.init(args=[])
        self.addCleanup(rclpy.try_shutdown)
        self.server = DroneLabNode()
        self.addCleanup(self.server.destroy_node)
        self.addCleanup(self.server.inspect_server.destroy)
        self.client = Node('s106_test_client')
        self.addCleanup(self.client.destroy_node)
        self.executor = MultiThreadedExecutor(num_threads=3)
        self.executor.add_node(self.server)
        self.executor.add_node(self.client)
        self.addCleanup(self.executor.shutdown)

    def wait(self, predicate, timeout=10.0):
        """Spin both nodes until a condition holds or a bounded timeout expires."""
        deadline = time.monotonic() + timeout
        while not predicate() and time.monotonic() < deadline:
            self.executor.spin_once(timeout_sec=0.1)
        self.assertTrue(predicate(), 'ROS communication timed out')

    def result(self, future, timeout=10.0):
        self.wait(future.done, timeout)
        return future.result()

    def test_topic_parameter_service(self):
        readings = []
        self.client.create_subscription(
            Float32, '/lab/battery', lambda msg: readings.append(msg.data), 10
        )
        self.wait(lambda: 85.0 in readings)

        health = self.client.create_client(Trigger, '/lab/get_health')
        self.wait(health.service_is_ready)
        response = self.result(health.call_async(Trigger.Request()))
        self.assertTrue(response.success)

        params = self.client.create_client(
            SetParameters, '/drone_lab_node/set_parameters'
        )
        self.wait(params.service_is_ready)

        def set_value(value):
            param = Parameter('battery_percent', value=value)
            request = SetParameters.Request(parameters=[param.to_parameter_msg()])
            return self.result(params.call_async(request)).results[0]

        self.assertTrue(set_value(15.0).successful)
        self.wait(lambda: 15.0 in readings)
        response = self.result(health.call_async(Trigger.Request()))
        self.assertFalse(response.success)
        self.assertIn('15.0%', response.message)
        self.assertFalse(set_value(101.0).successful)
        response = self.result(health.call_async(Trigger.Request()))
        self.assertIn('15.0%', response.message)

    def test_action_success_rejection_and_cancellation(self):
        action = ActionClient(self.client, Inspect, '/lab/inspect')
        self.wait(action.server_is_ready)
        invalid = self.result(action.send_goal_async(Inspect.Goal(steps=0)))
        self.assertFalse(invalid.accepted)

        feedback = []
        goal = self.result(action.send_goal_async(
            Inspect.Goal(steps=3),
            feedback_callback=lambda msg: feedback.append(msg.feedback.progress_percent),
        ))
        self.assertTrue(goal.accepted)
        result = self.result(goal.get_result_async())
        self.assertEqual(result.status, GoalStatus.STATUS_SUCCEEDED)
        self.assertEqual(result.result.completed_steps, 3)
        self.wait(lambda: 100.0 in feedback)
        self.assertEqual(len(feedback), 3)
        self.assertTrue(all(a < b for a, b in zip(feedback, feedback[1:])))

        feedback.clear()
        goal = self.result(action.send_goal_async(
            Inspect.Goal(steps=20),
            feedback_callback=lambda msg: feedback.append(msg.feedback.progress_percent),
        ))
        self.assertTrue(goal.accepted)
        self.wait(lambda: bool(feedback))
        concurrent = self.result(action.send_goal_async(Inspect.Goal(steps=1)))
        self.assertFalse(concurrent.accepted)
        canceled = self.result(goal.cancel_goal_async())
        self.assertTrue(canceled.goals_canceling)
        result = self.result(goal.get_result_async())
        self.assertEqual(result.status, GoalStatus.STATUS_CANCELED)
        self.assertLess(result.result.completed_steps, 20)

        # A completed/canceled goal must not permanently reserve the server.
        next_goal = self.result(action.send_goal_async(Inspect.Goal(steps=1)))
        self.assertTrue(next_goal.accepted)
        self.assertEqual(
            self.result(next_goal.get_result_async()).status, GoalStatus.STATUS_SUCCEEDED
        )

    def test_qos_compatibility_and_durability(self):
        matched = []
        incompatible = []
        retained = []
        volatile = []
        self.client.create_subscription(
            Float32, '/lab/battery_best_effort', lambda msg: matched.append(msg.data),
            communication_qos(reliability=ReliabilityPolicy.BEST_EFFORT, depth=2),
        )
        self.client.create_subscription(
            Float32, '/lab/battery_best_effort', lambda msg: incompatible.append(msg.data),
            communication_qos(reliability=ReliabilityPolicy.RELIABLE),
        )
        self.client.create_subscription(
            String, '/lab/last_status', lambda msg: retained.append(msg.data),
            communication_qos(durability=DurabilityPolicy.TRANSIENT_LOCAL, depth=1),
        )
        self.client.create_subscription(
            String, '/lab/volatile_status', lambda msg: volatile.append(msg.data),
            communication_qos(depth=1),
        )
        self.wait(lambda: bool(retained) and len(matched) >= 2)
        self.assertEqual(retained, ['Simulated communication lab initialized'])
        self.assertEqual(incompatible, [])
        self.assertEqual(volatile, [])
