"""ROS 2 sürüş düğümü: /joint_states (10 hareketli eklem) + TF odom→base_link + /odom.
Mod 'senaryo' (varsayılan): hazır tur (kalkış, viraj, keskin dönüş, fren) döngüde.
Mod 'cmd_vel': /cmd_vel (geometry_msgs/Twist) → linear.x hedef hız [m/s], angular.z hedef yaw hızı [rad/s] (Ackermann'a çevrilir).
Çalıştır: ros2 launch vaccino_description surus.launch.py [mod:=cmd_vel]"""
import math
import rclpy
from rclpy.node import Node
from sensor_msgs.msg import JointState
from nav_msgs.msg import Odometry
from geometry_msgs.msg import TransformStamped, Twist
from tf2_ros import TransformBroadcaster
from .surus_cekirdek import Arac, EKLEMLER, P, senaryo_komutu

def quat_yaw(y):
    return (0.0, 0.0, math.sin(y / 2), math.cos(y / 2))

class Surus(Node):
    def __init__(self):
        super().__init__("vaccino_surus")
        self.mod = self.declare_parameter("mod", "senaryo").value
        self.hz = float(self.declare_parameter("frekans", 50.0).value)
        self.arac = Arac(); self.t = 0.0; self.cmd = (0.0, 0.0)
        self.js = self.create_publisher(JointState, "joint_states", 10)
        self.od = self.create_publisher(Odometry, "odom", 10)
        self.tf = TransformBroadcaster(self)
        if self.mod == "cmd_vel":
            self.create_subscription(Twist, "cmd_vel", lambda m: setattr(self, "cmd", (m.linear.x, m.angular.z)), 10)
        self.create_timer(1.0 / self.hz, self.dongu)
        self.get_logger().info(f"Vaccino sürüş düğümü: mod={self.mod}, {self.hz:.0f} Hz")

    def komut(self):
        if self.mod == "senaryo":
            return senaryo_komutu(self.t)
        v_h, w_h = self.cmd; a = self.arac
        e = v_h - a.v
        tork = max(0.0, min(P["T_motor_max"], 60.0 * e + 4.0)) if e > -0.05 else 0.0
        fren = min(P["F_fren_max_g"], -0.3 * e) if e < -0.05 else 0.0
        delta = math.atan(P["L"] * w_h / v_h) if abs(v_h) > 0.1 else 0.0
        return tork, fren, delta

    def dongu(self):
        dt = 1.0 / self.hz; a = self.arac
        a.adim(dt, *self.komut()); self.t += dt
        now = self.get_clock().now().to_msg()
        e = a.eklem_durumu()
        m = JointState(); m.header.stamp = now; m.name = EKLEMLER; m.position = [float(e[k]) for k in EKLEMLER]
        self.js.publish(m)
        q = quat_yaw(a.yaw)
        tf = TransformStamped(); tf.header.stamp = now; tf.header.frame_id = "odom"; tf.child_frame_id = "base_link"
        tf.transform.translation.x, tf.transform.translation.y = a.x, a.y
        tf.transform.rotation.x, tf.transform.rotation.y, tf.transform.rotation.z, tf.transform.rotation.w = q
        self.tf.sendTransform(tf)
        o = Odometry(); o.header = tf.header; o.child_frame_id = "base_link"
        o.pose.pose.position.x, o.pose.pose.position.y = a.x, a.y
        o.pose.pose.orientation.x, o.pose.pose.orientation.y, o.pose.pose.orientation.z, o.pose.pose.orientation.w = q
        o.twist.twist.linear.x = a.v; o.twist.twist.angular.z = a.v * math.tan(a.delta) / P["L"]
        self.od.publish(o)

def main():
    rclpy.init(); n = Surus()
    try:
        rclpy.spin(n)
    except KeyboardInterrupt:
        pass
    n.destroy_node(); rclpy.try_shutdown()

if __name__ == "__main__":
    main()
