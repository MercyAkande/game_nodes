#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import String

class Navigator(Node):
    def __init__(self):
        super().__init__('navigator')
        self.sub = self.create_subscription(String, '/obstacle_event', self.callback, 10)
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)
        self.get_logger().info('Navigator started, listening to /obstacle_event')

    def callback(self, msg: String):
        twist = Twist()
        if msg.data == 'STOP_YELLOW':
            twist.linear.x = 0.0
            twist.angular.z = 0.0
            self.get_logger().info('STOP_YELLOW received → robot halted')
        elif msg.data == 'turn_left':
            twist.angular.z = 0.5
        elif msg.data == 'turn_right':
            twist.angular.z = -0.5
        elif msg.data == 'clear':
            twist.linear.x = 0.2
        self.pub.publish(twist)

def main(args=None):
    rclpy.init(args=args)
    node = Navigator()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
