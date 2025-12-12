import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from turtlesim_interfaces.msg import Telemetry
import math

class SquareNode(Node):
    def __init__(self):
        super().__init__('square_node')
    # Publishers
        # Kaplumbağaya ait hız komutu
        self.cmd_vel_pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10) 
        # Telemetri verisi yayınlamak için
        self.telemetry_pub = self.create_publisher(Telemetry, '/telemetry', 10)

    #Subscribers
        self.pose_pub = self.create_subscription(Pose, '/turtle1/pose', self.pose_callback, 10)

    # Kare Çizmek için
        self.timer = self.create_timer(0.5, self.control_loop) # 0.5 saniyede bir
        self.move_state = 0 # 0: ileri , 1:Dön
        self.counter = 0 

    # Son okunan konum 
        self.current_pose = Pose()

        self.get_logger().info("Square Node Başlatıldı! Kare Çiziliyor...")
    def pose_callback(self, msg):
        """Konumu sürekli güncelle ve telemetri yayınla"""
        self.current_pose = msg

        #Telemetry mesajı
        telemetry_msg = Telemetry()
        telemetry_msg.x = msg.x
        telemetry_msg.y = msg.y
        telemetry_msg.theta = msg.theta
        telemetry_msg.linear_velocity = msg.linear_velocity
        telemetry_msg.angular_velocity = msg.angular_velocity

        self.telemetry_pub.publish(telemetry_msg)
    def control_loop(self):
        """Kare Çizme """
        vel_msg = Twist()

        # Basit durum makinesi
        # 4 birim süre ileri , 2birim dön

        if self.move_state == 0:
            vel_msg.linear.x = 2.0
            vel_msg.angular.z = 0.0
            self.counter += 1
            if self.counter >= 4:
                self.move_state = 1
                self.counter = 0
                self.get_logger().info("Köşeye gelindi, dönülüyor...")
        elif self.move_state == 1:
            vel_msg.linear.x = 0.0
            vel_msg.angular.z = math.pi/2 # 90 derece
            self.counter += 1
            if self.counter >= 2:
                self.move_state = 0
                self.counter = 0
                self.get_logger().info("Dönüş bitti, ileri gidiliyor...")
        self.cmd_vel_pub.publish(vel_msg)
def main(args=None):
    rclpy.init(args=args)
    node = SquareNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()
if __name__ == '__main__':
    main()




    