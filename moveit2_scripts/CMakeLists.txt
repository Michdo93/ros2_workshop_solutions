cmake_minimum_required(VERSION 3.5)
project(moveit2_scripts)

# Default to C99
if(NOT CMAKE_C_STANDARD)
  set(CMAKE_C_STANDARD 99)
endif()

# Default to C++14
if(NOT CMAKE_CXX_STANDARD)
  set(CMAKE_CXX_STANDARD 14)
endif()

if(CMAKE_COMPILER_IS_GNUCXX OR CMAKE_CXX_COMPILER_ID MATCHES "Clang")
  add_compile_options(-Wall -Wextra -Wpedantic)
endif()

# find dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(rclcpp_action REQUIRED)
find_package(moveit_core REQUIRED)
find_package(moveit_ros_planning REQUIRED)
find_package(moveit_ros_planning_interface REQUIRED)
find_package(interactive_markers REQUIRED)
find_package(rviz_visual_tools REQUIRED)
find_package(geometric_shapes REQUIRED)
find_package(control_msgs REQUIRED)
find_package(moveit_msgs REQUIRED)

if(BUILD_TESTING)
  find_package(ament_lint_auto REQUIRED)
  # the following line skips the linter which checks for copyrights
  # uncomment the line when a copyright and license is not present in all source files
  #set(ament_cmake_copyright_FOUND TRUE)
  # the following line skips cpplint (only works in a git repo)
  # uncomment the line when this package is not in a git repo
  #set(ament_cmake_cpplint_FOUND TRUE)
  ament_lint_auto_find_test_dependencies()
endif()

ament_package()

# Generate the executable
add_executable(test_trajectory
    src/test_trajectory.cpp)
target_include_directories(test_trajectory
    PUBLIC include)
ament_target_dependencies(test_trajectory
    ament_cmake
	rclcpp
	rclcpp_action
	moveit_core
	moveit_ros_planning_interface
	rviz_visual_tools
	interactive_markers
	moveit_ros_planning
	control_msgs)


add_executable(test_trajectory_executetraj
    src/test_trajectory_executetraj.cpp)
target_include_directories(test_trajectory_executetraj
    PUBLIC include)
ament_target_dependencies(test_trajectory_executetraj
    ament_cmake
	rclcpp
	rclcpp_action
	moveit_core
	moveit_ros_planning_interface
	rviz_visual_tools
	interactive_markers
	moveit_ros_planning
	control_msgs)



add_executable(test_trajectory2
    src/test_trajectory2.cpp)
target_include_directories(test_trajectory2
    PUBLIC include)
ament_target_dependencies(test_trajectory2
    ament_cmake
	rclcpp
	rclcpp_action
	moveit_core
	moveit_ros_planning_interface
	rviz_visual_tools
	interactive_markers
	moveit_ros_planning
	control_msgs)

add_executable(test_trajectory3
    src/test_trajectory3.cpp)
target_include_directories(test_trajectory3
    PUBLIC include)
ament_target_dependencies(test_trajectory3
    ament_cmake
	rclcpp
	rclcpp_action
	moveit_core
	moveit_ros_planning_interface
	rviz_visual_tools
	interactive_markers
	moveit_ros_planning
	control_msgs)

add_executable(pick_place
    src/pick_place.cpp)
target_include_directories(pick_place
    PUBLIC include)
ament_target_dependencies(pick_place
    ament_cmake
	rclcpp
	rclcpp_action
	moveit_core
	moveit_ros_planning_interface
	rviz_visual_tools
	interactive_markers
	moveit_ros_planning
	control_msgs)

find_package(grasping_msgs REQUIRED)

add_executable(pick_place_perception
    src/pick_place_perception.cpp)
target_include_directories(pick_place_perception
    PUBLIC include)
ament_target_dependencies(pick_place_perception
    ament_cmake
	rclcpp
	rclcpp_action
	moveit_core
	moveit_ros_planning_interface
	rviz_visual_tools
	interactive_markers
	moveit_ros_planning
	control_msgs
	grasping_msgs)

# Install the executable
install(TARGETS 
	test_trajectory
	test_trajectory_executetraj
	test_trajectory2
	test_trajectory3
	pick_place	
	pick_place_perception
    DESTINATION lib/${PROJECT_NAME}
)

# Install the launch file
install(DIRECTORY 
	launch
    DESTINATION share/${PROJECT_NAME}
)




