#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts   


class AddTwoIntsServerNode(Node):
    def __init__(self):
        super().__init__('add_two_ints_server')
        self.server_ = self.create_service(AddTwoInts,"add_two_ints", self.callback_add_two_ints)  # Replace 'my_node_name' with your desired node name
        self.get_logger().info('My node has started')


    def callback_add_two_ints(self, request:AddTwoInts, response:AddTwoInts.Response):
        response.sum = request.a + request.b
        self.get_logger().info(f'Request: a={request.a}, b={request.b}, Sum: {response.sum}')
        return response

def main(args=None):
    rclpy.init(args=args)  # Initialize ROS 2
    node = AddTwoIntsServerNode()  # Create an instance of your node
    rclpy.spin(node)  # Keep the node running
    rclpy.shutdown()  # Shutdown ROS 2 when done

if __name__ == '__main__':
    main()