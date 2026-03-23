#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from my_robot_interfaces.msg import HardwareStatus

class HardwareStatusPublisherNode(Node):
    def __init__(self):
        super().__init__('hardware_status_publisher')  # Replace 'my_node_name' with your desired node name
        self.hw_status_publisher =  self.create_publisher(HardwareStatus, 'hardware_status', 10)
        self.timer_ = self.create_timer(1.0,self.timer_callback)
        self.get_logger().info("Hw status publisher has been started")  # Timer to call the callback every second


    def timer_callback(self):
        msg = HardwareStatus()
        msg.temperature = 75.0  # Example temperature value
        msg.are_motors_ready = True
        msg.debug_message = "nothing Special"
        self.hw_status_publisher.publish(msg)
        


def main(args=None):
    rclpy.init(args=args)  # Initialize ROS 2
    node = HardwareStatusPublisherNode()  # Create an instance of your node
    rclpy.spin(node)  # Keep the node running
    rclpy.shutdown()  # Shutdown ROS 2 when done

if __name__ == '__main__':
    main() 