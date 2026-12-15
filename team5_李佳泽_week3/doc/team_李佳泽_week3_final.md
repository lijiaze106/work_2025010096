# Week3 ROS 综合实验报告

**项目仓库：** [https://github.com/lijiaze106/work_2025010096](https://github.com/lijiaze106/work_2025010096)

**团队：** Team5  
**成员：** 李佳泽  
**实验平台：** Ubuntu 20.04 + ROS Noetic  
**实验内容：** ROS Service、TF 坐标变换、RViz 可视化、Gazebo 四轮机器人仿真及 rosbag 数据录制与回放

---

# 一、实验目的

本次实验围绕 ROS（Robot Operating System）机器人操作系统展开，通过 ROS Service 通信、TF 坐标变换、RViz 可视化以及 Gazebo 四轮机器人仿真，掌握 ROS 基本开发、调试与仿真方法。

具体实验目标如下：

1. 掌握 ROS Service 通信机制，能够自定义 `.srv` 服务接口，使用 Python 编写服务端和客户端，实现请求与响应。
2. 掌握三维 TF 坐标变换机制，理解父子坐标系关系，能够发布动态 TF 和静态 TF，并使用相关工具查询坐标变换。
3. 掌握 RViz 的基本使用方法，通过设置不同的 Fixed Frame，观察机器人本体和相机坐标系之间的空间关系。
4. 掌握 URDF 机器人模型描述方法，能够定义机器人底盘、车轮、关节及相应的物理属性。
5. 掌握 Gazebo 仿真环境的搭建方法，能够加载四轮机器人模型，通过键盘控制机器人运动，并获取里程计数据。
6. 掌握 rosbag 数据录制与回放方法，能够保存机器人运动过程中的相关话题，并在关闭 Gazebo 后通过 RViz 回放历史运动轨迹。

# 二、实验环境与工程结构

## 2.1 实验环境

本次实验在 Ubuntu 系统下完成，使用 ROS Noetic 作为机器人开发框架。

| 项目 | 配置 |
|---|---|
| 操作系统 | Ubuntu 20.04 |
| ROS 版本 | ROS Noetic |
| Python 版本 | Python 3 |
| Gazebo 版本 | Gazebo Classic 11.15.1 |
| RViz 版本 | RViz 1.14.26 |
| 开发工具 | Visual Studio Code |
| 工作空间 | catkin_ws |
| 机器人描述格式 | URDF |
| 仿真工具 | Gazebo |
| 可视化工具 | RViz |

## 2.2 ROS 工作空间

本次实验使用 catkin 工作空间管理 ROS 功能包。

主要功能包为：

`beginner_tutorials`

其中包含 Service 服务定义、Python 节点、TF 发布程序、Launch 文件、URDF 机器人模型以及 Gazebo 世界文件。

主要文件如下：

| 文件或目录 | 功能 |
|---|---|
| scripts/ | 存放 Python 节点程序 |
| srv/ | 存放自定义 Service 服务定义 |
| launch/ | 存放 ROS 启动文件 |
| urdf/ | 存放机器人模型描述文件 |
| worlds/ | 存放 Gazebo 世界文件 |
| bags/ | 存放 rosbag 录制文件 |
| CMakeLists.txt | 配置功能包构建过程 |
| package.xml | 声明功能包依赖 |

工作空间通过以下命令加载：

```bash
source /opt/ros/noetic/setup.bash
source ~/桌面/26/team5_李佳泽_week3/code/catkin_ws/devel/setup.bash
```

通过以下命令检查 ROS 版本和功能包路径：

```bash
rosversion -d
rospack find beginner_tutorials
```

实验中确认 ROS 版本为 Noetic，功能包能够被 ROS 正常识别。

---

# 三、任务一：ROS Service 服务通信

## 3.1 实验目的与原理

本任务主要学习 ROS 中的 Service 通信机制。

ROS Service 是一种基于请求（Request）和响应（Response）的通信方式。

通信过程中，客户端负责发起请求，服务端负责接收请求、执行相应计算，并将处理结果返回客户端。

与 Topic 持续发布消息的通信方式不同，Service 更适合具有明确请求和响应关系的通信场景。

本次实验通过自定义 `AddTwoInts` 服务，实现两个整数的加法计算。

## 3.2 自定义服务消息

在 `beginner_tutorials` 功能包中创建 `srv` 目录，并建立：

`AddTwoInts.srv`

服务定义内容如下：

```text
int64 a
int64 b
---
int64 sum
```

其中：

- `a`：客户端发送的第一个整数。
- `b`：客户端发送的第二个整数。
- `sum`：服务端返回的计算结果。

其中 `---` 用于分隔请求和响应的数据结构。

请求部分包含两个 int64 类型的整数，响应部分包含一个 int64 类型的结果。

**图 3-1 AddTwoInts 服务消息定义**

![AddTwoInts服务定义](../imgs/task1_service/01_service_definition.png)

## 3.3 服务端程序

服务端程序文件：

`scripts/add_two_ints_server.py`

服务端主要完成以下工作：

1. 初始化 ROS 节点。
2. 注册 `/add_two_ints` 服务。
3. 等待客户端发送请求。
4. 获取请求中的两个整数。
5. 执行加法运算。
6. 将计算结果封装成响应并返回客户端。

服务端负责实际计算，客户端不直接执行加法运算。

服务端运行命令：

```bash
rosrun beginner_tutorials add_two_ints_server.py
```

服务端启动后保持运行，等待客户端调用服务。

**图 3-2 Service 服务端程序**

![Service服务端代码](../imgs/task1_service/02_server_code.png)

## 3.4 客户端程序

客户端程序文件：

`scripts/add_two_ints_client.py`

客户端主要完成以下工作：

1. 初始化 ROS 客户端节点。
2. 从命令行接收两个整数。
3. 等待 `/add_two_ints` 服务启动。
4. 向服务端发送请求。
5. 接收服务端返回的计算结果。
6. 输出计算结果。

客户端运行命令：

```bash
rosrun beginner_tutorials add_two_ints_client.py 2 3
```

也可以更换输入参数：

```bash
rosrun beginner_tutorials add_two_ints_client.py 10 20
```

## 3.5 实验结果与分析

本次实验完成了自定义 Service 服务的定义、服务端程序编写以及客户端程序编写。

实际测试结果如下：

| 客户端输入 | 服务端计算 | 返回结果 |
|---|---|---|
| 2、3 | 2+3 | 5 |
| 10、20 | 10+20 | 30 |

实验结果表明：

客户端能够成功发送请求，服务端能够正确接收两个整数并完成加法计算，最后将计算结果返回客户端。

通过本次实验，掌握了 ROS Service 的基本通信流程，理解了 `.srv` 文件、服务名称和服务类型之间的关系。

**图 3-3 Service 客户端运行结果**

![Service客户端运行结果](../imgs/task1_service/03_client_result.png)

---

# 四、任务二：构建车体与传感器的三维 TF 树

## 4.1 实验目的与原理

本任务主要学习 ROS 中的 TF 坐标变换机制。

机器人系统通常由多个部件和传感器组成，例如机器人底盘、激光雷达、IMU 和摄像头等。

每个部件都可以拥有独立的坐标系，不同坐标系之间需要通过 TF 建立空间关系。

TF 主要描述两个坐标系之间的平移和旋转关系。

其中：

- 动态 TF：描述随时间变化的坐标变换，例如机器人运动过程中 odom 与 base_link 之间的关系。
- 静态 TF：描述固定不变的坐标变换，例如传感器相对于机器人底盘的安装位置和方向。

本次实验以 `odom` 为根坐标系，构建车体和传感器之间的三维 TF 树。

## 4.2 TF 坐标树结构

本次实验要求建立以下坐标关系：

```text
odom
└── base_link
    ├── laser
    ├── imu_link
    └── camera_link
        └── camera_optical_frame
```

各坐标系的含义如下：

| 坐标系 | 含义 |
|---|---|
| odom | 里程计参考坐标系 |
| base_link | 机器人本体坐标系 |
| laser | 激光雷达坐标系 |
| imu_link | 惯性测量单元坐标系 |
| camera_link | 摄像头安装坐标系 |
| camera_optical_frame | 摄像头光学坐标系 |

其中，`base_link` 是车体坐标系，其他传感器坐标系通过静态变换与车体建立连接。

**图 4-1 TF 坐标树**

![TF坐标树](../imgs/task2_tf/03_tf_tree.png)

## 4.3 动态 TF 发布

本次实验通过编写：

`scripts/pose_to_tf.py`

实现动态 TF 发布。

程序订阅：

`/turtle1/pose`

获取 Turtlesim 中小乌龟的位姿信息。

通过将小乌龟的平面运动位姿转换为机器人本体的坐标变换，实现：

`odom → base_link`

动态坐标变换。

具体处理过程如下：

1. 订阅 `/turtle1/pose` 获取小乌龟的位姿。
2. 记录第一帧位姿中的 X、Y 坐标，作为平移参考原点。
3. 使用当前位置与初始位置之间的差值计算平移量。
4. 使用小乌龟的偏航角表示机器人绕 Z 轴的旋转。
5. 使用当前 ROS 时间戳发布 TransformStamped 消息。
6. 通过 TransformBroadcaster 持续发布动态 TF。

动态 TF 的平移主要反映机器人在平面内的位置变化，旋转主要反映机器人朝向的变化。

**图 4-2 Pose 转换为 TF 的程序**

![Pose to TF程序](../imgs/task2_tf/01_pose_to_tf.png)

**图 4-3 动态 TF 发布结果**

![动态TF运行结果](../imgs/task2_tf/02_dynamic_tf.png)

## 4.4 传感器静态 TF 发布

本次实验使用 `tf2_ros` 发布传感器相对于机器人底盘的静态坐标变换。

静态 TF 不随机器人运动而改变，主要用于描述传感器的固定安装关系。

根据本次实验的 TF 查询结果，各传感器的安装关系如下：

| 父坐标系 | 子坐标系 | X(m) | Y(m) | Z(m) | RPY(rad) |
|---|---|---:|---:|---:|---|
| base_link | laser | 0.20 | 0 | 0.15 | 0, 0, 0 |
| base_link | imu_link | 0 | 0 | 0.10 | 0, 0, 0 |
| base_link | camera_link | 0.20 | 0 | 0.30 | 0, 0, 0 |
| camera_link | camera_optical_frame | 0 | 0 | 0 | -1.571, 0, -1.571 |

其中：

### （1）laser 坐标系

激光雷达安装在机器人底盘前方，并具有一定的安装高度。

相对于 `base_link`：

- X 方向前移 0.20 m。
- Y 方向无偏移。
- Z 方向上移 0.15 m。
- 安装方向与车体坐标系一致。

### （2）imu_link 坐标系

IMU 安装在机器人底盘上方。

相对于 `base_link`：

- X 方向无偏移。
- Y 方向无偏移。
- Z 方向上移 0.10 m。
- 安装方向与车体坐标系一致。

### （3）camera_link 坐标系

摄像头安装在机器人底盘前方上部。

相对于 `base_link`：

- X 方向前移 0.20 m。
- Y 方向无偏移。
- Z 方向上移 0.30 m。
- 安装方向与车体坐标系一致。

### （4）camera_optical_frame 坐标系

摄像头光学坐标系与普通机器人坐标系采用不同的轴向定义。

按照 REP 103 的相机光学坐标系约定：

- X 轴：指向图像右侧。
- Y 轴：指向图像下方。
- Z 轴：指向摄像头前方，即光轴方向。

因此，需要通过旋转变换建立 `camera_link` 与 `camera_optical_frame` 之间的关系。

本次实验的旋转角为：

```text
Roll  = -1.571 rad
Pitch =  0 rad
Yaw   = -1.571 rad
```

即：

```text
Roll  = -90°
Pitch =   0°
Yaw   = -90°
```

**图 4-4 静态 TF 发布结果**

![静态TF运行结果](../imgs/task2_tf/06_static_tf.png)

## 4.5 TF 坐标变换查询

实验中使用 `tf_echo` 查询坐标系之间的变换关系。

例如：

```bash
rosrun tf tf_echo odom base_link
```

查询机器人本体相对于 odom 的位姿。

```bash
rosrun tf tf_echo odom camera_optical_frame
```

查询摄像头光学坐标系相对于 odom 的综合变换。

```bash
rosrun tf tf_echo base_link laser
```

查询激光雷达相对于机器人底盘的安装位置。

```bash
rosrun tf tf_echo base_link imu_link
```

查询 IMU 相对于机器人底盘的安装位置。

```bash
rosrun tf tf_echo base_link camera_link
```

查询摄像头安装坐标系相对于机器人底盘的位置。

```bash
rosrun tf tf_echo camera_link camera_optical_frame
```

查询摄像头光学坐标系相对于摄像头安装坐标系的旋转关系。

TF 查询结果主要包含：

- Translation：三维平移量。
- Quaternion：四元数旋转表示。
- RPY：滚转角、俯仰角和偏航角。

其中，四元数用于描述三维空间旋转，RPY 则更便于直观理解旋转方向。

**图 4-5 摄像头坐标变换前**

![摄像头坐标变换前](../imgs/task2_tf/04_camera_before.png)

**图 4-6 摄像头坐标变换后**

![摄像头坐标变换后](../imgs/task2_tf/05_camera_after.png)

## 4.6 TF Tree 检查

为了检查 TF 坐标树是否正确，使用：

```bash
rosrun tf2_tools view_frames.py
```

运行后通常生成 TF 树 PDF 文件：

`frames.pdf`

通过 TF Tree 检查：

1. `odom` 是否为根坐标系。
2. `base_link` 是否正确连接到 `odom`。
3. `laser`、`imu_link` 和 `camera_link` 是否正确连接到 `base_link`。
4. `camera_optical_frame` 是否正确连接到 `camera_link`。
5. 每个子坐标系是否只有一个父坐标系。
6. 各坐标系之间是否存在完整的变换路径。

本次实验生成的 TF 树符合预定的父子关系。

TF 坐标树已通过 [TF 坐标树截图](../imgs/task2_tf/03_tf_tree.png) 展示。

## 4.7 实验结果与分析

本次实验完成了动态 TF 和静态 TF 的发布，并通过 `tf_echo` 查询了不同坐标系之间的平移和旋转关系。

从坐标树结构可以看出：

`odom → base_link → camera_link → camera_optical_frame`

构成了从里程计坐标系到摄像头光学坐标系的完整变换路径。

当机器人运动时：

- `odom → base_link` 会随机器人位置和朝向变化。
- `base_link → laser` 保持不变。
- `base_link → imu_link` 保持不变。
- `base_link → camera_link` 保持不变。
- `camera_link → camera_optical_frame` 保持不变。

这说明机器人运动会改变传感器相对于全局参考坐标系的位姿，但不会改变传感器相对于机器人本体的固定安装关系。

通过本次实验，掌握了动态 TF 和静态 TF 的区别，以及多段坐标变换的查询方法。

---

# 五、任务三：使用 RViz 对比不同参考坐标系

## 5.1 实验目的与原理

本任务主要使用 RViz 对机器人本体和摄像头坐标系进行可视化观察。

RViz 是 ROS 中常用的三维可视化工具，可以显示 TF 坐标系、机器人模型、里程计数据和传感器信息。

其中，Fixed Frame 表示 RViz 显示数据时所使用的固定参考坐标系。

当 Fixed Frame 改变时，RViz 会根据 TF 变换关系，将数据转换到新的参考坐标系下进行显示。

本次实验分别使用：

- `odom`
- `base_link`

作为 Fixed Frame，观察机器人本体和摄像头坐标系之间的空间关系。

## 5.2 Fixed Frame 设置为 odom

首先启动 RViz：

```bash
rosrun rviz rviz
```

在 Global Options 中设置：

```text
Fixed Frame: odom
```

然后添加 TF 显示组件，并添加 Axes 显示组件。

将 Axes 的 Reference Frame 设置为：

```text
camera_link
```

通过移动或转动 Turtlesim 中的小乌龟，观察 `base_link` 和 `camera_link` 相对于 `odom` 的位置和姿态变化。

当机器人运动时，`base_link` 和 `camera_link` 都会随机器人运动而发生变化。

**图 5-1 RViz Fixed Frame 设置为 odom**

![RViz Fixed Frame odom](../imgs/task3_rviz/01_fixed_frame_odom.png)

## 5.3 Fixed Frame 设置为 base_link

保持任务二的 TF 树正常发布，将 RViz 中的 Fixed Frame 修改为：

```text
Fixed Frame: base_link
```

继续使用同一棵 TF 树观察机器人本体和摄像头坐标系。

此时：

- `base_link` 作为参考坐标系保持固定。
- `camera_link` 相对于 `base_link` 的安装位置保持不变。
- 机器人在全局坐标系中的运动不会改变摄像头相对于车体的固定安装关系。

**图 5-2 RViz Fixed Frame 设置为 base_link**

![RViz Fixed Frame base_link](../imgs/task3_rviz/02_fixed_frame_base_link.png)

## 5.4 两种参考坐标系的对比分析

两种 Fixed Frame 的区别如下：

| 对比项目 | Fixed Frame = odom | Fixed Frame = base_link |
|---|---|---|
| 参考坐标系 | 里程计坐标系 | 机器人本体坐标系 |
| base_link | 随机器人运动 | 作为参考系保持固定 |
| camera_link | 随机器人运动 | 保持固定安装位置 |
| 观察重点 | 机器人相对于里程计坐标系的运动 | 摄像头相对于机器人本体的安装关系 |

需要注意的是，更改 Fixed Frame 并不会改变实际的 TF 变换关系，只是改变了 RViz 观察数据时使用的参考坐标系。

摄像头相对于车体的安装关系始终保持一致，这是因为：

`base_link → camera_link`

属于静态 TF，其平移和旋转参数不会随机器人运动发生变化。

## 5.5 实验结果

本次实验成功使用 RViz 分别设置 `odom` 和 `base_link` 作为 Fixed Frame，并通过 TF 和 Axes 显示观察机器人及摄像头坐标系。

通过对比两种参考系，进一步理解了坐标系选择对三维可视化结果的影响，以及动态 TF 和静态 TF 在机器人系统中的作用。

---

# 六、任务四：Gazebo 四轮机器人仿真及 rosbag 数据回放

## 6.1 实验目的与原理

本任务主要使用 Gazebo 搭建四轮机器人仿真环境，实现机器人模型加载、键盘运动控制、里程计数据获取以及运动数据录制与回放。

实验主要包含以下内容：

1. 创建并保存 Gazebo 仿真世界。
2. 使用 URDF 描述四轮机器人模型。
3. 配置 Gazebo 四轮驱动插件。
4. 使用键盘发布速度控制指令。
5. 获取 `/odom` 里程计数据。
6. 使用 rosbag 录制机器人运动过程。
7. 关闭 Gazebo，在 RViz 中回放历史运动轨迹。

## 6.2 Gazebo 世界创建与加载

首先启动 Gazebo Classic，建立空白仿真世界。

本次实验将世界文件保存为：

`week3.world`

文件存放位置：

`worlds/week3.world`

世界文件主要包含：

- 地面模型。
- 光照设置。
- 仿真环境参数。
- 物理仿真相关配置。

在启动 Gazebo 时，通过 `world_name` 参数加载保存的世界文件。

使用以下命令检查 XML 文件格式：

```bash
python3 -c "import xml.etree.ElementTree as ET; ET.parse('week3.world'); print('XML格式正确')"
```

检查结果为：

```text
XML格式正确
```

说明世界文件能够通过 XML 解析检查。

**图 6-1 Gazebo 空世界**

![Gazebo空世界](../imgs/task4_gazebo/01_empty_world.png)

## 6.3 四轮机器人 URDF 模型建立

本次实验使用 URDF 描述四轮机器人。

机器人主要由一个底盘和四个车轮组成。

主要 Link 如下：

| Link 名称 | 功能 |
|---|---|
| base_link | 机器人底盘 |
| front_left_wheel | 左前轮 |
| front_right_wheel | 右前轮 |
| rear_left_wheel | 左后轮 |
| rear_right_wheel | 右后轮 |

### 6.3.1 底盘模型

底盘使用 Box 几何体描述。

尺寸：

```text
0.42 m × 0.30 m × 0.10 m
```

质量：

```text
5.0 kg
```

同时设置了底盘的视觉模型、碰撞模型和惯性参数。

### 6.3.2 车轮模型

四个车轮均使用 Cylinder 几何体描述。

车轮参数如下：

| 参数 | 数值 |
|---|---|
| 半径 | 0.06 m |
| 长度 | 0.04 m |
| 质量 | 0.3 kg |

车轮与底盘之间通过 continuous 类型的 Joint 连接。

车轮关节分别为：

```text
front_left_wheel_joint
front_right_wheel_joint
rear_left_wheel_joint
rear_right_wheel_joint
```

车轮的位置通过 Joint 的 origin 参数设置，使四个车轮分别位于底盘的左前、右前、左后和右后位置。

其中：

```text
左前轮：x =  0.14，y =  0.17，z = -0.08
右前轮：x =  0.14，y = -0.17，z = -0.08
左后轮：x = -0.14，y =  0.17，z = -0.08
右后轮：x = -0.14，y = -0.17，z = -0.08
```

车轮旋转轴设置为：

```xml
<axis xyz="0 1 0"/>
```

**图 6-2 Gazebo 中加载的四轮机器人**

![Gazebo四轮机器人](../imgs/task4_gazebo/02_gazebo_robot.png)

**图 6-3 URDF 机器人结构及四轮关节**

![URDF机器人结构](../imgs/task4_gazebo/05_robot_structure.png)

## 6.4 Gazebo 四轮驱动插件配置

为了实现机器人运动控制，本次实验使用：

`libgazebo_ros_skid_steer_drive.so`

该插件用于实现四轮驱动控制。

在 URDF 文件中配置插件，并关联四个车轮关节。

主要参数如下：

| 参数 | 配置值 | 作用 |
|---|---|---|
| updateRate | 50.0 | 插件更新频率 |
| wheelSeparation | 0.34 | 左右车轮间距 |
| wheelDiameter | 0.12 | 车轮直径 |
| torque | 20 | 车轮驱动扭矩参数 |
| robotBaseFrame | base_link | 机器人本体坐标系 |
| commandTopic | cmd_vel | 速度控制话题 |
| odometryTopic | odom | 里程计话题 |
| odometryFrame | odom | 里程计参考坐标系 |
| broadcastTF | true | 开启 TF 发布 |

四个车轮关节分别配置为：

```xml
<leftFrontJoint>front_left_wheel_joint</leftFrontJoint>
<rightFrontJoint>front_right_wheel_joint</rightFrontJoint>
<leftRearJoint>rear_left_wheel_joint</leftRearJoint>
<rightRearJoint>rear_right_wheel_joint</rightRearJoint>
```

插件通过 `/cmd_vel` 接收机器人运动控制指令，通过 `/odom` 发布里程计信息，并发布 `odom → base_link` 动态 TF。

## 6.5 Gazebo Launch 文件

本次实验使用：

`four_wheel_robot.launch`

启动 Gazebo 世界并加载机器人模型。

主要执行过程如下：

1. 调用 Gazebo 的 `empty_world.launch`。
2. 通过 `world_name` 加载 `week3.world`。
3. 将 URDF 文件加载到 `robot_description` 参数。
4. 使用 `spawn_model` 将四轮机器人放入 Gazebo。
5. 启动 Gazebo ROS 仿真环境。

机器人初始位置设置为：

```text
x = 0
y = 0
z = 0.14
```

启动命令：

```bash
roslaunch beginner_tutorials four_wheel_robot.launch
```

通过 Launch 文件可以完成仿真世界和机器人模型的统一加载。

## 6.6 键盘控制机器人运动

机器人加载成功后，使用 `teleop_twist_keyboard` 键盘控制节点发布速度指令。

启动命令：

```bash
rosrun teleop_twist_keyboard teleop_twist_keyboard.py
```

键盘控制节点通过发布：

`geometry_msgs/Twist`

类型的消息，实现机器人的运动控制。

主要控制内容如下：

| 速度分量 | 作用 |
|---|---|
| linear.x | 控制机器人前进和后退 |
| angular.z | 控制机器人左转和右转 |

其中：

- `linear.x > 0`：机器人前进。
- `linear.x < 0`：机器人后退。
- `angular.z > 0`：机器人绕 Z 轴正方向旋转。
- `angular.z < 0`：机器人绕 Z 轴负方向旋转。

通过键盘输入控制机器人进行运动，并通过停止速度指令使机器人停车。

**图 6-4 四轮机器人键盘控制过程**

![机器人键盘控制](../imgs/task4_gazebo/02_extra_robot_control.png)

**图 6-5 cmd_vel 速度指令**

![cmd_vel速度指令](../imgs/task4_gazebo/03_cmd_vel.png)

## 6.7 ROS 话题与里程计数据获取

机器人运动过程中，Gazebo 插件会向 ROS 发布相关话题。

使用：

```bash
rostopic list
```

查看当前 ROS 系统中的话题。

本次实验重点检查以下话题：

| 话题 | 消息类型 | 作用 |
|---|---|---|
| /cmd_vel | geometry_msgs/Twist | 机器人速度控制指令 |
| /odom | nav_msgs/Odometry | 机器人里程计数据 |
| /tf | tf2_msgs/TFMessage | 动态坐标变换 |
| /clock | rosgraph_msgs/Clock | 仿真时间 |

通过：

```bash
rostopic echo /cmd_vel
```

查看机器人接收的速度控制指令。

通过：

```bash
rostopic echo /odom
```

查看机器人里程计数据。

里程计消息主要包含：

1. Header：消息时间戳和参考坐标系。
2. Child Frame ID：机器人本体坐标系。
3. Pose：机器人位置和姿态。
4. Twist：机器人线速度和角速度。
5. Covariance：位姿和速度估计的不确定性信息。

实验中成功获取 `/odom` 话题数据，说明 Gazebo 驱动插件能够正常发布机器人运动状态。

**图 6-6 Odometry 里程计数据**

![Odometry里程计数据](../imgs/task4_gazebo/04_odom.png)

## 6.8 rosbag 机器人运动数据录制

为了保存机器人运动过程中的数据，本次实验使用 rosbag 工具进行数据录制。

录制的话题包括：

```text
/cmd_vel
/odom
/tf
```

各话题保存的信息如下：

| 话题 | 保存内容 |
|---|---|
| /cmd_vel | 机器人运动控制指令 |
| /odom | 机器人位置、姿态及速度信息 |
| /tf | 机器人坐标系之间的动态变换信息 |

在录制过程中，通过键盘控制机器人运动，并将相关话题写入 Bag 文件。

录制命令：

```bash
rosbag record -O task4_motion.bag /cmd_vel /odom /tf
```

录制完成后，使用：

```bash
rosbag info task4_motion.bag
```

检查录制文件。

本次实验生成的文件为：

`task4_motion.bag`

### 6.8.1 rosbag 录制结果

根据实际 rosbag info 输出，录制结果如下：

| 项目 | 实际结果 |
|---|---|
| 文件名称 | task4_motion.bag |
| Bag 版本 | 2.0 |
| 录制时长 | 16.4 s |
| 文件大小 | 757.2 KB |
| 消息总数 | 1650 |
| /cmd_vel | 8 条 |
| /odom | 821 条 |
| /tf | 821 条 |

其中：

```text
8 + 821 + 821 = 1650
```

与 rosbag info 显示的总消息数量一致。

本次 Bag 文件实际包含三个话题：

- `/cmd_vel`
- `/odom`
- `/tf`

实际信息中未显示 `/tf_static`，因此本报告不将其列为已录制话题。本次录制结果以实际 rosbag info 输出为准。

**图 6-7 rosbag 录制信息**

![rosbag录制信息](../imgs/task4_gazebo/06_rosbag_info.png)

## 6.9 关闭 Gazebo 后使用 RViz 回放历史轨迹

本次实验要求在关闭 Gazebo 后，通过 RViz 回放之前录制的机器人运动数据。

这样可以验证 rosbag 是否成功保存了机器人运动信息，以及历史数据能否在仿真环境之外重新显示。

### 6.9.1 停止仿真节点

首先停止：

- Gazebo 仿真进程。
- 键盘控制节点。
- 本次仿真的位姿发布节点。

保留 ROS Master，即 `roscore` 继续运行。

### 6.9.2 设置仿真时间

执行：

```bash
rosparam set /use_sim_time true
```

该设置表示 ROS 节点使用仿真时间，而不是系统实际时间。

### 6.9.3 启动 RViz

启动 RViz：

```bash
rosrun rviz rviz
```

设置：

```text
Fixed Frame: odom
```

然后添加以下显示组件：

1. TF：用于显示机器人坐标系之间的关系。
2. Odometry：用于显示里程计位姿。
3. 将 Odometry 的 Topic 设置为 `/odom`。
4. 调整 Keep 参数，使 RViz 能够保留多帧历史位姿。

通过上述配置，可以在 RViz 中观察机器人坐标系的运动以及历史里程计轨迹。

### 6.9.4 回放 rosbag 数据

在另一个终端执行：

```bash
rosbag play --clock task4_motion.bag
```

其中：

- `rosbag play`：播放录制的数据。
- `--clock`：根据 Bag 文件中的时间戳发布 `/clock` 仿真时间。

由于此时 Gazebo 已经关闭，因此回放时的仿真时间由 rosbag 播放节点提供。

RViz 根据回放的 `/odom` 和 `/tf` 数据重新显示机器人历史运动过程。

**图 6-8 RViz 历史运动轨迹回放**

![RViz历史轨迹回放](../imgs/task4_gazebo/07_rviz_playback.png)

## 6.10 实验结果与分析

本次实验成功完成 Gazebo 四轮机器人仿真环境搭建。

首先，通过 URDF 建立了包含底盘和四个车轮的机器人模型，并设置了几何形状、质量、惯性和关节连接关系。

随后，通过 Gazebo ROS 四轮驱动插件建立机器人运动控制接口，使机器人能够接收 `/cmd_vel` 速度指令，并向 `/odom` 发布里程计信息。

在机器人运动过程中，使用 rosbag 录制了 `/cmd_vel`、`/odom` 和 `/tf` 三个话题。

最终，在关闭 Gazebo 后，通过 `rosbag play --clock` 回放历史数据，并在 RViz 中观察到了机器人历史运动轨迹。

通过本次实验，掌握了机器人仿真模型建立、运动控制、里程计数据获取以及历史数据回放的基本流程。

---

# 七、实验过程中遇到的问题及解决方法

## 7.1 ROS 工作空间环境加载路径错误

### 问题

实验过程中，曾出现：

```text
bash: /home/li/catkin_ws/devel/setup.bash:
没有那个文件或目录
```

原因是默认加载路径与实际创建的工作空间位置不一致。

### 解决方法

根据实际工作空间位置，重新加载环境：

```bash
source /opt/ros/noetic/setup.bash

source ~/桌面/26/team5_李佳泽_week3/code/catkin_ws/devel/setup.bash
```

之后通过：

```bash
rospack find beginner_tutorials
```

确认 ROS 能够正确找到功能包。

## 7.2 Gazebo 服务端启动失败

### 问题

启动 Gazebo 时，曾出现：

```text
process has died
exit code 255
```

随后单独启动 `gzserver` 时又出现：

```text
Unable to start server
bind: Address already in use
```

该提示说明 Gazebo Server 使用的端口已经被占用，存在已有 Gazebo 服务进程的可能。

### 解决方法

通过 ROS 服务列表检查 Gazebo 是否已经启动：

```bash
rosservice list | grep gazebo
```

检查是否已经存在 Gazebo 相关服务，避免重复启动多个 Gazebo Server 实例。

同时检查世界文件的 XML 格式：

```bash
python3 -c "import xml.etree.ElementTree as ET; ET.parse('week3.world'); print('XML格式正确')"
```

确认世界文件能够通过 XML 解析检查。

之后继续使用已经启动的 Gazebo 仿真环境完成机器人加载和控制。

## 7.3 RViz 中没有显示 Odometry

### 问题

最初打开 RViz 后，没有直接显示 Odometry 里程计信息。

### 解决方法

在 RViz 左下角点击：

```text
Add → By display type → Odometry
```

添加 Odometry 显示组件，并设置：

```text
Topic: /odom
```

同时将 Fixed Frame 设置为：

```text
odom
```

之后成功显示里程计数据和历史运动轨迹。

## 7.4 RViz 历史轨迹回放连接问题

### 问题

在回放过程中，曾出现 ROS 通信连接错误。

### 解决方法

重新检查 ROS Master 是否正常运行，并按照正确顺序启动：

1. 保留 roscore。
2. 关闭 Gazebo 和键盘控制节点。
3. 设置 `/use_sim_time` 为 true。
4. 启动 RViz。
5. 使用 `rosbag play --clock` 播放数据。

最终 RViz 成功显示历史运动轨迹。

---

# 八、实验总结

通过本次 Week3 ROS 综合实验，系统学习并实践了 ROS 通信、TF 坐标变换、RViz 可视化以及 Gazebo 机器人仿真等内容。

在任务一中，通过自定义 `AddTwoInts.srv`，实现了 ROS Service 服务端和客户端之间的请求与响应，理解了服务定义、服务注册以及客户端调用的基本流程。

在任务二中，通过订阅 Turtlesim 位姿消息发布动态 TF，并利用静态 TF 描述激光雷达、IMU 和摄像头的安装关系。通过 TF Tree 和 `tf_echo` 检查坐标系之间的父子关系及平移、旋转参数，理解了动态变换和静态变换的区别。

在任务三中，通过 RViz 分别设置 `odom` 和 `base_link` 作为 Fixed Frame，观察机器人本体与摄像头坐标系的显示效果，进一步理解了参考坐标系对三维数据可视化的影响。

在任务四中，通过 URDF 建立四轮机器人模型，使用 Gazebo 四轮驱动插件实现机器人运动控制，成功获取 `/cmd_vel` 和 `/odom` 等话题数据。最后使用 rosbag 保存运动过程中的数据，并在关闭 Gazebo 后通过 RViz 回放历史运动轨迹。

本次实验将 ROS 的通信机制、坐标变换机制、可视化工具以及机器人仿真环境结合起来，形成了较为完整的机器人开发与调试流程。

通过实际操作，不仅加深了对 ROS 各项基本功能的理解，也提高了独立配置工作空间、编写程序、排查问题和验证实验结果的能力，为后续机器人建模、定位和导航实验打下了基础。

---

# 九、实验提交文件说明

本次实验文件按照代码、实验文档、坐标树文件和实验截图进行分类整理。

主要文件如下：

```text
team5_李佳泽_week3/
│
├── code/
│   ├── README.md
│   │
│   ├── catkin_ws/
│   │   └── src/
│   │       └── beginner_tutorials/
│   │           ├── scripts/
│   │           ├── srv/
│   │           ├── launch/
│   │           ├── urdf/
│   │           ├── worlds/
│   │           ├── bags/
│   │           ├── CMakeLists.txt
│   │           └── package.xml
│   │
│   ├── task3_rviz/
│   │   └── config/
│   │
│   └── task4_gazebo/
│       ├── bags/
│       ├── launch/
│       ├── urdf/
│       └── worlds/
│
├── doc/
│   ├── team_李佳泽_week3_draft.md
│   └── team_李佳泽_week3_final.md
│
└── imgs/
    ├── task1_service/
    ├── task2_tf/
    ├── task3_rviz/
    └── task4_gazebo/
```

各部分主要内容如下：

| 文件或目录 | 内容 |
|---|---|
| code/catkin_ws | ROS Catkin 工作空间 |
| beginner_tutorials/scripts | Service、TF 等 Python 程序 |
| beginner_tutorials/srv | AddTwoInts 服务定义 |
| beginner_tutorials/launch | ROS 启动文件 |
| beginner_tutorials/urdf | 四轮机器人 URDF |
| beginner_tutorials/worlds | Gazebo 世界文件 |
| beginner_tutorials/bags | rosbag 录制文件 |
| task3_rviz/config | RViz 配置文件 |
| task4_gazebo | Gazebo 仿真相关文件 |
| imgs | 各任务实验截图 |

其中，`task4_motion.bag` 同时保存在功能包的 bags 目录和 Gazebo 任务整理目录中，两个文件已经通过 `cmp` 命令检查一致性。

---

# 十、参考资料

1. ROS Wiki：Writing a Simple Service and Client (Python)。
2. Catkin Noetic：Message、Service 和 Action 的生成与配置。
3. ROS REP 103：Standard Units of Measure and Coordinate Conventions。
4. ROS REP 105：Coordinate Frames for Mobile Platforms。
5. ROS Noetic：tf2_ros 静态坐标变换发布及 TF Tree 工具。
6. ROS RViz：Fixed Frame、TF 和 Odometry 显示配置。
7. Gazebo Classic：URDF 模型描述及四轮差速驱动插件。
8. ROS Noetic：rosbag record、info 和 play 命令使用说明。

---

**报告结束**