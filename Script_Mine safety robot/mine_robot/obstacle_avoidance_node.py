import rclpy
from rclpy.node import Node
from sensor_msgs.msg import LaserScan
from geometry_msgs.msg import Twist

class ObstacleAvoidance(Node):

    def __init__(self):

        super().__init__('obstacle_avoidance')

        self.publisher = self.create_publisher(
            Twist,
            '/cmd_vel',
            10
        )

        self.create_subscription(
            LaserScan,
            '/scan',
            self.scan_callback,
            10
        )

    def scan_callback(self,msg):

        min_distance = min(msg.ranges)

        cmd = Twist()

        if min_distance < 1.0:

            cmd.angular.z = 0.5

        else:

            cmd.linear.x = 0.4

        self.publisher.publish(cmd)

def main(args=None):

    rclpy.init(args=args)

    node = ObstacleAvoidance()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()

if __name__ == '__main__':
    main()