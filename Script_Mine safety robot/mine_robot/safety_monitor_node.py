import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32

class SafetyMonitor(Node):

    def __init__(self):

        super().__init__('safety_monitor')

        self.create_subscription(
            Float32,
            '/gas_level',
            self.gas_callback,
            10
        )

        self.create_subscription(
            Float32,
            '/temperature',
            self.temp_callback,
            10
        )

    def gas_callback(self,msg):

        if msg.data > 70:

            self.get_logger().warn("⚠ GAS LEAK DETECTED")

    def temp_callback(self,msg):

        if msg.data > 50:

            self.get_logger().warn("⚠ HIGH TEMPERATURE")

def main(args=None):

    rclpy.init(args=args)

    node = SafetyMonitor()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()

if __name__ == '__main__':
    main()