#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from std_msgs.msg import String
from booster_msgs.msg import RpcReqMsg


class MinimalPublisher(Node):
    def __init__(self):
        super().__init__('loco_pub')
        
        # Publisherの作成
        # トピック名: 'topic'
        # メッセージ型: String
        # キューサイズ: 10
        self.publisher_ = self.create_publisher(RpcReqMsg, '/LocoApiTopicReq', 10)

        # タイマーの設定（0.5秒ごとに実行）
        timer_period = 10.0  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        

    def timer_callback(self):
        # メッセージの作成と送信
        msg = RpcReqMsg()
        msg.uuid = "aaaabbbb"
        msg.header = "{\"api_id\": 2001}"
        msg.body = "{\"vx\": 0.2,\"vy\": -0.0,\"vyaw\": 0.0}"
        self.publisher_.publish(msg)

        # ログ出力
        self.get_logger().info(f'Publishing: "{msg.body}"')
        
        # カウンターをインクリメント


def main(args=None):
    # ROS2の初期化
    rclpy.init(args=args)
    
    # ノードのインスタンスを作成
    minimal_publisher = MinimalPublisher()
    
    # ノードを実行（Ctrl+Cまで継続）
    try:
        rclpy.spin(minimal_publisher)
    except KeyboardInterrupt:
        pass
    finally:
        # ノードの破棄
        minimal_publisher.destroy_node()
        # ROS2のシャットダウン
        rclpy.shutdown()


if __name__ == '__main__':
    main()
