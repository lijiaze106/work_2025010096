#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import rospy
from beginner_tutorials.srv import AddTwoInts, AddTwoIntsResponse


# 定义服务回调函数
def handle_add_two_ints(req):
    # 计算两个整数的和
    result = req.a + req.b

    # 在终端输出计算过程
    rospy.loginfo("Returning [%d + %d = %d]" % (req.a, req.b, result))

    # 将计算结果返回给客户端
    return AddTwoIntsResponse(sum=result)


# 定义服务端
def add_two_ints_server():
    # 初始化 ROS 节点
    rospy.init_node('add_two_ints_server')

    # 注册服务
    service = rospy.Service(
        '/add_two_ints',
        AddTwoInts,
        handle_add_two_ints
    )

    rospy.loginfo("Ready to add two integers.")

    # 保持服务端运行
    rospy.spin()


if __name__ == '__main__':
    add_two_ints_server()