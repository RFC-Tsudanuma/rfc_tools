#!/usr/bin/env python3

import rclpy
from rclpy.node import Node

from booster_msgs.msg import RpcRespMsg 
import struct

class MinimalSubscriber(Node):
    def __init__(self):
        super().__init__('battery_sub')
        self.subscription = self.create_subscription(
            RpcRespMsg,  # トピック型
            '/LocoApiTopicResp',  # トピック名
            self.listener_callback,
            10)
        self.subscription  # prevent unused variable warning

    def listener_callback(self, msg):
        uuid = msg.uuid
        header = msg.header
        body = msg.body
        self.get_logger().info("Receive LocoApiTopicResp")
        self.get_logger().info(f'uuid: {uuid}')
        self.get_logger().info(f'header: {header}')
        self.get_logger().info(f'body: {body}')

def main(args=None):
    rclpy.init(args=args)
    node = MinimalSubscriber()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()