import math
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from std_srvs.srv import Empty


class Yildiz(Node):
    def __init__(self):
        super().__init__('yildiz')
        self.pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.sub = self.create_subscription(Pose, '/turtle1/pose', self.pose_callback, 10)
        self.clear = self.create_client(Empty, '/clear')
        self.declare_parameter('kenar', 4.0)
        self.kenar = self.get_parameter('kenar').value
        self.pose = None

    def pose_callback(self, msg):
        self.pose = msg

    def hareket(self, ileri, acisal):
        mesaj = Twist()
        mesaj.linear.x = float(ileri)
        mesaj.angular.z = float(acisal)
        self.pub.publish(mesaj)

    def aci_duzelt(self, aci):
        return math.atan2(math.sin(aci), math.cos(aci))

    def yonel(self, hedef):
        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.1)
            hata = self.aci_duzelt(hedef - self.pose.theta)

            if abs(hata) < 0.005:
                break

            self.hareket(0.0, max(-2.0, min(2.0, 4 * hata)))

        self.hareket(0.0, 0.0)

    def go_to_goal(self, x, y):
        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.1)
            dx = x - self.pose.x
            dy = y - self.pose.y
            mesafe = math.hypot(dx, dy)

            if mesafe < 0.01:
                break

            hedef = math.atan2(dy, dx)
            hata = self.aci_duzelt(hedef - self.pose.theta)

            hiz = min(2.0, 2 * mesafe)

            if abs(hata) > 0.1:
                hiz = 0.0

            self.hareket(hiz, max(-2.0, min(2.0, 4 * hata)))

        self.hareket(0.0, 0.0)
        self.yonel(0.0)

    def ileri_git(self, uzunluk):
        rclpy.spin_once(self, timeout_sec=0.1)
        x = self.pose.x
        y = self.pose.y

        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.1)
            mesafe = math.hypot(self.pose.x - x, self.pose.y - y)
            kalan = uzunluk - mesafe

            if kalan < 0.01:
                break

            self.hareket(min(2.0, 3 * kalan), 0.0)

        self.hareket(0.0, 0.0)

    def sola_don(self, derece):
        rclpy.spin_once(self, timeout_sec=0.1)
        self.yonel(self.pose.theta + math.radians(derece))

    def yildiz_ciz(self):
        while self.pose is None:
            rclpy.spin_once(self)

        self.go_to_goal(3.0, 3.0)
        self.get_logger().info('Baslangic noktasina ulasildi.')

        self.clear.wait_for_service()
        istek = self.clear.call_async(Empty.Request())
        rclpy.spin_until_future_complete(self, istek)

        self.get_logger().info(f'Kenar uzunlugu: {self.kenar}')

        for i in range(5):
            self.ileri_git(self.kenar)
            self.sola_don(144)

        self.get_logger().info('Yildiz cizimi tamamlandi.')


def main(args=None):
    rclpy.init(args=args)
    node = Yildiz()
    node.yildiz_ciz()
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()
