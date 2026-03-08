import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
import random

class NavigationNode(Node):

    def __init__(self):

        super().__init__('navigation_node')

        self.publisher = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        self.timer = self.create_timer(
            1.0,
            self.navigate
        )

    def navigate(self):

        msg = Twist()

        msg.linear.x = 0.5
        msg.angular.z = random.uniform(-0.5,0.5)

        self.publisher.publish(msg)

        self.get_logger().info("Robot navigating in mine")

def main(args=None):

    rclpy.init(args=args)

    node = NavigationNode()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()

if __name__ == '__main__':
    main()