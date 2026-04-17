# My Robot — URDF + Gazebo Harmonic

## Что реализовано
- URDF: корпус + 2 колеса + caster + camera_link
- Diff-drive плагин — управление через /cmd_vel
- Запуск в Gazebo Harmonic одной командой
- Мир с препятствием (стена)

## Стек
ROS2 Jazzy · Gazebo Harmonic · URDF · Ubuntu 24.04

## Запуск
\`\`\`bash
colcon build --packages-select my_robot_description
source install/setup.bash
ros2 launch my_robot_description gazebo.launch.py
\`\`\`

## Управление
\`\`\`bash
ros2 run teleop_twist_keyboard teleop_twist_keyboard
\`\`\`
