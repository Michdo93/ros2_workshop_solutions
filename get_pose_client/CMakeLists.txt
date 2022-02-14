cmake_minimum_required(VERSION 3.5)
project(get_pose_client)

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
find_package(grasping_msgs REQUIRED)
find_package(rclcpp REQUIRED)
find_package(rclcpp_action REQUIRED)

add_executable(get_pose_client src/get_pose_client.cpp)
ament_target_dependencies(get_pose_client
  "rclcpp"
  "rclcpp_action"
  "grasping_msgs")

add_executable(get_pose_client_dimensions_filtered src/get_pose_client_dimensions_filtered.cpp)
ament_target_dependencies(get_pose_client_dimensions_filtered
  "rclcpp"
  "rclcpp_action"
  "grasping_msgs")
 
add_executable(get_pose_client_all_objects src/get_pose_client_all_objects.cpp)
ament_target_dependencies(get_pose_client_all_objects
  "rclcpp"
  "rclcpp_action"
  "grasping_msgs")
 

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

install(TARGETS
  get_pose_client
  get_pose_client_dimensions_filtered
  get_pose_client_all_objects
  DESTINATION lib/${PROJECT_NAME})

ament_package()