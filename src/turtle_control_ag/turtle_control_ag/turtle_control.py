import math

import rclpy
from rclpy.node import Node

from geometry_msgs.msg import Twist, Pose2D
from turtlesim.msg import Pose


class TurtleController(Node):

    def __init__(self):
        super().__init__('turtle_controller')

        # Parâmetros de controle
        self.v_max = 1.0
        self.k_omega = 4.0

        # Estado atual
        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0

        # Objetivo
        self.xd = None
        self.yd = None

        # Publisher de velocidade
        self.cmd_pub = self.create_publisher(
            Twist,
            '/turtle1/cmd_vel',
            10
        )

        # Subscriber da pose
        self.pose_sub = self.create_subscription(
            Pose,
            '/turtle1/pose',
            self.pose_callback,
            10
        )

        # Subscriber do objetivo
        self.goal_sub = self.create_subscription(
            Pose2D,
            'goal',
            self.goal_callback,
            10
        )

        # Timer de controle
        self.timer = self.create_timer(0.1, self.control_loop)

        self.get_logger().info('Turtle Controller iniciado.')

    def pose_callback(self, msg: Pose):
        self.x = msg.x
        self.y = msg.y
        self.theta = msg.theta

    def goal_callback(self, msg: Pose2D):
        self.xd = msg.x
        self.yd = msg.y
        self.get_logger().info(
            f'Novo objetivo recebido: x={self.xd:.2f}, y={self.yd:.2f}'
        )

    def control_loop(self):
        if self.xd is None or self.yd is None:
            return

        # Erros
        dx = self.xd - self.x
        dy = self.yd - self.y

        rho = math.sqrt(dx**2 + dy**2)
        alpha = math.atan2(dy, dx) - self.theta

        # Normalizar alpha para [-pi, pi]
        alpha = math.atan2(math.sin(alpha), math.cos(alpha))

        # Lei de controle
        v = self.v_max * math.tanh(rho)
        omega = self.k_omega * alpha

        # Se estiver muito perto do alvo, parar
        if rho < 0.05:
            v = 0.0
            omega = 0.0

        # Publicar comando
        cmd = Twist()
        cmd.linear.x = v
        cmd.angular.z = omega

        self.cmd_pub.publish(cmd)


def main(args=None):
    rclpy.init(args=args)

    node = TurtleController()
    rclpy.spin(node)

    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
