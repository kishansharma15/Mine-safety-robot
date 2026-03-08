import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class GasSensorNode(Node):

    def __init__(self):

        super().__init__('gas_sensor_node')

        self.publisher = self.create_publisher(
            Float32,
            '/gas_level',
            10
        )

        self.timer = self.create_timer(
            2.0,
            self.read_sensor
        )

    def read_sensor(self):

        gas = Float32()

        gas.data = random.uniform(0,100)

        self.publisher.publish(gas)

        self.get_logger().info(f"Gas Level: {gas.data}")

def main(args=None):

    rclpy.init(args=args)

    node = GasSensorNode()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()

if __name__ == '__main__':
    main()