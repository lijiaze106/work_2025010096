# Week3 ROS 综合实验报告

| 项目 | 内容 |
|---|---|
| 团队 | Team5 |
| 成员 | 李佳泽 |
| 学号 | 2025010096 |
| 实验主题 | ROS 综合实验——Service、TF 坐标变换、RViz 可视化与 Gazebo 四轮机器人仿真 |

---

# 一、实验目的

本次实验主要围绕 ROS（Robot Operating System）机器人操作系统展开，通过实际编写程序、配置 ROS 节点、建立坐标变换关系以及搭建 Gazebo 仿真环境，掌握 ROS 的基本使用方法。

具体实验目的如下：

1. 掌握 ROS Service 通信机制，能够自定义服务消息，并实现服务端与客户端之间的数据交互。
2. 掌握 TF 坐标变换机制，理解静态坐标变换和动态坐标变换的区别。
3. 掌握 RViz 可视化工具的使用方法，能够配置 Fixed Frame、TF、Grid 和 Odometry 等显示组件。
4. 掌握 URDF 机器人模型描述方法，能够建立包含底盘和四个车轮的机器人模型。
5. 掌握 Gazebo 仿真环境的搭建方法，实现四轮机器人的加载、运动控制和里程计数据获取。
6. 掌握 rosbag 数据录制与回放方法，实现机器人运动过程数据的保存和历史轨迹可视化。

# 二、实验环境

本次实验使用 Ubuntu 系统搭建 ROS 开发环境。

| 项目 | 环境 |
|---|---|
| 操作系统 | Ubuntu |
| ROS 版本 | ROS Noetic |
| Gazebo 版本 | Gazebo Classic 11.15.1 |
| RViz 版本 | RViz 1.14.26 |
| 开发工具 | Visual Studio Code |
| 编程语言 | Python |
| 机器人描述格式 | URDF |
| 仿真工具 | Gazebo |

# 三、任务一：ROS Service 服务通信

## 3.1 实验内容

本任务主要学习 ROS 中的 Service 通信机制。

ROS Service 采用请求（Request）和响应（Response）的通信方式。客户端向服务端发送请求，服务端接收请求并进行处理，最后将处理结果返回客户端。

与 Topic 通信不同，Service 更适合需要明确请求和响应的场景。

本次实验通过自定义 AddTwoInts 服务，实现两个整数的加法计算。

## 3.2 自定义服务消息

在 beginner_tutorials 功能包中创建 srv 文件夹，并建立：

`AddTwoInts.srv`

该文件用于定义服务请求和响应的数据结构。

通过自定义服务类型，可以明确客户端发送的数据以及服务端返回的结果。

#### 实验截图

![Service消息定义](../imgs/task1_service/01_service_definition.png)

## 3.3 服务端程序

服务端程序主要负责：

1. 初始化 ROS 节点。
2. 注册 AddTwoInts 服务。
3. 接收客户端发送的两个整数。
4. 执行加法运算。
5. 将计算结果返回客户端。

服务端启动后会持续等待客户端请求。

#### 实验截图

![Service服务端代码](../imgs/task1_service/02_server_code.png)

## 3.4 客户端程序

客户端程序负责向服务端发送请求，并接收服务端返回的计算结果。

实验中通过 ROS Service 接口完成客户端与服务端之间的数据交互。

#### 实验截图

![Service客户端运行结果](../imgs/task1_service/03_client_result.png)

## 3.5 实验结果

通过本次实验，成功建立了 ROS Service 服务端与客户端之间的通信关系，实现了自定义服务消息的调用。

掌握了 Service 的基本工作流程，包括服务定义、服务注册、请求发送和响应返回。

---

# 四、任务二：TF 坐标变换

## 4.1 实验内容

本任务主要学习 ROS 中的 TF 坐标变换机制。

机器人系统通常包含多个坐标系，例如：

- odom：里程计坐标系。
- base_link：机器人本体坐标系。
- camera_link：摄像头坐标系。
- camera_optical_frame：摄像头光学坐标系。
- imu_link：惯性测量单元坐标系。
- laser：激光雷达坐标系。

不同传感器和机器人部件具有各自的坐标系，需要通过 TF 建立坐标之间的转换关系。

## 4.2 动态 TF 坐标变换

动态 TF 用于描述随时间变化的坐标关系。

本次实验通过编写 `pose_to_tf.py` 程序发布动态 TF 信息。

程序通过 ROS 消息获取位姿信息，并将其转换为 TF 坐标变换关系。

#### 实验截图

![动态TF发布程序](../imgs/task2_tf/01_pose_to_tf.png)

![动态TF运行结果](../imgs/task2_tf/02_dynamic_tf.png)

## 4.3 TF 坐标树

通过 TF 工具查看各坐标系之间的连接关系。

使用 TF Tree 可以直观观察机器人各个坐标系之间的父子关系。

实验中通过坐标树检查不同坐标系之间的连接情况，验证坐标变换关系是否正确。

#### 实验截图

![TF坐标树](../imgs/task2_tf/03_tf_tree.png)

## 4.4 摄像头坐标变换

本次实验还对摄像头相关坐标系进行了观察。

通过 TF 查询工具获取坐标变换信息，检查 camera_link 与 camera_optical_frame 等坐标系之间的转换关系。

例如，使用：

```bash
rosrun tf tf_echo odom camera_optical_frame
```

可以查询 odom 与 camera_optical_frame 之间的平移和旋转关系。

实验分别观察了摄像头坐标变换前后的情况。

#### 实验截图

![摄像头坐标变换前](../imgs/task2_tf/04_camera_before.png)

![摄像头坐标变换后](../imgs/task2_tf/05_camera_after.png)

## 4.5 静态 TF 坐标变换

静态 TF 用于描述固定不变的坐标关系。

例如，机器人底盘与某个传感器之间的安装位置和姿态通常不会随时间改变，因此可以使用静态 TF 发布。

#### 实验截图

![静态TF运行结果](../imgs/task2_tf/06_static_tf.png)

## 4.6 实验结果

通过本次实验，掌握了动态 TF 和静态 TF 的基本使用方法，能够使用 TF 工具查询不同坐标系之间的平移和旋转关系。

同时，通过 TF Tree 观察机器人坐标系之间的连接关系，加深了对 ROS 坐标变换机制的理解。

---

# 五、任务三：RViz 可视化

## 5.1 实验内容

本任务主要使用 RViz 对 ROS 中的坐标系和机器人状态进行可视化。

RViz 是 ROS 中常用的三维可视化工具，可以显示机器人模型、坐标系、激光雷达数据、里程计信息等。

本次实验重点学习 Fixed Frame 的配置以及 TF 坐标系的显示。

## 5.2 Fixed Frame 设置为 odom

首先启动 RViz，在 Global Options 中将 Fixed Frame 设置为：

```text
odom
```

Fixed Frame 是 RViz 显示数据时所使用的参考坐标系。

当 Fixed Frame 设置为 odom 时，其他坐标系和数据需要转换到 odom 坐标系下才能正确显示。

通过 TF 显示组件观察机器人坐标系之间的关系。

#### 实验截图

![RViz Fixed Frame odom](../imgs/task3_rviz/01_fixed_frame_odom.png)

## 5.3 Fixed Frame 设置为 base_link

随后将 Fixed Frame 修改为：

```text
base_link
```

通过改变 Fixed Frame，观察 RViz 中各坐标系的显示变化。

理解不同参考坐标系对可视化结果的影响。

#### 实验截图

![RViz Fixed Frame base_link](../imgs/task3_rviz/02_fixed_frame_base_link.png)

## 5.4 实验结果

通过本次实验，掌握了 RViz 的基本配置方法，理解了 Fixed Frame 的作用。

能够通过 TF 显示组件观察机器人不同坐标系之间的空间关系，为后续机器人模型和运动状态的可视化奠定基础。

---

# 六、任务四：Gazebo 四轮机器人仿真

## 6.1 实验内容

本任务主要利用 Gazebo 搭建四轮机器人仿真环境。

Gazebo 是 ROS 常用的机器人三维仿真工具，可以模拟机器人在物理环境中的运动情况。

本次实验主要完成：

1. 创建 Gazebo 仿真世界。
2. 使用 URDF 描述四轮机器人模型。
3. 将机器人加载到 Gazebo。
4. 使用 `/cmd_vel` 控制机器人运动。
5. 获取 `/odom` 里程计数据。
6. 使用 rosbag 录制和回放机器人运动数据。

## 6.2 Gazebo 空世界

首先启动 Gazebo，创建空白仿真环境。

空世界主要用于提供机器人运行所需的地面和物理仿真环境。

通过观察 Gazebo 界面，确认仿真环境能够正常启动。

#### 实验截图

![Gazebo空世界](../imgs/task4_gazebo/01_empty_world.png)

## 6.3 四轮机器人模型建立

本次实验使用 URDF 描述四轮机器人。

机器人主要由以下部分组成：

- base_link：机器人底盘。
- front_left_wheel：左前轮。
- front_right_wheel：右前轮。
- rear_left_wheel：左后轮。
- rear_right_wheel：右后轮。

机器人底盘使用 Box 几何形状描述，车轮使用 Cylinder 几何形状描述。

同时，通过 Joint 建立底盘与四个车轮之间的连接关系。

四个车轮采用 continuous 类型关节，使车轮能够连续旋转。

在模型中还设置了质量、惯性矩阵、碰撞几何体等物理属性。

#### 实验截图

![Gazebo四轮机器人模型](../imgs/task4_gazebo/02_gazebo_robot.png)

![URDF机器人结构与四轮关节](../imgs/task4_gazebo/05_robot_structure.png)

## 6.4 Gazebo 四轮驱动插件

为了实现机器人运动控制，本次实验在 URDF 文件中配置了：

```text
libgazebo_ros_skid_steer_drive.so
```

该插件用于实现四轮差速驱动控制。

主要配置包括：

- 左前轮关节。
- 右前轮关节。
- 左后轮关节。
- 右后轮关节。
- wheelSeparation：0.34。
- wheelDiameter：0.12。
- updateRate：50 Hz。
- robotBaseFrame：base_link。

通过配置插件，实现机器人与 ROS 之间的运动控制和里程计数据交互。

## 6.5 机器人运动控制

通过 ROS 键盘控制程序发布速度指令。

机器人主要通过 `/cmd_vel` 话题接收运动控制信息。

其中：

- 线速度用于控制机器人前进和后退。
- 角速度用于控制机器人转向。

通过键盘控制机器人在 Gazebo 中运动，观察机器人运动情况。

#### 实验截图

![机器人控制过程](../imgs/task4_gazebo/02_extra_robot_control.png)

![cmd_vel速度指令](../imgs/task4_gazebo/03_cmd_vel.png)

## 6.6 里程计数据获取

机器人运动过程中，Gazebo 插件会向 `/odom` 话题发布里程计数据。

里程计数据主要包括：

- 机器人位置。
- 机器人姿态。
- 线速度。
- 角速度。

通过以下命令查看 ROS 话题：

```bash
rostopic list
```

通过：

```bash
rostopic echo /odom
```

查看里程计消息。

实验成功获取机器人运动过程中的里程计信息。

#### 实验截图

![Odometry里程计数据](../imgs/task4_gazebo/04_odom.png)

## 6.7 rosbag 数据录制

为了保存机器人运动过程中的数据，本次实验使用 rosbag 工具进行数据录制。

主要记录以下话题：

- `/cmd_vel`
- `/odom`
- `/tf`

通过 rosbag 记录机器人运动指令、里程计信息以及 TF 坐标变换数据。

录制完成后，使用：

```bash
rosbag info task4_motion.bag
```

查看 Bag 文件信息。

本次实验录制的数据如下：

| 项目 | 结果 |
|---|---|
| Bag 文件 | task4_motion.bag |
| 文件版本 | 2.0 |
| 录制时长 | 16.4 秒 |
| 文件大小 | 757.2 KB |
| 消息总数 | 1650 |
| `/cmd_vel` | 8 条 |
| `/odom` | 821 条 |
| `/tf` | 821 条 |

#### 实验截图

![rosbag录制信息](../imgs/task4_gazebo/06_rosbag_info.png)

## 6.8 RViz 历史轨迹回放

在完成 rosbag 数据录制后，通过 rosbag play 命令回放历史数据。

回放过程中，RViz 订阅 `/odom` 话题，并通过 TF 坐标变换显示机器人历史运动轨迹。

通过观察 RViz 中的轨迹变化，可以直观了解机器人之前的运动过程。

#### 实验截图

![RViz历史轨迹回放](../imgs/task4_gazebo/07_rviz_playback.png)

## 6.9 实验结果

通过本次实验，成功建立了 Gazebo 四轮机器人仿真环境，实现了机器人模型加载、运动控制和里程计数据获取。

同时，利用 rosbag 对机器人运动数据进行了录制和回放，完成了机器人历史运动轨迹的可视化。

---

# 七、实验总结

通过本次 Week3 ROS 综合实验，进一步熟悉了 ROS 的基本通信机制、坐标变换机制以及机器人仿真环境的搭建方法。

在任务一中，通过自定义 AddTwoInts 服务，实现了 ROS Service 服务端和客户端之间的数据交互，掌握了请求与响应的通信流程。

在任务二中，通过动态 TF 和静态 TF 的发布，理解了机器人不同坐标系之间的转换关系，并使用 TF 工具查看坐标树及坐标变换数据。

在任务三中，通过 RViz 设置 Fixed Frame，观察不同参考坐标系下的可视化效果，加深了对 ROS 坐标系和可视化机制的理解。

在任务四中，通过 URDF 建立四轮机器人模型，使用 Gazebo 插件实现机器人运动控制，并成功获取 `/odom` 里程计数据。最后通过 rosbag 完成数据录制和历史轨迹回放。

本次实验将 ROS 通信、TF 坐标变换、RViz 可视化和 Gazebo 仿真结合起来，使我对 ROS 机器人开发流程有了更加系统的认识，也为后续更复杂的机器人控制和导航实验打下了基础。

---

# 八、实验文件说明

本次实验文件按照功能进行分类整理，主要包含代码、实验文档和实验截图三个部分。

- `code/`：存放 ROS 工作空间、RViz 配置文件以及 Gazebo 仿真相关文件。
- `doc/`：存放实验报告初稿和终稿。
- `imgs/`：存放四个任务对应的实验截图。

实验截图按照任务分类，便于查阅和核对实验过程。