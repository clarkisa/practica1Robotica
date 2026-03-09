import rclpy
from rclpy.node import Node

from std_msgs.msg import Float32
import random


class RobotPublisher(Node):

    def __init__(self):
        super().__init__('robot_sensor_publisher')

        # publicador 1
        self.velocity_pub = self.create_publisher(Float32, 'robot_velocity', 10)

        # publicador 2
        self.battery_pub = self.create_publisher(Float32, 'robot_battery', 10)

        timer_period = 0.5  # 2 Hz
        self.timer = self.create_timer(timer_period, self.timer_callback)

    def timer_callback(self):

        velocity = Float32()
        battery = Float32()

        # valores simulados
        velocity.data = random.uniform(0.0, 2.5)
        battery.data = random.uniform(0.0, 100.0)

        # publicar
        self.velocity_pub.publish(velocity)
        self.battery_pub.publish(battery)

        # mostrar en consola
        self.get_logger().info(f'Velocity: {velocity.data:.2f} m/s')
        self.get_logger().info(f'Battery: {battery.data:.2f} %')


def main(args=None):

    rclpy.init(args=args)

    node = RobotPublisher()

    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()