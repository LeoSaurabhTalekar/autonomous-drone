
#include <chrono>
#include <cstdint>
#include <memory>
#include <string>

#include "rclcpp/rclcpp.hpp"
#include "std_msgs/msg/string.hpp"

using namespace std::chrono_literals;

class TelemetryPublisher : public rclcpp::Node
{
public:
    TelemetryPublisher()
        : Node("telemetry_publisher")
    {
        publisher_ =
            this->create_publisher<std_msgs::msg::String>(
                "/drone/telemetry/mock", 10);

        timer_ = this->create_wall_timer(
            1000ms,
            [this]() { publishTelemetry(); });

        RCLCPP_INFO(
            this->get_logger(),
            "Telemetry publisher initialized");
    }

private:
    void publishTelemetry()
    {
        std_msgs::msg::String message;

        message.data =
            "MOCK | Sequence: " +
            std::to_string(sequence_++) +
            " | Battery: 95%" +
            " | Altitude: 0.0 m" +
            " | Flight Mode: STANDBY";

        publisher_->publish(message);

        RCLCPP_INFO(
            this->get_logger(),
            "%s",
            message.data.c_str());
    }

    rclcpp::Publisher<
        std_msgs::msg::String>::SharedPtr publisher_;

    rclcpp::TimerBase::SharedPtr timer_;

    std::uint64_t sequence_{0};
};

int main(int argc, char **argv)
{
    rclcpp::init(argc, argv);

    auto node =
        std::make_shared<TelemetryPublisher>();

    rclcpp::spin(node);

    rclcpp::shutdown();

    return 0;
}
