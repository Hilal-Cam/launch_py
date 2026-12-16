import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist


class DaireParam(Node):
    def __init__(self):
        super().__init__("daire_param")
        self.declare_parameter("hiz", 1.5)
        self.declare_parameter("yaricap", 1.5)
        self.pub = self.create_publisher(Twist, "turtle1/cmd_vel", 10)
        self.timer = self.create_timer(0.1, self.hareket_et)

    def hareket_et(self):
        hiz = float(self.get_parameter("hiz").value)
        yaricap = max(float(self.get_parameter("yaricap").value), 0.1)
        msg = Twist()
        msg.linear.x = hiz
        msg.angular.z = hiz / yaricap
        self.pub.publish(msg)


def main(args=None):
    rclpy.init(args=args)
    node = DaireParam()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
