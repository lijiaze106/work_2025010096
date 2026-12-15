#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import sys
import rospy
from beginner_tutorials.srv import AddTwoInts


# 定义客户端函数
def add_two_ints_client(x, y):

    # 等待服务端启动
    rospy.wait_for_service('/add_two_ints')

    try:
        # 创建服务代理
        add_two_ints = rospy.ServiceProxy(
            '/add_two_ints',
            AddTwoInts
        )

        # 发送请求并接收响应
        response = add_two_ints(x, y)

        return response.sum

    except rospy.ServiceException as e:
        rospy.logerr("Service call failed: %s" % e)
        return None


if __name__ == '__main__':

    # 检查命令行参数
    if len(sys.argv) != 3:
        print("Usage: add_two_ints_client.py X Y")
        sys.exit(1)

    try:
        x = int(sys.argv[1])
        y = int(sys.argv[2])
    except ValueError:
        print("Please enter two integers.")
        sys.exit(1)

    # 初始化 ROS 节点
    rospy.init_node('add_two_ints_client', anonymous=True)

    print("Requesting %d + %d" % (x, y))

    # 调用服务并获取结果
    result = add_two_ints_client(x, y)

    if result is not None:
        print("%d + %d = %d" % (x, y, result))