
cmake_minimum_required(VERSION 3.20)
project(drone_telemetry)

set(CMAKE_CXX_STANDARD 20)
set(CMAKE_CXX_STANDARD_REQUIRED ON)

if(CMAKE_CXX_COMPILER_ID MATCHES "GNU|Clang")
    add_compile_options(
        -Wall
        -Wextra
        -Wpedantic
    )
endif()

# Dependencies
find_package(ament_cmake REQUIRED)
find_package(rclcpp REQUIRED)
find_package(std_msgs REQUIRED)

# Executable
add_executable(
    telemetry_publisher
    src/telemetry_publisher.cpp
)

# Link dependencies
target_link_libraries(
    telemetry_publisher
    PUBLIC
    rclcpp::rclcpp
    std_msgs::std_msgs
)

# Install executable
install(
    TARGETS telemetry_publisher
    DESTINATION lib/${PROJECT_NAME}
)

ament_package()
