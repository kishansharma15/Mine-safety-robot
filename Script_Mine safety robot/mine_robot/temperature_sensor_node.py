import rclpy
from rclpy.node import Node
from std_msgs.msg import Float32
import random

class TemperatureSensor(Node):

    def __init__(self):

        super().__init__('temperature_sensor')

        self.publisher = self.create_publisher(
            Float32,
            '/temperature',
            10
        )

        self.timer = self.create_timer(
            3.0,
            self.publish_temp
        )

    def publish_temp(self):

        temp = Float32()

        temp.data = random.uniform(20,60)

        self.publisher.publish(temp)

        self.get_logger().info(f"Temperature: {temp.data}")

def main(args=None):

    rclpy.init(args=args)

    node = TemperatureSensor()

    rclpy.spin(node)

    node.destroy_node()

    rclpy.shutdown()

if __name__ == '__main__':
    main()