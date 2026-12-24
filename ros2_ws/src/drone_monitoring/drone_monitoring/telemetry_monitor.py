
import rclpy

from rclpy.node import Node
from std_msgs.msg import String


class TelemetryMonitor(Node):

    def __init__(self):
        super().__init__('telemetry_monitor')

        self.subscription = self.create_subscription(
            String,
            '/drone/telemetry/mock',
            self.telemetry_callback,
            10
        )

        self.message_count = 0

        self.get_logger().info(
            'Telemetry monitor initialized'
        )

    def telemetry_callback(self, msg):
        self.message_count += 1

        self.get_logger().info(
            f'Received [{self.message_count}]: '
            f'{msg.data}'
        )


def main(args=None):
    rclpy.init(args=args)

    node = TelemetryMonitor()

    try:
        rclpy.spin(node)

    except KeyboardInterrupt:
        pass

    finally:
        node.destroy_node()

        if rclpy.ok():
            rclpy.shutdown()


if __name__ == '__main__':
    main()
