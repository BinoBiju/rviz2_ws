import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
import math

class ObstacleDetector(Node):

    def __init__(self):
        super().__init__('obstacle_detector')

        # Distance threshold (meters)
        self.declare_parameter('threshold', 10)
        self.threshold = self.get_parameter('threshold').value

        self.subscription = self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10
        )

        self.get_logger().info(
            f'Obstacle detector started. Threshold = {self.threshold} m'
        )

    def scan_callback(self, msg):
        # Filter out invalid readings (inf, nan)
        valid_ranges = [
            r for r in msg.ranges
            if not math.isinf(r) and not math.isnan(r)
        ]

        if not valid_ranges:
            return

        min_distance = min(valid_ranges)

        if min_distance < self.threshold:
            self.get_logger().warn(
                f'Obstacle near! Distance = {min_distance:.2f} m'
            )


def main(args=None):
    rclpy.init(args=args)
    node = ObstacleDetector()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()

