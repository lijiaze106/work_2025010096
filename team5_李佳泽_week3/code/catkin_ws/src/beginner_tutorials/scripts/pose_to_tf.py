#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import rospy
import tf
from turtlesim.msg import Pose


class TurtlePoseToTF:

    def __init__(self):
        # 记录第一帧的位置
        self.x0 = None
        self.y0 = None

        # 创建 TF 广播器
        self.br = tf.TransformBroadcaster()

        # 订阅乌龟位姿
        rospy.Subscriber(
            "/turtle1/pose",
            Pose,
            self.pose_callback
        )

        rospy.loginfo("Turtle pose to TF node started.")

    def pose_callback(self, msg):

        # 获取第一帧作为平移原点
        if self.x0 is None:
            self.x0 = msg.x
            self.y0 = msg.y

            rospy.loginfo(
                "Initial position: x=%.3f, y=%.3f",
                self.x0, self.y0
            )

        # 计算相对初始位置的平移
        x = msg.x - self.x0
        y = msg.y - self.y0
        z = 0.0

        # 将偏航角转换为四元数
        quaternion = tf.transformations.quaternion_from_euler(
            0.0, 0.0, msg.theta
        )

        # 发布动态 TF：odom -> base_link
        self.br.sendTransform(
            (x, y, z),
            quaternion,
            rospy.Time.now(),
            "base_link",
            "odom"
        )


if __name__ == "__main__":

    rospy.init_node("pose_to_tf")

    node = TurtlePoseToTF()

    rospy.spin()