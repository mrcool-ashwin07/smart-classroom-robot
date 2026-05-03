Smart Classroom Robot (ROS2 + Nav2)

Overview

This project demonstrates an autonomous robot navigating inside a classroom environment using ROS2, Gazebo, and Nav2.

Features

- Custom classroom simulation
- SLAM-based mapping
- Autonomous navigation
- Desk-to-desk automation

Environment

- 4 walls
- 4 student desks
- 1 teacher desk
- TurtleBot3 robot with LiDAR

Requirements

- Ubuntu 22.04
- ROS2 Humble
- Gazebo

How to Run

1. Launch Gazebo

gazebo worlds/classroom.world -s libgazebo_ros_init.so -s libgazebo_ros_factory.so

2. Spawn Robot

ros2 run gazebo_ros spawn_entity.py \
-file /opt/ros/humble/share/turtlebot3_gazebo/models/turtlebot3_burger/model.sdf \
-entity turtlebot3

3. Start Navigation

ros2 launch turtlebot3_navigation2 navigation2.launch.py \
use_sim_time:=True \
map:=maps/smart_classroom_map.yaml

4. Run Automation

python3 scripts/final_auto_nav.py


Commands

- desk1
- desk2
- desk3
- desk4
- teacher

Working

Robot uses Nav2 for path planning and AMCL for localization.

Author

Ashwin Govindaraj