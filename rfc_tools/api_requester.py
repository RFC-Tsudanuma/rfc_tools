#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from booster_msgs.msg import RpcReqMsg
import uuid
import json
import time

VELOCITY_API_ID = 2001
CHANGEMODE_API_ID = 2000

from enum import Enum

class RobotMode(Enum):
    kUnknown = -1
    kDamping = 0
    kPrepare = 1
    kWalking = 2
    kCustom = 3

class ChangeModeParam:
    def __init__(self, mode: RobotMode):
        self.mode = mode

    def to_json(self):
        return {
            "mode": self.mode.value
        }

    def to_json_str(self):
        return json.dumps(self.to_json())

class ApiRequestPublisher(Node):
    def __init__(self):
        super().__init__('api_request_publisher')
        self.publisher_ = self.create_publisher(RpcReqMsg, '/LocoApiTopicReq', 10)

    def send_request(self):
        # メッセージの作成と送信
        param = ChangeModeParam(RobotMode.kCustom)
        self.publish_msg(CHANGEMODE_API_ID, param.to_json_str())

    def publish_msg(self,api_id:int,body_param:str):
        # メッセージの作成と送信
        msg = RpcReqMsg()
        msg.uuid = str(uuid.uuid4())
        msg.header = f"{{\"api_id\": {api_id}}}"
        msg.body = body_param
        self.publisher_.publish(msg)

        # ログ出力
        self.get_logger().info(f'Publishing: "{msg}"')


def main(args=None):
    # ROS2の初期化
    rclpy.init(None)
    
    # ノードのインスタンスを作成
    minimal_publisher = ApiRequestPublisher()
    
    time.sleep(0.5)
    minimal_publisher.send_request()
    # ノードの破棄
    minimal_publisher.destroy_node()
    # ROS2のシャットダウン
    rclpy.shutdown()


if __name__ == '__main__':
    main()
