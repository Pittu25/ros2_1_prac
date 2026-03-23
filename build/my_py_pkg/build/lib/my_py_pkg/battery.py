#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from my_robot_interfaces.srv import SetLed  

class BatteryNode(Node):
    def __init__(self):
        super().__init__('my_node_name')  # Replace 'my_node_name' with your desired node name
        self.battery_state_ = "full"
        self.last_time_battery_state_changed_ = self.get_current_time_seconds()
        self.battery_timer_ = self.create_timer(0.1,self.check_battery_state)
        self.set_led_client_ = self.create_client(SetLed, "set_led")     #create a client to call the set_led service
        self.get_logger().info("Battery node has been started")



    def get_current_time_seconds(self):
        seconds , nanoseconds = self.get_clock().now().seconds_nanoseconds()
        return seconds + nanoseconds/1000000000.0 
           
        
    def check_battery_state(self):
        time_now = self.get_current_time_seconds()
        if self.battery_state_ == "full":
            if time_now - self.last_time_battery_state_changed_ > 4.0:
                self.battery_state_ = "empty"
                self.get_logger().info("Battery is empty charging..")
                self.callback_set_led(2,1)
                self.last_time_battery_state_changed_ = time_now

        elif self.battery_state_ == "empty":
            if time_now - self.last_time_battery_state_changed_ > 6.0:
                self.battery_state_ = "full"
                self.get_logger().info("Battery is full..")
                self.callback_set_led(2,0)
                self.last_time_battery_state_changed_ = time_now


    def callback_set_led(self, led_numeber, sate):
        while not self.set_led_client_.wait_for_service(timeout_sec=1.0):
            self.get_logger().info("set_led service not available, waiting again...")

        request = SetLed.Request()
        request.led_number = led_numeber
        request.state = sate

        future = self.set_led_client_.call_async(request)

    def callback_call_set_led(self, future):
        respsonse: SetLed.Response = future.result()
        if respsonse.success:
            self.get_logger().info("LED state set successfully")
        else:
            self.get_logger().info("Failed to set LED state")
    

def main(args=None):
    rclpy.init(args=args)  # Initialize ROS 2
    node = BatteryNode()  # Create an instance of your node
    rclpy.spin(node)  # Keep the node running
    rclpy.shutdown()  # Shutdown ROS 2 when done

if __name__ == '__main__':
    main()