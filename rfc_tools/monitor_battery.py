#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from booster_interface.msg import RawBytesMsg 
import struct

class MinimalSubscriber(Node):
    def __init__(self):
        super().__init__('battery_sub')
        self.subscription = self.create_subscription(
            RawBytesMsg,  # トピック型
            '/BatterySocTopic',  # トピック名
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        char8_array = msg.msg
        float_value = struct.unpack('<f', bytes(char8_array))[0]
        self.get_logger().info(f'Battery remain: {float_value}%')

def main(args=None):
    rclpy.init(args=args)
    node = MinimalSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()