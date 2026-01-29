#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from rclpy.executors import MultiThreadedExecutor
import argparse

from vision_interface.msg import Detections, DetectedObject 

class OBJECT_LABEL:
    BALL = "Ball"
    OPPONENT = "Opponent"
    PERSON = "Person"
    GOALPOST = "Goalpost"

class FilterSubscriber(Node):
    def __init__(self,args):
        super().__init__('detection_filter_node')
        sim_target_id = args.sim_target_id
        # フィルタリング対象の設定
        if args.filter_target == 'ball':
            self.filter_target = OBJECT_LABEL.BALL
        elif args.filter_target == 'ally':
            self.filter_target = OBJECT_LABEL.PERSON
        elif args.filter_target == 'opponent':
            self.filter_target = OBJECT_LABEL.OPPONENT
        elif args.filter_target == 'goalpost':
            self.filter_target = OBJECT_LABEL.GOALPOST

        if sim_target_id != "":
            sim_target_id = f"_{sim_target_id}"
        self.obs_subscription = self.create_subscription(
            Detections,
            f"/booster_vision/detection{sim_target_id}",
            self.detection_callback,
            10)
        self.true_state_subscription = self.create_subscription(
            Detections,
            f'/true_state/booster_vision/detection{sim_target_id}',
            self.true_detection_callback,
            10)

        if self.filter_target == OBJECT_LABEL.BALL:
            self.obs_publisher = self.create_publisher(DetectedObject, args.pub_topic, 10)
            self.true_obs_publisher = self.create_publisher(DetectedObject, args.pub_true_topic, 10)
        else:
            self.obs_publisher = self.create_publisher(Detections, args.pub_topic, 10)
            self.true_obs_publisher = self.create_publisher(Detections, args.pub_true_topic, 10)
        self.get_logger().info(f"[detected_object_filter] Subscribed to: /booster_vision/detection{sim_target_id}")
        self.get_logger().info(f"[detected_object_filter] Subscribed to: /true_state/booster_vision/detection{sim_target_id}")
        self.get_logger().info(f"[detected_object_filter] Publishing to: {args.pub_topic}")
        self.get_logger().info(f"[detected_object_filter] Publishing to: {args.pub_true_topic}")
        self.get_logger().info(f"[detected_object_filter] Filter target: {self.filter_target}")

    def detection_callback(self, msg):
        if self.filter_target == OBJECT_LABEL.BALL:
            for detected_obj in msg.detected_objects:
                if detected_obj.label in [self.filter_target]:
                    pub_msg = detected_obj
                    self.obs_publisher.publish(pub_msg)
                    break
        else:
            pub_msg = Detections()
            for detected_obj in msg.detected_objects:
                if detected_obj.label in [self.filter_target]:
                    pub_msg.detected_objects.append(detected_obj)
            self.true_obs_publisher.publish(pub_msg)

    def true_detection_callback(self,msg):
        if self.filter_target == OBJECT_LABEL.BALL:
            for detected_obj in msg.detected_objects:
                if detected_obj.label in [self.filter_target]:
                    pub_msg = detected_obj
                    self.true_obs_publisher.publish(pub_msg)
                    break
        else:
            pub_msg = Detections()
            for detected_obj in msg.detected_objects:
                if detected_obj.label in [self.filter_target]:
                    pub_msg.detected_objects.append(detected_obj)
            self.true_obs_publisher.publish(pub_msg)

def main():
    parser = argparse.ArgumentParser(description='Collect object detection data from ROS2 topic.')
    parser.add_argument('filter_target',type=str,choices=['ball','ally','opponent','goalpost'],default='ball')
    parser.add_argument('--sim_target_id',type=str,default="")
    parser.add_argument('--pub_topic',type=str,default='/filtered_detection')
    parser.add_argument('--pub_true_topic',type=str,default='/filtered_true_detection')
    args = parser.parse_args()
    rclpy.init(args=None)
    node = FilterSubscriber(args)

    executor = MultiThreadedExecutor()
    executor.add_node(node)

    try:
        executor.spin()
    finally:
        executor.shutdown()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()