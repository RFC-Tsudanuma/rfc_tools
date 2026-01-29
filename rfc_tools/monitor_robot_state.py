#!/usr/bin/env python3
import rclpy
from rclpy.node import Node

from booster_interface.msg import RawBytesMsg 

class MinimalSubscriber(Node):
    def __init__(self):
        super().__init__('minimal_subscriber')
        self.subscription = self.create_subscription(
            RawBytesMsg,  # トピック型
            'robot_state',  # トピック名
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        char8_array = msg.msg
        null_index = char8_array.index(0) if 0 in char8_array else len(char8_array)
        decoded_string = bytes(char8_array[:null_index]).decode('utf-8')
        self.get_logger().info('Received: "%s"' % decoded_string)

def main(args=None):
    rclpy.init(args=args)
    node = MinimalSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()