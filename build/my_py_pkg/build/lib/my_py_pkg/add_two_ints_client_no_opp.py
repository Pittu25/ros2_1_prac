#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from example_interfaces.srv import AddTwoInts
# class MyNode(Node):
#     def __init__(self):
#         super().__init__('my_node_name')  # Replace 'my_node_name' with your desired node name
#         self.get_logger().info('My node has started')

def main(args=None):
    rclpy.init(args=args)  # Initialize ROS 2
    node = Node("add_two_ints_client_no_oop")
    client = node.create_client(AddTwoInts, "add_two_ints")
    while not client.wait_for_service(1.0):
        node.get_logger().warn("waiting for add two innts server..") 
    
    
    request = AddTwoInts.Request()
    request.a = 3
    request.b = 8
    future = client.call_async(request)
    rclpy.spin_until_future_complete(node, future)
    respose = future.result()
    node.get_logger().info(f"Result of : {request.a} + {request.b} = {respose.sum}")
        # Create an instance of your node
      # Keep the node running
    rclpy.shutdown()  # Shutdown ROS 2 when done

if __name__ == '__main__':
    main()