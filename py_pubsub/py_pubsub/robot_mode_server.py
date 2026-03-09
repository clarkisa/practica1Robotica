import rclpy
from rclpy.node import Node

from my_interface.srv import RobotMode


class RobotModeServer(Node):

    def __init__(self):
        super().__init__('robot_mode_server')

        self.service = self.create_service(
            RobotMode,
            '/set_robot_mode',
            self.callback_mode
        )
        
        self.current_mode = "MANUAL"

        self.get_logger().info("Servicio /set_robot_mode listo")

    def callback_mode(self, request, response):

        if request.mode == 0:
            self.current_mode = "MANUAL"

        elif request.mode == 1:
            self.current_mode = "AUTONOMOUS"

        elif request.mode == 2:
            self.current_mode = "SAFE_MODE"

        else:
            response.result = "Modo invalido"
            return response

        response.result = f"Robot mode changed -> {self.current_mode}"

        self.get_logger().info(response.result)

        return response


def main(args=None):

    rclpy.init(args=args)

    node = RobotModeServer()

    rclpy.spin(node)

    rclpy.shutdown()


if __name__ == '__main__':
    main()