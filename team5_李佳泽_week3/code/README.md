# Week3 ROS 实验代码说明

本项目包含 ROS Service、TF 坐标变换、RViz 可视化和 Gazebo 机器人仿真四个任务。

## Task1：ROS Service

代码位置：
catkin_ws/src/beginner_tutorials/

主要文件：
- scripts/add_two_ints_server.py：加法服务端
- scripts/add_two_ints_client.py：加法客户端
- srv/AddTwoInts.srv：自定义服务消息类型

## Task2：TF 坐标变换

代码位置：
catkin_ws/src/beginner_tutorials/

主要文件：
- scripts/pose_to_tf.py：动态 TF 发布
- launch/sensor_tf.launch：传感器坐标系启动文件

## Task3：RViz 坐标系可视化

代码位置：
task3_rviz/config/

主要文件：
- 01_odom.rviz：odom 坐标系配置
- 02_base_link.rviz：base_link 坐标系配置
- task3_rviz.rviz：RViz 配置文件

## Task4：Gazebo 四轮机器人仿真

代码位置：
catkin_ws/src/beginner_tutorials/

主要文件：
- urdf/four_wheel_robot.urdf：四轮机器人模型
- worlds/week3.world：Gazebo 仿真世界
- launch/four_wheel_robot.launch：机器人仿真启动文件
- bags/task4_motion.bag：机器人运动录制数据

## ROS 工作空间

工作空间位置：
catkin_ws/

编译命令：

    cd catkin_ws
    source /opt/ros/noetic/setup.bash
    catkin_make
    source devel/setup.bash

## 实验截图

截图统一保存在项目根目录的 imgs 文件夹中。

## 实验报告

实验报告保存在项目根目录的 doc 文件夹中。
