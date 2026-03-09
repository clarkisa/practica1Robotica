import rclpy
from rclpy.node import Node

from std_msgs.msg import Float32
from std_msgs.msg import String


class My_Subscriber(Node):

    def __init__(self):
        super().__init__('robot_state_node')

        self.velocity = 0.0
        self.battery = 100.0
        self.anterior_state = "NORMAL"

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
        
        self.publisher = self.create_publisher(
            String,
            '/robot_state',
            10
        )

    def velocity_callback(self, msg):
        self.velocity = msg.data
        self.get_logger().info(f'Velocidad: {self.velocity}')
        self.desicion()

    def battery_callback(self, msg):
        self.battery = msg.data
        self.get_logger().info(f'Bateria: {self.battery}')
        self.desicion()

    def desicion(self):

        if self.velocity > 2.0:
            new_state="ALERTA VELOCIDAD"

        if self.battery < 10:
            new_state="CRITICAL BATTERY"

        elif self.battery < 20:
            new_state="ALERTA BATERIA"
        else:
            new_state="NORMAL"
        if new_state != self.anterior_state:

            self.anterior_state = new_state

            msg = String()
            msg.data = new_state

            self.publisher.publish(msg)

            self.get_logger().info(f'Estado del robot: {new_state}')


def main(args=None):
    rclpy.init(args=args)

    minimal_subscriber = My_Subscriber()

    rclpy.spin(minimal_subscriber)

    minimal_subscriber.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()