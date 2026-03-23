#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts

class AddTwoIntsClient(Node):
    def __init__(self):
        super().__init__('add_two_ints_client')
        self.client_ = self.create_client(AddTwoInts, 'add_two_ints')  
       
    def call_add_two_ints(self,a,b):
        while not self.client_.wait_for_service(1.0):
            self.get_logger().warn("waiting for add two ints server...")

        request = AddTwoInts.Request()
        request.a = a
        request.b = b

        future = self.client_.call_async(request)
        future.add_done_callback(self.callback_add_two_ints)


    def callback_add_two_ints(self, future):
        response = future.result()
        self.get_logger().info(f"Result of AddTwoInts service = {response.sum}")





def main(args=None):
    rclpy.init(args=args)  # Initialize ROS 2
    node = AddTwoIntsClient()
    node.call_add_two_ints(3,8)  # Create an instance of your node
    rclpy.spin(node)  # Keep the node running
    rclpy.shutdown()  # Shutdown ROS 2 when done

if __name__ == '__main__':
    main()