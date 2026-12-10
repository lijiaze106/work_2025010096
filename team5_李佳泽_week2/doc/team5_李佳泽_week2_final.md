# Week2 实训实验报告

> 项目仓库：[https://github.com/lijiaze106/work_2025010096](https://github.com/lijiaze106/work_2025010096)

> Linux 基础、Python 基础编程、ROS1 Noetic 入门及 Turtlesim 仿真控制

| 基本信息 | 内容 |
| :--- | :--- |
| 姓名 | 李佳泽 |
| 组别 | 第5组 |
| 实训周次 | Week2 |
| 操作系统 | Ubuntu |
| 开发工具 | Visual Studio Code |
| 编程语言 | Python 3 |
| ROS版本 | ROS1 Noetic |
| 仿真工具 | Turtlesim |
| 版本管理工具 | Git / GitHub |

---

## 一、本周任务

### 1.1 学习目标

本周主要学习 Linux 操作系统的基础使用方法、Python 基础编程以及 ROS1 Noetic 的基本运行机制。通过创建 ROS 工作空间和功能包，理解 ROS 中节点、话题、消息以及发布者与订阅者之间的关系，并利用 Turtlesim 仿真环境完成机器人运动控制实验。

在完成基础任务的基础上，进一步学习 Launch 文件、命名空间以及 ROS 通信可视化工具的使用，实现多个小乌龟仿真实例的独立控制。

### 1.2 具体任务

| 任务编号 | 任务名称 | 主要内容 |
| :--- | :--- | :--- |
| 任务1 | Linux 基础命令 | 文件管理、关键字搜索、软件安装、进程管理 |
| 任务2 | Python 基础编程 | 问候语输出、整数求和 |
| 任务3 | ROS1 安装验证 | ROS Master、节点列表及环境变量验证 |
| 任务4 | Catkin 工作空间与功能包 | 工作空间创建、功能包创建、HelloWorld节点、发布订阅通信 |
| 任务5 | Turtlesim 小乌龟控制 | 键盘控制、话题控制、Python程序画圆 |
| 附加题 | 多乌龟独立控制 | Launch文件、命名空间、rqt_graph、rqt_plot |

---

## 二、实现过程

### 2.1 任务1：Linux 基础命令练习

#### 2.1.1 文件的创建、移动与删除

首先进入任务1的实验目录：

```bash
cd ~/桌面/26/team5_李佳泽_week2/code/task1_linux
```

创建测试文件并查看文件信息：

```bash
touch test.txt
ls -l
```

向测试文件写入内容，并使用 cat 命令查看：

```bash
echo "Hello Linux" > test.txt
cat test.txt
```

创建 backup 目录，将测试文件移动到该目录：

```bash
mkdir backup
mv test.txt backup/
ls -l
ls -l backup/
```

删除测试文件，并检查目录：

```bash
rm backup/test.txt
ls -la backup/
```

相关命令说明：

| 命令 | 功能 |
| :--- | :--- |
| touch | 创建空文件或更新文件时间戳 |
| ls | 查看目录中的文件 |
| ls -l | 以详细格式显示文件信息 |
| ls -la | 显示所有文件及其详细信息，包括隐藏文件 |
| echo | 输出文本 |
| > | 将输出重定向到文件，覆盖原有内容 |
| cat | 查看文件内容 |
| mkdir | 创建目录 |
| mv | 移动文件或重命名文件 |
| rm | 删除文件 |

通过上述实验，掌握了 Linux 文件的创建、内容写入、移动以及删除等基本操作。

---

#### 2.1.2 使用 grep 搜索文件内容

创建具有多级目录结构的测试文件：

```bash
mkdir -p search_demo/sub
```

向两个测试文件中分别写入内容：

```bash
printf "Hello Linux\nHello Python\nHello ROS\n" > search_demo/a.txt

printf "Linux is useful\nROS is interesting\n" > search_demo/sub/b.txt
```

执行关键字搜索：

```bash
grep -rn "Linux" search_demo/
```

参数说明：

- `-r`：递归搜索指定目录及其所有子目录中的文件。
- `-n`：显示匹配内容所在的行号。
- `Linux`：需要搜索的关键字。
- `search_demo/`：需要搜索的目标目录。

根据测试文件内容，匹配结果为：

```text
search_demo/a.txt:1:Hello Linux
search_demo/sub/b.txt:1:Linux is useful
```

该实验说明 grep 不仅能够在单个文件中查找内容，还能够在多级目录中递归搜索，并显示匹配内容的具体位置。

---

#### 2.1.3 使用 apt 安装软件

本次实验选择 tree 软件进行安装。

首先更新软件包索引：

```bash
sudo apt update
```

安装 tree：

```bash
sudo apt install tree -y
```

验证软件是否安装成功：

```bash
dpkg -l | grep -w tree
```

安装记录中显示 tree 软件包的状态为 `ii`，说明软件包已经正确安装。

随后执行：

```bash
tree .
```

使用树形结构展示当前目录中的文件和子目录。

相关命令说明：

| 命令或参数 | 功能 |
| :--- | :--- |
| sudo | 以管理员权限执行命令 |
| apt update | 更新软件包索引 |
| apt install | 安装指定软件 |
| -y | 自动确认安装过程中的询问 |
| dpkg -l | 查看系统中的软件包状态 |
| grep -w | 按完整单词匹配 |
| tree | 以树形结构显示目录 |

本次实验成功安装 tree 软件，后续也使用该工具检查了 Week2 项目的目录结构。

---

#### 2.1.4 使用 ps 与 kill 管理进程

通过 sleep 命令创建一个持续运行的后台测试进程：

```bash
sleep 600 &
```

获取该后台进程的 PID：

```bash
PID=$!
echo $PID
```

查看指定进程的运行状态：

```bash
ps -p "$PID" -o pid,stat,cmd
```

终止该进程：

```bash
kill "$PID"
```

再次查看进程状态：

```bash
ps -p "$PID" -o pid,stat,cmd
```

相关命令和参数说明：

| 命令或参数 | 功能 |
| :--- | :--- |
| sleep 600 | 使进程等待600秒 |
| & | 将命令放到后台运行 |
| $! | 获取最近启动的后台进程PID |
| PID | 进程的唯一标识号 |
| ps | 查看进程状态 |
| -p | 指定需要查询的进程PID |
| -o | 指定输出的信息字段 |
| kill | 向指定进程发送信号，默认发送SIGTERM |

本次实验创建的测试进程 PID 为 16471，终止前能够通过 ps 查询到进程信息，终止后再次查询不再显示该进程，说明进程已成功结束。

---

### 2.2 任务2：Python 基础编程

#### 2.2.1 Python 环境检查

在 Ubuntu 终端中使用以下命令检查 Python 3 环境：

```bash
python3 --version
```

本次 Python 基础编程实验使用 Python 内置功能完成，不需要额外安装第三方库。

#### 2.2.2 输出问候语

源码文件：

[hello.py](../code/task2/hello.py)

程序内容：

```python
print("Hello, Python!")
```

进入源码目录并运行：

```bash
cd ~/桌面/26/team5_李佳泽_week2/code/task2
python3 hello.py
```

预期运行结果：

```text
Hello, Python!
```

其中 print() 函数用于将指定内容输出到终端。

---

#### 2.2.3 计算两个整数的和

源码文件：

[sum.py](../code/task2/sum.py)

程序核心实现如下：

```python
a = int(input("请输入第一个整数："))
b = int(input("请输入第二个整数："))

print(a + b)
```

运行程序：

```bash
python3 sum.py
```

分别使用两组数据进行测试。

| 测试编号 | 第一个整数 | 第二个整数 | 预期输出 | 实际输出 |
| :--- | :---: | :---: | :---: | :---: |
| 测试1 | 2 | 3 | 5 | 待根据实际运行确认 |
| 测试2 | -2 | 5 | 3 | 待根据实际运行确认 |

程序原理：

- `input()` 用于读取用户从键盘输入的数据，其返回值为字符串类型。
- `int()` 用于将输入的字符串转换为整数。
- `+` 用于完成两个整数的加法运算。
- `print()` 用于输出最终计算结果。

通过两组不同的输入数据，可以验证程序是否能够正确处理正整数以及负整数的加法运算。

---

### 2.3 任务3：ROS1 Noetic 安装验证

#### 2.3.1 加载 ROS 环境

在终端执行：

```bash
source /opt/ros/noetic/setup.bash
```

source 命令用于在当前 Shell 中执行指定脚本，使 ROS 相关环境变量在当前终端中生效。

#### 2.3.2 启动 ROS Master

执行：

```bash
roscore
```

roscore 启动后，ROS 系统建立基本运行环境，包括：

- ROS Master：负责节点注册和节点间的连接协调。
- Parameter Server：负责参数的存储和管理。
- rosout：负责 ROS 日志信息的收集。

ROS Master 的主要作用是协助节点发现彼此，发布者和订阅者建立连接后，话题消息通常直接在节点之间传输，而不需要经过 Master 转发。

#### 2.3.3 查看 ROS 节点

保持 roscore 运行，在另一个终端执行：

```bash
rosnode list
```

在仅启动 roscore 的情况下，可以查看到：

```text
/rosout
```

说明 ROS 核心服务已经正常运行。

#### 2.3.4 检查 ROS 环境变量

执行以下命令：

```bash
echo $ROS_DISTRO
echo $ROS_VERSION
echo $ROS_PACKAGE_PATH
echo $ROS_MASTER_URI
```

相关变量说明：

| 环境变量 | 含义 |
| :--- | :--- |
| ROS_DISTRO | ROS发行版本 |
| ROS_VERSION | ROS主版本号 |
| ROS_PACKAGE_PATH | ROS功能包搜索路径 |
| ROS_MASTER_URI | ROS Master的网络地址 |

本次实验使用的 ROS 发行版本为 Noetic，ROS 主版本为 ROS1。

通过 roscore、rosnode list 和环境变量检查，验证 ROS1 Noetic 基础运行环境。

---

### 2.4 任务4：Catkin 工作空间与功能包

#### 2.4.1 创建 Catkin 工作空间并编译

本次实验使用的工作空间位于：

```text
code/task4_ros_package/catkin_ws/
```

工作空间创建及编译的基本命令为：

```bash
mkdir -p catkin_ws/src
cd catkin_ws
source /opt/ros/noetic/setup.bash
catkin_make
source devel/setup.bash
```

Catkin 工作空间主要由以下目录组成：

| 目录 | 作用 |
| :--- | :--- |
| src/ | 存放ROS功能包和源代码 |
| build/ | 存放编译过程中产生的中间文件 |
| devel/ | 存放开发环境及编译后的相关文件 |
| install/ | 执行安装步骤后生成的安装目录 |

执行 catkin_make 后，Catkin 根据工作空间中的功能包配置完成编译。

执行：

```bash
source devel/setup.bash
```

将当前工作空间加载到 ROS 环境中，使 ROS 能够搜索到自己创建的功能包。

检查工作空间搜索路径：

```bash
echo $ROS_PACKAGE_PATH
```

工作空间加载后，其 src 目录会加入 ROS 的功能包搜索路径。

---

#### 2.4.2 创建 beginner_tutorials 功能包

进入实际工作空间的 src 目录：

```bash
cd ~/桌面/26/team5_李佳泽_week2/code/task4_ros_package/catkin_ws/src
```

创建功能包：

```bash
catkin_create_pkg beginner_tutorials rospy roscpp std_msgs geometry_msgs
```

功能包依赖说明：

| 依赖项 | 作用 |
| :--- | :--- |
| rospy | ROS的Python客户端库 |
| roscpp | ROS的C++客户端库 |
| std_msgs | ROS标准消息类型 |
| geometry_msgs | ROS几何相关消息类型 |

创建 Python 节点目录和 Launch 目录：

```bash
mkdir -p beginner_tutorials/scripts
mkdir -p beginner_tutorials/launch
```

功能包最终结构如下：

```text
beginner_tutorials/
├── CMakeLists.txt
├── package.xml
├── include/
│   └── beginner_tutorials/
├── src/
├── scripts/
│   ├── hello_ros.py
│   ├── talker.py
│   ├── listener.py
│   └── draw_circle.py
└── launch/
    └── multi_turtles.launch
```

其中：

- CMakeLists.txt 用于配置功能包的编译与安装方式。
- package.xml 用于描述功能包名称、版本及依赖关系。
- scripts 用于存放 Python 节点。
- src 用于存放源代码，通常为 C++ 源文件。
- include 用于存放 C++ 头文件。
- launch 用于存放 ROS Launch 配置文件。

配置文件：

- [CMakeLists.txt](../code/task4_ros_package/catkin_ws/src/beginner_tutorials/CMakeLists.txt)
- [package.xml](../code/task4_ros_package/catkin_ws/src/beginner_tutorials/package.xml)

返回工作空间进行编译：

```bash
cd ..
catkin_make
source devel/setup.bash
```

---

#### 2.4.3 编写 HelloWorld 节点

源码文件：

[hello_ros.py](../code/task4_ros_package/catkin_ws/src/beginner_tutorials/scripts/hello_ros.py)

程序内容：

```python
#!/usr/bin/env python3

import rospy

rospy.init_node("hello_ros")
rospy.loginfo("Hello, ROS!")
```

为 Python 脚本添加执行权限：

```bash
chmod +x src/beginner_tutorials/scripts/hello_ros.py
```

在 roscore 已经启动的情况下运行：

```bash
rosrun beginner_tutorials hello_ros.py
```

程序主要函数说明：

- `#!/usr/bin/env python3`：指定使用 Python 3 解释器运行程序。
- `import rospy`：导入 ROS 的 Python 客户端库。
- `rospy.init_node()`：初始化 ROS 节点。
- `rospy.loginfo()`：输出 ROS INFO 级别日志。
- `chmod +x`：为脚本添加可执行权限。
- `rosrun`：运行指定 ROS 功能包中的节点程序。

运行后，终端输出包含 Hello, ROS! 的日志信息，说明 Python 节点可以正常初始化并执行。

---

#### 2.4.4 编写发布者 talker.py

源码文件：

[talker.py](../code/task4_ros_package/catkin_ws/src/beginner_tutorials/scripts/talker.py)

程序内容：

```python
#!/usr/bin/env python3

import rospy
from std_msgs.msg import String

def talker():
    pub = rospy.Publisher('chatter', String, queue_size=10)

    rospy.init_node('talker', anonymous=True)

    rate = rospy.Rate(10)

    while not rospy.is_shutdown():
        hello_str = "hello world %s" % rospy.get_time()

        rospy.loginfo(hello_str)
        pub.publish(hello_str)

        rate.sleep()

if __name__ == '__main__':
    try:
        talker()
    except rospy.ROSInterruptException:
        pass
```

程序原理：

1. 使用 rospy.Publisher() 创建发布者。
2. 指定发布话题为 chatter，消息类型为 String。
3. 使用 rospy.init_node() 初始化节点。
4. 使用 rospy.Rate(10) 设置目标循环频率为10Hz。
5. 在循环中生成带有时间信息的字符串消息。
6. 使用 pub.publish() 向话题发布消息。
7. 使用 rate.sleep() 控制循环频率。
8. 当节点收到关闭请求时退出循环。

主要参数说明：

| 参数或函数 | 作用 |
| :--- | :--- |
| chatter | 发布的话题名称 |
| String | 字符串消息类型 |
| queue_size=10 | 发布者异步发送队列的大小 |
| anonymous=True | 自动生成具有唯一性的节点名称 |
| rospy.Rate(10) | 设置目标循环频率为10Hz |
| rospy.get_time() | 获取当前ROS时间 |
| rospy.is_shutdown() | 判断节点是否收到关闭请求 |
| pub.publish() | 发布消息 |
| rate.sleep() | 按设定频率控制循环 |

---

#### 2.4.5 编写订阅者 listener.py

源码文件：

[listener.py](../code/task4_ros_package/catkin_ws/src/beginner_tutorials/scripts/listener.py)

程序内容：

```python
#!/usr/bin/env python3

import rospy
from std_msgs.msg import String

def callback(data):
    rospy.loginfo("I heard: [%s]", data.data)

def listener():
    rospy.init_node('listener', anonymous=True)

    rospy.Subscriber('chatter', String, callback)

    rospy.spin()

if __name__ == '__main__':
    listener()
```

程序原理：

1. 初始化 listener 节点。
2. 使用 rospy.Subscriber() 订阅 chatter 话题。
3. 每当接收到消息时，调用 callback() 回调函数。
4. 在回调函数中读取消息的 data 字段并输出日志。
5. 使用 rospy.spin() 保持节点运行，持续接收消息。

发布者和订阅者通过相同的话题名称及消息类型建立通信。

---

#### 2.4.6 修改 CMakeLists.txt 并运行节点

为 Python 节点添加执行权限：

```bash
chmod +x src/beginner_tutorials/scripts/hello_ros.py
chmod +x src/beginner_tutorials/scripts/talker.py
chmod +x src/beginner_tutorials/scripts/listener.py
```

在功能包的 CMakeLists.txt 中添加以下配置：

```cmake
catkin_install_python(PROGRAMS
  scripts/hello_ros.py
  scripts/talker.py
  scripts/listener.py
  DESTINATION ${CATKIN_PACKAGE_BIN_DESTINATION}
)
```

该配置用于声明 Python 节点程序及其安装目标位置。

重新编译并加载工作空间：

```bash
catkin_make
source devel/setup.bash
```

随后分别打开三个终端。

终端1启动 ROS Master：

```bash
roscore
```

终端2运行发布者：

```bash
rosrun beginner_tutorials talker.py
```

终端3运行订阅者：

```bash
rosrun beginner_tutorials listener.py
```

运行后，发布者持续输出 hello world 消息，订阅者持续输出接收到的消息。

通信过程如下：

```text
talker 节点
    |
    | 发布 String 消息
    v
/chatter 话题
    |
    | 订阅 String 消息
    v
listener 节点
```

---

#### 2.4.7 使用 rqt_graph 查看通信关系

保持 talker 和 listener 节点运行，在新的终端中执行：

```bash
rqt_graph
```

通过图形界面观察节点与话题之间的连接关系。

预期通信关系为：

```text
talker → /chatter → listener
```

由于节点使用 anonymous=True，因此实际显示的节点名称可能带有自动生成的后缀。

rqt_graph 能够将 ROS 节点和话题之间的通信关系进行可视化，便于检查消息发布与订阅是否正确连接。

---

#### 2.4.8 anonymous=True 对节点名称的影响

首先停止原有 listener 节点，将 listener.py 中的：

```python
rospy.init_node('listener', anonymous=True)
```

临时修改为：

```python
rospy.init_node('listener')
```

随后分别在两个终端中运行：

```bash
rosrun beginner_tutorials listener.py
```

观察到第一个 listener 节点收到关闭提示：

```text
shutdown request: [/listener]
Reason: new node registered with same name
```

实验结论：

删除 anonymous=True 参数后，先后启动两个具有相同名称的 listener 节点，第一个节点因新节点注册了相同名称而自动退出，说明 ROS 节点名称必须具有唯一性。anonymous=True 能够自动生成唯一的节点名称，避免同名节点之间的冲突。

实验结束后，将代码恢复为：

```python
rospy.init_node('listener', anonymous=True)
```

---

### 2.5 任务5：Turtlesim 小乌龟基础控制

#### 2.5.1 使用键盘控制小乌龟

首先启动 ROS Master：

```bash
roscore
```

启动 Turtlesim 仿真节点：

```bash
rosrun turtlesim turtlesim_node
```

在另一个终端运行键盘控制节点：

```bash
rosrun turtlesim turtle_teleop_key
```

使键盘控制终端保持焦点，通过方向键控制小乌龟运动。

| 按键 | 控制效果 |
| :--- | :--- |
| ↑ | 向前运动 |
| ↓ | 向后运动 |
| ← | 向左转向 |
| → | 向右转向 |

键盘控制节点将键盘输入转换为速度指令，并通过 ROS 话题发送给 Turtlesim 节点。

完成键盘控制实验后，使用 Ctrl+C 停止键盘控制节点，保留 Turtlesim 仿真窗口，继续进行下一项实验。

---

#### 2.5.2 使用 rostopic 控制小乌龟

首先查看当前 ROS 系统中的话题：

```bash
rostopic list
```

其中与小乌龟运动相关的两个主要话题为：

| 话题名称 | 作用 |
| :--- | :--- |
| /turtle1/cmd_vel | 接收小乌龟的速度控制指令 |
| /turtle1/pose | 发布小乌龟的位置及朝向等状态信息 |

查看速度话题的详细信息：

```bash
rostopic info /turtle1/cmd_vel
```

确认速度话题的消息类型为：

```text
geometry_msgs/Twist
```

查看该消息类型的结构：

```bash
rosmsg show geometry_msgs/Twist
```

Twist 消息包含两个三维向量：

```text
geometry_msgs/Vector3 linear
  float64 x
  float64 y
  float64 z

geometry_msgs/Vector3 angular
  float64 x
  float64 y
  float64 z
```

对于平面运动的 Turtlesim：

- linear.x 表示小乌龟的前进线速度。
- angular.z 表示小乌龟绕垂直于运动平面的轴旋转的角速度。

使用终端向速度话题持续发布消息：

```bash
rostopic pub -r 2 /turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}'
```

参数说明：

| 参数 | 含义 |
| :--- | :--- |
| -r 2 | 以2Hz频率持续发布消息 |
| /turtle1/cmd_vel | 目标速度话题 |
| geometry_msgs/Twist | 速度消息类型 |
| linear.x = 1.0 | 设置前进线速度为1.0 |
| angular.z = 0.0 | 不进行转向 |

由于线速度不为零、角速度为零，因此小乌龟沿当前朝向做直线运动。

完成实验后，按 Ctrl+C 停止发布速度消息。

---

#### 2.5.3 使用 Python 程序控制小乌龟画圆

源码文件：

[draw_circle.py](../code/task4_ros_package/catkin_ws/src/beginner_tutorials/scripts/draw_circle.py)

程序内容：

```python
#!/usr/bin/env python3

import rospy
from geometry_msgs.msg import Twist

def draw_circle():
    rospy.init_node('draw_circle', anonymous=True)

    pub = rospy.Publisher(
        '/turtle1/cmd_vel',
        Twist,
        queue_size=10
    )

    rate = rospy.Rate(10)

    vel_msg = Twist()

    vel_msg.linear.x = 1.0
    vel_msg.angular.z = 1.0

    while not rospy.is_shutdown():
        pub.publish(vel_msg)
        rate.sleep()

if __name__ == '__main__':
    try:
        draw_circle()
    except rospy.ROSInterruptException:
        pass
```

为程序添加执行权限：

```bash
chmod +x src/beginner_tutorials/scripts/draw_circle.py
```

确认之前的 rostopic pub 节点已经停止。

清除小乌龟之前的运动轨迹，并恢复仿真状态：

```bash
rosservice call /reset
```

运行画圆节点：

```bash
rosrun beginner_tutorials draw_circle.py
```

程序以10Hz的目标频率向 /turtle1/cmd_vel 话题持续发布 Twist 消息。

线速度和角速度分别设置为：

| 参数 | 数值 |
| :--- | :---: |
| linear.x | 1.0 |
| angular.z | 1.0 |
| 发布频率 | 10Hz |

画圆原理：

当小乌龟的线速度和角速度均为非零常量时，小乌龟会一边向前运动，一边改变自身朝向，从而形成圆形轨迹。

理想情况下，圆形运动的半径为：

$$
R = \frac{v}{|\omega|}
$$

其中：

- R 为圆形轨迹半径。
- v 为线速度。
- ω 为角速度。

将本次实验的参数代入：

$$
R = \frac{1.0}{1.0} = 1.0
$$

理想情况下完成一周圆形运动所需的时间为：

$$
T = \frac{2\pi}{|\omega|}
$$

代入角速度：

$$
T = \frac{2\pi}{1.0} \approx 6.28s
$$

因此，理论上小乌龟形成半径约为1个仿真长度单位的圆形轨迹，完成一周约需要6.28秒。

实际实验中观察到了明显的圆形运动轨迹，符合程序设计目标。

---

### 2.6 附加题：多乌龟 Launch 与独立控制

本次附加题在任务要求至少启动两个 Turtlesim 实例的基础上，进一步实现了三个 Turtlesim 实例的启动与独立运动控制。

#### 2.6.1 编写 Launch 文件

源码文件：

[multi_turtles.launch](../code/task4_ros_package/catkin_ws/src/beginner_tutorials/launch/multi_turtles.launch)

Launch 文件内容：

```xml
<launch>

    <group ns="sim1">
        <node pkg="turtlesim"
              type="turtlesim_node"
              name="turtlesim"
              output="screen" />
    </group>

    <group ns="sim2">
        <node pkg="turtlesim"
              type="turtlesim_node"
              name="turtlesim"
              output="screen" />
    </group>

    <group ns="sim3">
        <node pkg="turtlesim"
              type="turtlesim_node"
              name="turtlesim"
              output="screen" />
    </group>

</launch>
```

Launch 文件中的主要标签和参数：

| 标签或参数 | 作用 |
| :--- | :--- |
| launch | Launch文件的根标签 |
| group | 将一组节点划分到同一组中 |
| ns | 设置命名空间 |
| node | 声明需要启动的ROS节点 |
| pkg | 指定功能包名称 |
| type | 指定节点可执行程序名称 |
| name | 指定节点名称 |
| output="screen" | 将节点的输出显示在终端 |

运行 Launch 文件：

```bash
roslaunch beginner_tutorials multi_turtles.launch
```

成功启动三个独立的 Turtlesim 仿真窗口。

---

#### 2.6.2 命名空间与速度话题

查看当前 ROS 系统中的话题：

```bash
rostopic list
```

三个 Turtlesim 实例的节点名称和对应速度话题如下：

| 实例 | 命名空间 | 节点名称 | 速度话题 |
| :--- | :--- | :--- | :--- |
| 实例1 | /sim1 | /sim1/turtlesim | /sim1/turtle1/cmd_vel |
| 实例2 | /sim2 | /sim2/turtlesim | /sim2/turtle1/cmd_vel |
| 实例3 | /sim3 | /sim3/turtlesim | /sim3/turtle1/cmd_vel |

对应的位置话题分别为：

```text
/sim1/turtle1/pose
/sim2/turtle1/pose
/sim3/turtle1/pose
```

命名空间的作用是为节点、话题等 ROS 资源名称提供不同的名称前缀，从而避免多个功能相同的节点产生名称冲突。

三个实例虽然使用相同的 Turtlesim 程序，但由于完整节点名称和速度话题不同，因此可以分别控制。

---

#### 2.6.3 分别控制三个 Turtlesim 实例

在三个独立终端中分别发布不同的速度控制消息。

**实例1：直线运动**

```bash
rostopic pub -r 10 /sim1/turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 0.3, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 0.0}}'
```

**实例2：逆时针圆形运动**

```bash
rostopic pub -r 10 /sim2/turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 1.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: 1.0}}'
```

**实例3：顺时针圆形运动**

```bash
rostopic pub -r 10 /sim3/turtle1/cmd_vel geometry_msgs/Twist '{linear: {x: 2.0, y: 0.0, z: 0.0}, angular: {x: 0.0, y: 0.0, z: -1.0}}'
```

三个实例的速度参数及运动效果如下：

| 实例 | 线速度 | 角速度 | 发布频率 | 理论运动效果 |
| :--- | :---: | :---: | :---: | :--- |
| sim1 | 0.3 | 0.0 | 10Hz | 低速直线运动 |
| sim2 | 1.0 | 1.0 | 10Hz | 小半径逆时针圆形运动 |
| sim3 | 2.0 | -1.0 | 10Hz | 大半径顺时针圆形运动 |

根据圆形运动半径公式：

$$
R = \frac{v}{|\omega|}
$$

实例2的理论运动半径：

$$
R_2 = \frac{1.0}{1.0} = 1.0
$$

实例3的理论运动半径：

$$
R_3 = \frac{2.0}{1.0} = 2.0
$$

因此，实例3的理论圆形轨迹半径为实例2的两倍。

通过观察三个仿真窗口，可以发现三个实例分别形成不同的运动轨迹，说明命名空间能够有效区分不同实例的控制话题。

---

#### 2.6.4 使用 rqt_graph 查看多节点通信关系

保持三个速度发布节点持续运行，在新的终端中执行：

```bash
rqt_graph
```

观察三个发布节点、速度话题以及 Turtlesim 节点之间的连接关系。

通信结构可以表示为：

```text
发布节点1
    |
    v
/sim1/turtle1/cmd_vel
    |
    v
/sim1/turtlesim


发布节点2
    |
    v
/sim2/turtle1/cmd_vel
    |
    v
/sim2/turtlesim


发布节点3
    |
    v
/sim3/turtle1/cmd_vel
    |
    v
/sim3/turtlesim
```

从通信关系图中可以观察到，三个速度话题分别连接到对应的 Turtlesim 节点，没有交叉控制关系。

这说明不同命名空间下的速度控制消息可以独立传输。

---

#### 2.6.5 使用 rqt_plot 绘制速度曲线

在终端运行：

```bash
rqt_plot
```

分别添加以下三个话题字段：

```text
/sim1/turtle1/cmd_vel/linear/x
/sim2/turtle1/cmd_vel/linear/x
/sim3/turtle1/cmd_vel/linear/x
```

绘制三个实例的线速度指令随时间变化的曲线。

由于三个实例均采用恒定的线速度控制指令，因此理论上曲线分别稳定在：

| 实例 | 线速度指令 |
| :--- | :---: |
| sim1 | 0.3 |
| sim2 | 1.0 |
| sim3 | 2.0 |

需要注意的是，本次绘制的曲线表示发布到 cmd_vel 话题中的速度指令，而不是通过传感器测量得到的实际速度。

通过速度曲线可以直观比较三个实例接收的线速度指令，并进一步验证不同命名空间下控制话题的独立性。

---

### 2.7 实验中遇到的问题及解决方法

#### 问题1：移动工作空间后 Catkin 编译失败

在整理 Week2 项目时，将原来的 Catkin 工作空间移动或复制到了新的项目目录，导致 build 目录中的 CMakeCache.txt 仍然记录旧的工作空间路径。

重新编译时出现路径不一致的问题。

解决方法是在确认当前目录为正确的 Catkin 工作空间后，删除旧的编译生成文件：

```bash
rm -rf build devel
```

重新加载 ROS 环境并编译：

```bash
source /opt/ros/noetic/setup.bash
catkin_make
source devel/setup.bash
```

重新编译后成功加载新的工作空间。

该问题说明 build 和 devel 中包含与本地环境及路径相关的生成文件，不适合直接作为源代码提交。

---

#### 问题2：新终端引用旧的工作空间路径

移动工作空间后，终端启动时曾出现以下报错：

```text
bash: /home/li/catkin_ws/devel/setup.bash: 没有那个文件或目录
```

原因是 .bashrc 中仍然保存了旧工作空间的加载命令。

对应的解决方法是修改 .bashrc，注释掉失效的路径，并重新加载正确的工作空间环境。

可以通过以下命令检查配置：

```bash
grep -n 'catkin_ws.*setup.bash' ~/.bashrc
```

对于新的工作空间，使用以下命令加载环境：

```bash
source ~/桌面/26/team5_李佳泽_week2/code/task4_ros_package/catkin_ws/devel/setup.bash
```

也可以在 .bashrc 中添加文件存在性判断，避免目标文件不存在时出现报错。

最终是否实现新终端自动加载，需要通过重新打开终端进行确认。

---

#### 问题3：ROS 节点名称冲突

在测试 listener 节点时，删除 anonymous=True 参数后连续启动两个相同名称的节点，导致第一个节点被关闭。

通过恢复 anonymous=True 参数，使每次启动的节点具有不同的完整名称，避免了节点名称冲突。

该实验加深了对 ROS 节点名称唯一性的理解。

---

#### 问题4：多乌龟控制时需要区分话题

多个 Turtlesim 实例使用相同的程序，如果不区分完整节点名称及话题名称，可能产生节点名称冲突或控制消息混淆。

通过在 Launch 文件中设置不同的命名空间，并分别向对应的速度话题发布消息，实现了多个实例的独立运动控制。

---

#### 问题5：rqt_plot 曲线显示范围不合适

在同时观察三个不同数值的线速度指令时，部分曲线位于绘图区域的边缘，不便于比较。

通过调整绘图区域的显示范围，使三个速度指令曲线能够同时显示，提高了观察和分析的便利性。

---

#### 问题6：GitHub 项目文件整理

ROS 工作空间中的 build、devel 等文件属于本地编译生成文件，没有必要上传到 GitHub。

因此，在 Week2 项目根目录中创建 .gitignore 文件：

```gitignore
# ROS 编译生成文件
build/
devel/
install/
logs/
.catkin_workspace

# Python 缓存文件
__pycache__/
*.pyc
*.pyo

# 临时文件
*.swp
*~
```

同时将源码、实验报告和实验截图分别存放到 code、doc 和 imgs 文件夹中，提高项目的规范性和可维护性。

---

## 三、结果展示

### 3.1 任务1：Linux 基础命令实验结果

#### 图1：文件创建、移动及删除

![图1 文件创建、移动及删除](../imgs/task1_linux/01_file_operations.png)

**结果分析：** 通过 touch、mkdir、mv 和 rm 等命令完成文件创建、移动与删除，并通过 ls 查看文件状态，验证了文件管理操作。

---

#### 图2：grep 递归搜索

![图2 grep递归搜索](../imgs/task1_linux/02_grep.png)

**结果分析：** grep -rn 能够搜索指定目录及子目录中的文件内容，并显示匹配内容所在的文件路径和行号。

---

#### 图3：apt 软件安装与验证

![图3 apt软件安装与验证](../imgs/task1_linux/03_apt_install.png)

**结果分析：** 成功安装 tree 软件，并使用 dpkg 命令验证其安装状态，随后使用 tree 查看目录结构。

---

#### 图4：ps 与 kill 进程管理

![图4 ps与kill进程管理](../imgs/task1_linux/04_ps_kill.png)

**结果分析：** 通过 ps 查看后台测试进程的 PID 和运行状态，再使用 kill 终止该进程，验证了进程管理命令的使用方法。

---

### 3.2 任务2：Python 基础编程实验结果

#### 图5：hello.py 运行结果

![图5 hello.py运行结果](../imgs/task2_python/01_hello.png)

**结果分析：** 通过终端运行 Python 脚本，检查是否正确输出 Hello, Python!，验证 Python 基础运行环境。

---

#### 图6：sum.py 运行结果

![图6 sum.py运行结果](../imgs/task2_python/02_sum.png)

**结果分析：** 通过不同的整数输入验证程序的加法运算功能。测试数据包括 2 与 3，以及 -2 与 5，预期结果分别为5和3，实际结果以运行记录为准。

---

### 3.3 任务3：ROS1 安装验证结果

#### 图7：roscore 启动结果

![图7 roscore启动结果](../imgs/task3_ros/01_roscore.png)

**结果分析：** roscore 成功启动，ROS Master 和 rosout 等核心服务正常运行。

---

#### 图8：ROS 节点列表

![图8 ROS节点列表](../imgs/task3_ros/02_rosnode_list.png)

**结果分析：** 使用 rosnode list 查询当前运行的 ROS 节点，验证 ROS Master 与节点管理功能。

---

#### 图9：ROS 环境变量

![图9 ROS环境变量](../imgs/task3_ros/03_ros_environment.png)

**结果分析：** 通过检查 ROS 相关环境变量，确认 ROS Noetic 环境已经加载。

---

### 3.4 任务4：Catkin 工作空间与功能包实验结果

#### 图10：Catkin 工作空间编译

![图10 Catkin工作空间编译](../imgs/task4_ros_package/01_catkin_make.png)

**结果分析：** 使用 catkin_make 完成工作空间编译，并生成相应的开发环境文件。

---

#### 图11：beginner_tutorials 功能包创建

![图11 功能包创建](../imgs/task4_ros_package/02_create_package.png)

**结果分析：** 成功创建 beginner_tutorials 功能包，并配置 rospy、roscpp、std_msgs 和 geometry_msgs 等依赖。

---

#### 图12：Hello ROS 节点运行

![图12 Hello ROS节点](../imgs/task4_ros_package/03_hello_ros.png)

**结果分析：** 使用 rosrun 成功运行 Python 节点，终端输出 Hello, ROS! 日志信息。

---

#### 图13：CMakeLists.txt 配置

![图13 CMakeLists配置](../imgs/task4_ros_package/04_CMakeLists.png)

**结果分析：** 通过 catkin_install_python 配置 Python 节点的安装规则，使功能包能够规范地管理节点脚本。

---

#### 图14：talker 发布消息

![图14 talker节点](../imgs/task4_ros_package/05_talker.png)

**结果分析：** talker 节点以10Hz的目标频率持续发布包含 hello world 和时间信息的字符串消息。

---

#### 图15：listener 接收消息

![图15 listener节点](../imgs/task4_ros_package/06_listener.png)

**结果分析：** listener 节点成功订阅 chatter 话题，并通过回调函数输出接收到的字符串消息。

---

#### 图16：发布者与订阅者通信关系

![图16 发布订阅通信关系](../imgs/task4_ros_package/07_rqt_graph.png)

**结果分析：** rqt_graph 显示 talker 节点通过 /chatter 话题与 listener 节点建立通信，验证 ROS 发布订阅机制。

---

#### 图17：节点名称冲突实验

![图17 anonymous参数实验](../imgs/task4_ros_package/08_anonymous.png)

**结果分析：** 删除 anonymous=True 后启动第二个同名 listener 节点，第一个节点收到同名节点注册导致的关闭请求，验证了 ROS 节点名称的唯一性要求。

---

### 3.5 任务5：Turtlesim 控制实验结果

#### 图18：键盘控制小乌龟

![图18 键盘控制](../imgs/task5_turtlesim/01_keyboard_control.png)

**结果分析：** 通过 turtle_teleop_key 节点和方向键控制小乌龟前进及转向，实现基础手动控制。

---

#### 图19：终端发布速度消息

![图19 rostopic速度消息发布](../imgs/task5_turtlesim/02_rostopic_pub.png)

**结果分析：** 使用 rostopic pub 向 /turtle1/cmd_vel 话题发布 geometry_msgs/Twist 类型的消息，实现通过 ROS 话题控制小乌龟。

---

#### 图20：直线运动轨迹

![图20 小乌龟直线运动轨迹](../imgs/task5_turtlesim/03_move_trajectory.png)

**结果分析：** 当 linear.x 为1.0、angular.z 为0.0时，小乌龟沿当前朝向直线运动，符合速度指令的理论控制效果。

---

#### 图21：Python 程序画圆

![图21 Python程序画圆](../imgs/task5_turtlesim/04_draw_circle.png)

**结果分析：** 通过 draw_circle.py 持续发布非零线速度和角速度指令，小乌龟形成明显的圆形运动轨迹，验证了 Python 节点自动控制的可行性。

---

### 3.6 附加题：多乌龟独立控制结果

#### 图22：Launch 文件启动三个 Turtlesim 实例

![图22 多乌龟Launch启动](../imgs/task6_bonus/01_multi_turtles_launch.png)

**结果分析：** 通过同一个 Launch 文件成功启动三个具有不同命名空间的 Turtlesim 实例。

---

#### 图23：三个实例的运动轨迹

![图23 多乌龟运动轨迹](../imgs/task6_bonus/02_multi_turtles_trajectory.png)

**结果分析：** 三个小乌龟分别形成直线、小半径圆形和大半径圆形轨迹，符合所设置的不同速度控制参数。

---

#### 图24：三个实例的独立速度指令

![图24 三个实例的速度发布命令](../imgs/task6_bonus/03_sim123.png)

**结果分析：** 在三个终端中分别向 sim1、sim2、sim3 命名空间下的速度话题发布不同的控制消息，实现三个实例的独立控制。

---

#### 图25：多乌龟通信关系图

![图25 多乌龟rqt_graph](../imgs/task6_bonus/04_rqt_graph.png)

**结果分析：** 三个速度发布节点分别通过独立的 cmd_vel 话题连接到对应的 Turtlesim 节点。通信关系不存在交叉连接，说明命名空间实现了不同实例之间的通信隔离。

---

#### 图26：三个实例的线速度指令曲线

![图26 多乌龟rqt_plot速度曲线](../imgs/task6_bonus/05_rqt_plot.png)

**结果分析：** 三个实例的线速度指令分别为0.3、1.0和2.0。rqt_plot 能够直观展示不同实例对应的速度指令，并验证控制消息的独立性。

---

### 3.7 实验结果总体分析

| 实验内容 | 预期结果 | 实验情况 |
| :--- | :--- | :--- |
| Linux文件操作 | 完成文件创建、移动及删除 | 已完成 |
| grep搜索 | 搜索多级目录并显示行号 | 已完成 |
| apt软件安装 | 成功安装并验证软件包 | 已完成 |
| 进程管理 | 查看并终止测试进程 | 已完成 |
| Python问候语 | 输出Hello, Python! | 根据截图核对 |
| Python整数求和 | 正确处理正数及负数加法 | 根据实际输出核对 |
| ROS环境验证 | ROS核心服务正常运行 | 已完成 |
| Catkin工作空间 | 工作空间成功编译 | 已完成 |
| Hello ROS节点 | 正常输出日志 | 已完成 |
| 发布订阅通信 | listener成功接收talker消息 | 已完成 |
| 节点冲突验证 | 同名节点注册导致旧节点关闭 | 已验证 |
| 键盘控制 | 小乌龟响应方向键 | 已完成 |
| 话题控制 | 小乌龟根据速度指令运动 | 已完成 |
| Python画圆 | 形成圆形运动轨迹 | 已完成 |
| 多乌龟Launch | 启动至少两个独立实例 | 完成三个实例 |
| rqt_graph | 显示独立通信关系 | 已完成 |
| rqt_plot | 显示线速度指令曲线 | 已完成 |

本周 ROS 与 Linux 实验的主要运行效果符合预期。

其中，圆形轨迹半径和运动周期为根据速度参数计算得到的理论值，本次实验未对实际轨迹半径及周期进行精确测量，因此主要通过仿真轨迹进行定性验证。

附加题在最低要求的两个实例基础上扩展为三个实例，并同时绘制三组速度指令曲线，进一步验证了 ROS 命名空间在多节点控制场景中的应用。

---

## 四、感悟心得

### 4.1 本周学习收获

通过本周实训，我对 Ubuntu 操作系统、Python 编程以及 ROS1 的基本结构有了更加具体的认识。

在 Linux 基础操作方面，我学习了文件创建、移动、删除、软件安装以及进程管理等常用命令。通过 grep 递归搜索和 ps、kill 进程管理实验，我逐渐熟悉了使用终端完成文件查询和系统管理的方式，也认识到命令行操作在机器人开发过程中的重要性。

在 Python 编程方面，我进一步熟悉了基本输入输出、数据类型转换和简单运算，并将 Python 编程与 ROS 节点开发相结合，完成了从普通 Python 程序到 ROS 节点程序的过渡。

在 ROS 学习方面，我理解了 ROS Master、节点、话题、消息以及发布者和订阅者之间的基本关系。通过 talker 与 listener 的通信实验，我认识到 ROS 可以通过话题实现不同节点之间的信息传递，使各个功能模块能够相对独立地运行。

在 Turtlesim 实验中，我依次完成了键盘控制、终端话题控制和 Python 程序控制，逐步理解了机器人运动控制指令的产生与传输过程。通过设置不同的线速度与角速度，我进一步理解了速度参数与运动轨迹之间的关系。

在附加题中，我使用 Launch 文件同时启动三个 Turtlesim 实例，并通过命名空间区分不同实例的节点与话题。通过 rqt_graph 和 rqt_plot 工具，我能够更加直观地观察 ROS 通信结构以及不同速度控制指令的变化情况。

---

### 4.2 实验反思与踩坑记录

本周实验过程中遇到的主要问题集中在 ROS 工作空间配置、环境变量加载以及节点名称管理等方面。

在移动 Catkin 工作空间后，由于原有编译文件仍然保存旧路径，导致工作空间无法直接正常编译。通过重新生成 build 和 devel 文件，我认识到源代码与编译生成文件之间的区别，也理解了为什么在使用 Git 管理 ROS 项目时，需要通过 .gitignore 排除本地生成文件。

此外，在使用多个终端运行 ROS 节点时，我发现每个终端都需要具有正确的 ROS 环境配置，否则可能无法找到相应的功能包。这使我更加理解 source 命令和 ROS 环境变量的重要性。

通过删除 anonymous=True 的实验，我认识到 ROS 节点的完整名称必须具有唯一性。通过多个 Turtlesim 实例的独立控制实验，我进一步理解了命名空间在复杂机器人系统中的作用。

目前虽然已经能够完成基础 ROS 节点编写及话题控制，但对于更加复杂的通信机制、坐标变换以及真实机器人控制仍然需要进一步学习。

---

### 4.3 下周学习计划

1. 继续熟悉 Linux 常用命令，提高终端操作效率。
2. 加强 Python 编程能力，熟悉函数、类以及模块化程序设计。
3. 深入学习 ROS 的节点、话题、服务及参数服务器。
4. 进一步理解 ROS 命名空间、话题重映射和 Launch 文件的使用。
5. 学习更加复杂的机器人运动控制方法。
6. 熟悉 Git 和 GitHub 的版本管理流程，形成规范的代码管理习惯。
7. 根据后续实训任务，继续学习机器人仿真、坐标变换及相关开发工具。

---

### 4.4 项目文件结构

本周实验按照源码、报告与截图分离的方式进行整理。

```text
team5_李佳泽_week2/
├── .gitignore
├── code/
│   ├── task1_linux/
│   │   └── search_demo/
│   ├── task2/
│   │   ├── hello.py
│   │   └── sum.py
│   └── task4_ros_package/
│       └── catkin_ws/
│           └── src/
│               └── beginner_tutorials/
│                   ├── CMakeLists.txt
│                   ├── package.xml
│                   ├── scripts/
│                   │   ├── hello_ros.py
│                   │   ├── talker.py
│                   │   ├── listener.py
│                   │   └── draw_circle.py
│                   └── launch/
│                       └── multi_turtles.launch
├── doc/
│   └── Markdown实验报告
└── imgs/
    ├── task1_linux/
    ├── task2_python/
    ├── task3_ros/
    ├── task4_ros_package/
    ├── task5_turtlesim/
    └── task6_bonus/
```

其中，ROS 工作空间的 build、devel 等编译生成文件通过 .gitignore 排除，不作为主要源码提交。

本周实验共整理26张实验截图，并通过 Markdown 相对路径进行引用，便于后续在 GitHub 中查看和维护。

---

**报告结束**