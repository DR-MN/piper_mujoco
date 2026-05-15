PIPER ARM CONTROLLED IN MUJOCO & MOVEIT

**MUJOCO INSTALLATION** : ( website )  #if you need only tool, use this section. otherwise jumb to moveit installation.

#mujoco_ros2_control pkg can be placed inside workspace for launching mujoco.  

```
https://github.com/google-deepmind/mujoco/releases    #download latest version 
zip will be downloaded , unzip it. 

or  pip install mujoco
```

```
nano .bashrc

# MuJoCo 3.3.2 setup # I downloaded latest version as zip and extracted

export MUJOCO_DIR=$HOME/.mujoco/mujoco-3.3.2-linux-x86_64/mujoco-3.3.2
export LD_LIBRARY_PATH=$LD_LIBRARY_PATH:$MUJOCO_DIR/lib
export CMAKE_PREFIX_PATH=$MUJOCO_DIR:$CMAKE_PREFIX_PATH
```

**MOVEIT INSTALLATION :** 

```jsx
sudo apt install ros-humble-moveit
sudo apt install ros-humble-moveit-setup-assistant

sudo apt install ros-humble-ros2-control
sudo apt install ros-humble-ros2-controllers
sudo apt install ros-humble-controller-manager
```

  REQUIRED PIPER ARM FILES

[piper_arm.xacro](urdf/piper.xacro)

[meshes.zip](attachment:d65e4ad1-eecf-43b8-a5f3-e2a4c0bb2d1b:meshes.zip)

[piper.xacro](attachment:414f5b88-cd2d-41b5-b1aa-ccbf8e82268f:piper.xacro)

[piper.ros2_control.xacro](attachment:d32251fd-8358-4ed4-b124-840f886cb9f8:piper.ros2_control.xacro)

[piper_description.urdf](attachment:1612a90d-b875-4547-9b84-4b0d32085ac2:piper_description.urdf)

### mujoco launcher

- create ws
- create two pkg - piper, piper_description
- piper_description contains model files including urdf, xml, xacro ,meshes
- piper contains config (for connecting mujoco and ros2)  with launch files

Creating a workspace,packages & cloning packages 

```jsx
mkdir -p ~/muj_piper/src
cd muj_piper/src
ros2 pkg create --build-type ament_cmake piper  #contains launch,config files
ros2 pkg create --build-type ament_cmake piper_description  #contains xml,meshes,urdf
git clone -b humble https://github.com/moveit/mujoco_ros2_control.git
```

Edit piper_description pkg 

```jsx
cd ~/muj_piper/src
cd piper_description
#create 3 folder named - meshes, mujoco_model, urdf 
cd meshes  #keep .stl inside it 
cd ..
cd mujoco_model  #keep piper_description.xml file in it
cd ..
cd urdf  #keep piper.xacro , piper.ros2_control.xacro
cd ..

gedit CMakelists.txt 
# paste it inside

cmake_minimum_required(VERSION 3.8)
project(piper_description)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# Find dependencies
find_package(ament_cmake REQUIRED)
find_package(urdf REQUIRED)
find_package(xacro REQUIRED)
find_package(robot_state_publisher REQUIRED)
find_package(ros2_control REQUIRED)
find_package(ros2_controllers REQUIRED)
# Install directories
install(DIRECTORY
  meshes
  urdf
  mujoco_model
  DESTINATION share/${PROJECT_NAME}/
)
if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()
endif()
ament_package()

        
                     -----------------
gedit package.xml
#paste it inside

<?xml version="1.0"?>
<?xml-model href="http://download.ros.org/schema/package_format3.xsd" schematypens="http://www.w3.org/2001/XMLSchema"?>
<package format="3">
  <name>piper_description</name>
  <version>0.0.0</version>
  <description>Piper robot description package</description>
  <maintainer email="your_email@example.com">Your Name</maintainer>
  <license>Apache-2.0</license>

  <buildtool_depend>ament_cmake</buildtool_depend>

  <depend>urdf</depend>
  <depend>xacro</depend>
  <depend>robot_state_publisher</depend>
  <depend>joint_state_publisher</depend>
   <depend>force_torque_sensor_broadcaster</depend>
  <depend>joint_state_publisher_gui</depend>
  <depend>rviz2</depend>
  <depend>ros2_control</depend>
  <depend>ros2_controllers</depend>

  <export>
    <build_type>ament_cmake</build_type>
  </export>
</package>
```

Edit piper package

```jsx
cd ~/muj_piper/src
cd piper
# create two folders named config, launch 
cd config  #paste initial_positions.yaml  ,pipers_controllers_mujoco.yaml
cd ..
cd launch  #paste launch file inside it
cd ..

gedit CMakelists.txt
#paste inside it
cmake_minimum_required(VERSION 3.8)
project(piper)

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# Find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(std_msgs REQUIRED)
find_package(geometry_msgs REQUIRED)
find_package(sensor_msgs REQUIRED)
find_package(trajectory_msgs REQUIRED)
find_package(ros2_control REQUIRED)
find_package(ros2_controllers REQUIRED)
find_package(controller_manager REQUIRED)
find_package(joint_state_broadcaster REQUIRED)
find_package(joint_trajectory_controller REQUIRED)
find_package(mujoco_ros2_control REQUIRED)
find_package(piper_description REQUIRED)
find_package(robot_state_publisher REQUIRED)
find_package(xacro REQUIRED)

# Install launch files
install(DIRECTORY
  launch
  config
  DESTINATION share/${PROJECT_NAME}/
)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()

                 -----------
gedit package.xml 
#paste inside it
<?xml version="1.0"?>
<?xml-model href="http://download.ros.org/schema/package_format3.xsd" schematypens="http://www.w3.org/2001/XMLSchema"?>
<package format="3">
  <name>piper</name>
  <version>0.0.0</version>
  <description>Piper robot control package</description>
  <maintainer email="your_email@example.com">Your Name</maintainer>
  <license>Apache-2.0</license>

  <buildtool_depend>ament_cmake</buildtool_depend>

  <!-- Core ROS2 Control Dependencies -->
  <depend>rclcpp</depend>
  <depend>std_msgs</depend>
  <depend>geometry_msgs</depend>
  <depend>sensor_msgs</depend>
  <depend>trajectory_msgs</depend>
  
  <!-- ROS2 Control -->
  <depend>ros2_control</depend>
  <depend>ros2_controllers</depend>
  <depend>controller_manager</depend>
  <depend>joint_state_broadcaster</depend>
  <depend>joint_trajectory_controller</depend>
  <depend>arm_controller</depend>
  <depend>joint_state_publisher</depend>
   <depend>force_torque_sensor_broadcaster</depend>
  <!-- MuJoCo Integration -->
  <depend>mujoco_ros2_control</depend>
  
  <!-- Robot Description -->
  <depend>piper_description</depend>
  <depend>robot_state_publisher</depend>
  <depend>xacro</depend>
  
  <!-- Launch -->
  <depend>launch</depend>
  <depend>launch_ros</depend>

  <export>
    <build_type>ament_cmake</build_type>
  </export>
</package>
```

Build the workspace. 

```jsx
cd ~/muj_piper
colcon build --symlink-install
source install setup.bash 
ros2 launch piper piper.launch.py
```

### MOVEIT LAUNCH

Create moveit pkg using moveit setup assistant 

```jsx
#install moveit 

cd ~/muj_piper/src/piper_description
cd urdf   #place piper_description.xacro, piper_description.urdf
source install setup.bash  
ros2 launch moveit_setup_assistant setup_assistant
```

configure your robot 

```
1 . start screen - create new moveit config pkg 
                   select piper_description.xacro 
                   click load 
2. self collision - click generate collision matrix
3. virtual joints - add virtual joint 
                    give virtual joint name as virtual_joint
                    child link as base link #bottom link of your arm 
                    parent as world #always
                    joint state as fixed for arm
4. plannning groups - group name as arm 
                      kinematic solver as kdl plugin
                      group default planner as RRT
                      in add joints - click joint 1 -joint 6
                      save
5. robot pose - randam pose for arm 
6.end effector - if you have gripper modify this
7.passive joint - if your gripper is attacked to joint which will not move ,need to defined 
8. ros2_control urdf mode - no changes
9. ros2 controllers - click add controllers
10. moveit controllers- click add controller 
11. perception - no change 
12. launch files - no change
13. author info - name and email
14- config files - create a folder inside src as config
                   click generate pkg
exit moveit setup assistant.

after creating pkg , 
 navigate to config/ config/ moveit_controllers.yaml 
        --in that add :
        action_ns: follow_joint_trajectory  
        #if it is not there.# below  type: FollowJointTrajectory
        
cd ~/muj_piper
colcon build --symlink-install
```

### Launching  mujoco

```
terminal 1 : 

cd  ~/muj_piper
source install/setup.bash
ros2 launch piper piper.launch.py

terminal 2 :

cd  ~/muj_piper
source install/setup.bash
ros2 launch config demo.launch.py
```

```
**if simulation fails :**
check :
   ros2 param get /move_group use_sim_time # if it says false then 
   ros2 param set /move_group use_sim_time true 
   
   relaunch mujoco and moveit. 
```

```
commands lines to check process
 
 ros2 control list_controllers   
 ros2 control list_hardware_interfaces
 ros2 topic list
 ros2 node list
 ros2 topic echo /joint_states  #to check weather the joint values are available
```
