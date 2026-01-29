#!/usr/bin/env python3

import json
import time
import dataclasses
import argparse
from typing import Optional

import rclpy
from rclpy.node import Node

from booster_msgs.msg import RpcReqMsg 
from booster_interface.msg import Odometer
from futbol_msgs.msg import CalculatedWalkVeloAcc, FloatWalkCommand

ODOM_UNIT = 0.001 # mm -> m

@dataclasses.dataclass
class RobotVeloAcc:
    x_vel: float
    y_vel: float
    th_vel: float
    x_acc: float
    y_acc: float 
    th_acc: float

class CalcNode(Node):
    def __init__(self, sim_robot_id=str):
        super().__init__('walk_data_calculator')
        if sim_robot_id != '':
            sim_str = '_' + sim_robot_id
            print(f"add {sim_str}")
        else:
            sim_str = ''
        self.sub_command = self.create_subscription(
            RpcReqMsg,  # トピック型
            '/LocoApiTopicReq' + sim_str,  # トピック名
            self.command_callback,
            10)
        self.sub_odom = self.create_subscription(
            Odometer,
            '/odometer_state' + sim_str,
            self.odom_callback,
            10)
        self.pub_com = self.create_publisher(
                            FloatWalkCommand,
                            "/float_walk_command",
                            5
                            )
        self.pub_vel = self.create_publisher(
                            CalculatedWalkVeloAcc,
                            "/calc_vel_acc_from_odom",
                            5
                            )
        self.last_odom = RobotVeloAcc(
            x_vel=0.0,
            y_vel=0.0,
            th_vel=0.0,
            x_acc=0.0,
            y_acc=0.0,
            th_acc=0.0
        )
        self.last_odom_time = self.time_func()


    def time_func(self) -> float:
        return time.clock_gettime(time.CLOCK_MONOTONIC)

    def odom_callback(self, msg):
        now = self.time_func()
        dt = now - self.last_odom_time
        self.last_odom_time = now
        x_v = (msg.x) * ODOM_UNIT / dt
        y_v = (msg.y) * ODOM_UNIT / dt
        th_v = (msg.theta) / dt
        velo_acc = RobotVeloAcc(
            x_vel=x_v,
            y_vel=y_v,
            th_vel=th_v,
            x_acc=((x_v - self.last_odom.x_vel) / dt) ,
            y_acc=((y_v - self.last_odom.y_vel) / dt) ,
            th_acc=((th_v - self.last_odom.th_vel) / dt)
        )
        self.last_odom = velo_acc
        velacc_msg = CalculatedWalkVeloAcc()
        velacc_msg.x_vel = velo_acc.x_vel
        velacc_msg.y_vel = velo_acc.y_vel
        velacc_msg.theta_vel = velo_acc.th_vel
        velacc_msg.x_acc = velo_acc.x_acc
        velacc_msg.y_acc = velo_acc.y_acc
        velacc_msg.theta_acc = velo_acc.th_acc
        self.pub_vel.publish(velacc_msg)



    def command_callback(self,msg):
        if "2001" in msg.header:  # 歩行コマンドだけを受け取って計算
            json_msg = json.loads(msg.body)
            pub_cmd = FloatWalkCommand()
            pub_cmd.x_vel=json_msg["vx"]
            pub_cmd.y_vel=json_msg["vy"]
            pub_cmd.theta_vel=json_msg["vyaw"]
            self.pub_com.publish(pub_cmd)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--sim-robot-id",default="",type=str,help="if you want to use this node on sim, you must specify sim robot id")
    cli_args = parser.parse_args()
    print(f" args = {cli_args.sim_robot_id}")

    rclpy.init(args=None)
    node = CalcNode(sim_robot_id=cli_args.sim_robot_id)
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()