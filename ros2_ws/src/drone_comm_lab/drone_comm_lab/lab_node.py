"""Simulated topics, services, actions, parameters and QoS for S1.06."""

from threading import Lock
import time

import rclpy
from rcl_interfaces.msg import FloatingPointRange, ParameterDescriptor, SetParametersResult
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.callback_groups import ReentrantCallbackGroup
from rclpy.executors import ExternalShutdownException, MultiThreadedExecutor
from rclpy.node import Node
from rclpy.qos import DurabilityPolicy, HistoryPolicy, QoSProfile, ReliabilityPolicy
from std_msgs.msg import Float32, String
from std_srvs.srv import Trigger

from drone_lab_interfaces.action import Inspect
from drone_comm_lab.model import healthy, valid_battery, valid_steps


def communication_qos(reliability=ReliabilityPolicy.RELIABLE,
                      durability=DurabilityPolicy.VOLATILE, depth=10):
    """Construct an explicit Keep Last profile."""
    return QoSProfile(
        history=HistoryPolicy.KEEP_LAST,
        depth=depth,
        reliability=reliability,
        durability=durability,
    )


class DroneLabNode(Node):
    """Run a bounded, software-only demonstration; never command hardware."""

    def __init__(self):
        super().__init__('drone_lab_node')

        self.add_on_set_parameters_callback(self.validate_parameters)
        self.declare_parameter(
            'battery_percent', 85.0,
            ParameterDescriptor(
                description='Simulated battery percentage; not real telemetry.',
                floating_point_range=[
                    FloatingPointRange(from_value=0.0, to_value=100.0, step=0.0)
                ],
            ),
        )

        self.battery_publisher = self.create_publisher(
            Float32, '/lab/battery', communication_qos()
        )
        self.best_effort_publisher = self.create_publisher(
            Float32, '/lab/battery_best_effort',
            communication_qos(reliability=ReliabilityPolicy.BEST_EFFORT, depth=2),
        )

        # A controlled durability experiment: one publication per startup.
        # Both publishers remain alive, but only transient local retains history.
        self.retained_status = self.create_publisher(
            String, '/lab/last_status',
            communication_qos(durability=DurabilityPolicy.TRANSIENT_LOCAL, depth=1),
        )
        self.volatile_status = self.create_publisher(
            String, '/lab/volatile_status', communication_qos(depth=1)
        )
        status = String(data='Simulated communication lab initialized')
        self.retained_status.publish(status)
        self.volatile_status.publish(status)

        self.timer = self.create_timer(1.0, self.publish_battery)
        self.health_service = self.create_service(
            Trigger, '/lab/get_health', self.get_health
        )

        # Reserve a single goal before accepting it. Other executor threads
        # can still deliver timer/service/parameter and cancellation callbacks.
        self._goal_lock = Lock()
        self._goal_reserved = False
        self.action_group = ReentrantCallbackGroup()
        self.inspect_server = ActionServer(
            self, Inspect, '/lab/inspect',
            execute_callback=self.execute_inspection,
            goal_callback=self.accept_goal,
            cancel_callback=self.accept_cancel,
            callback_group=self.action_group,
        )

        self.get_logger().info('S1.06 simulation ready (no hardware control)')

    def validate_parameters(self, parameters):
        """Reject invalid battery updates without changing the prior value."""
        for parameter in parameters:
            if parameter.name == 'battery_percent' and not valid_battery(parameter.value):
                return SetParametersResult(
                    successful=False,
                    reason='battery_percent must be a finite double from 0.0 to 100.0',
                )
        return SetParametersResult(successful=True)

    def publish_battery(self):
        """Publish the same simulated reading with two reliability policies."""
        value = self.get_parameter('battery_percent').value
        msg = Float32(data=value)
        self.battery_publisher.publish(msg)
        self.best_effort_publisher.publish(msg)

    def get_health(self, request, response):
        """Evaluate the illustrative health threshold on request."""
        battery = self.get_parameter('battery_percent').value
        response.success = healthy(battery)
        response.message = f'Simulated battery: {battery:.1f}%'
        return response

    def accept_goal(self, goal_request):
        """Reject invalid or concurrent goals; reserve an accepted goal."""
        with self._goal_lock:
            if self._goal_reserved or not valid_steps(goal_request.steps):
                return GoalResponse.REJECT
            self._goal_reserved = True
        return GoalResponse.ACCEPT

    def accept_cancel(self, goal_handle):
        """Accept cancellation of a simulated operation."""
        return CancelResponse.ACCEPT

    def execute_inspection(self, goal_handle):
        """Report progress and a terminal outcome for a simulated operation."""
        total = goal_handle.request.steps
        completed = 0
        result = Inspect.Result()
        try:
            for _ in range(total):
                if goal_handle.is_cancel_requested:
                    break
                time.sleep(0.5)  # Simulated work, no flight or sensor calls.
                if goal_handle.is_cancel_requested:
                    break
                completed += 1
                goal_handle.publish_feedback(
                    Inspect.Feedback(progress_percent=100.0 * completed / total)
                )

            result.completed_steps = completed
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
            else:
                goal_handle.succeed()
            return result
        except Exception as exc:
            self.get_logger().error(f'Simulated inspection failed: {exc}')
            result.completed_steps = completed
            if goal_handle.is_active:
                goal_handle.abort()
            return result
        finally:
            with self._goal_lock:
                self._goal_reserved = False


def main(args=None):
    """Spin concurrently so cancellation can be processed during simulated work."""
    rclpy.init(args=args)
    node = None
    executor = MultiThreadedExecutor(num_threads=3)
    try:
        node = DroneLabNode()
        executor.add_node(node)
        executor.spin()
    except (KeyboardInterrupt, ExternalShutdownException):
        pass
    finally:
        executor.shutdown()
        if node is not None:
            node.inspect_server.destroy()
            node.destroy_node()
        rclpy.try_shutdown()


if __name__ == '__main__':
    main()
