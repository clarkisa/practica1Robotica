import rclpy
from rclpy.node import Node

from std_msgs.msg import Float32


class My_Subscriber(Node):

    def __init__(self):
        super().__init__('monitor')

        self.velocity = 0.0
        self.battery = 100.0

        self.vel_subscription = self.create_subscription(
            Float32,
            'robot_velocity',
            self.velocity_callback,
            10)

        self.bat_subscription = self.create_subscription(
            Float32,
            'robot_battery',
            self.battery_callback,
            10)

    def velocity_callback(self, msg):
        self.velocity = msg.data
        self.get_logger().info(f'Velocidad: {self.velocity}')
        self.evaluate_rules()

    def battery_callback(self, msg):
        self.battery = msg.data
        self.get_logger().info(f'Bateria: {self.battery}')
        self.evaluate_rules()

    def evaluate_rules(self):

        if self.velocity > 2.0:
            self.get_logger().info("ALERTA VELOCIDAD")

        if self.battery < 10:
            self.get_logger().info("CRITICAL BATTERY")

        elif self.battery < 20:
            self.get_logger().info("ALERTA BATERIA")


def main(args=None):
    rclpy.init(args=args)

    minimal_subscriber = My_Subscriber()

    rclpy.spin(minimal_subscriber)

    minimal_subscriber.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()