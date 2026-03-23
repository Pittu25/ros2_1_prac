#!/usr/bin/env python3

import rclpy
from rclpy.node import Node
from turtlesim.srv import Spawn
from functools import partial
import random
import math
from turtlesim.srv import Kill
from my_robot_interfaces.msg import TurtleArray
from my_robot_interfaces.msg import Turtle
from my_robot_interfaces.srv import CatchTurtle

class TurtleSpawnerNode(Node):
    def __init__(self):
        super().__init__('turtle_spawner')  # Replace 'my_node_name' with your desired node name
        self.declare_parameter("turtle_name_prefix","turtle")
        self.declare_parameter("spawn_frequency",1.0)
        self.turtle_name_prefix = self.get_parameter("turtle_name_prefix").value
        self.spawn_frequency = self.get_parameter("spawn_frequency").value


      
        self.turtle_counter_ = 0
        self.alive_turtles_ = []  # List to keep track of alive turtles
        self.alive_turtles_publisher_ = self.create_publisher(TurtleArray, "alive_turtles", 10)
        
        
        
        self.spawn_client_ = self.create_client(Spawn, "/spawn")
        self.kill_client_ = self.create_client(Kill, "/kill")
        self.catch_turtle_service_ = self.create_service(CatchTurtle, "catch_turtle", self.callback_catch_turtle_service)
        self.spawn_turtle_timer_ = self.create_timer(1.0/self.spawn_frequency, self.spawn_new_turtle)  # Spawn a new turtle every 2 seconds
    
    def callback_catch_turtle_service(self, request: CatchTurtle.Request, response: CatchTurtle.Response):
        self.call_kill_service(request.name)
        response.success = True
        return response


    def publish_alive_turtles(self):
        msg = TurtleArray()
        msg.turtles = self.alive_turtles_
        self.alive_turtles_publisher_.publish(msg)

        


    def spawn_new_turtle(self):   # in these fubnction we will compute diff coordinates every time
        self.turtle_counter_ += 1
        name =  self.turtle_name_prefix + str(self.turtle_counter_)
        x = random.uniform(0.0, 11.0)  # Generate random x coordinate within the turtlesim window(flaot value between 0 and 11)
        y = random.uniform(0.0, 11.0)  # Generate random y coordinate within the turtlesim window
        theta = random.uniform(0.0, 2*math.pi)  # Generate random theta coordinate within the turtlesim window
        self.call_spawn_service(name, x, y, theta)

    def call_spawn_service(self, name: str,x: float, y: float, theta: float):
        while not self.spawn_client_.wait_for_service(timeout_sec=1.0):
            self.get_logger().error('Spawn service is not available')
            
        
        request = Spawn.Request()
        request.x = x
        request.y = y
        request.theta = theta
        request.name = name

        future = self.spawn_client_.call_async(request)
        future.add_done_callback(partial(self.callback_call_spawn_service, request=request))
        #This line registers a callback function that will run when the asynchronous service call finishes, while also passing the original request using partial().
    
    
    def callback_call_spawn_service(self, future,request: Spawn.Request):
        response =  future.result()
        if response.name != "":
            self.get_logger().info('Now alive turtle:'+ response.name)
            new_turtle = Turtle()
            new_turtle.name = response.name
            new_turtle.x = request.x
            new_turtle.y = request.y
            new_turtle.theta = request.theta
            self.alive_turtles_.append(new_turtle)
            self.publish_alive_turtles()

    def call_kill_service(self, turtle_name: str):
        while not self.kill_client_.wait_for_service(timeout_sec=1.0):
            self.get_logger().error('Kill service is not available')
            
        
        request = Kill.Request()
        request.name = turtle_name

        future = self.kill_client_.call_async(request)
        future.add_done_callback(partial(self.callback_call_kill_service, request=request, turtle_name=turtle_name))


    def callback_call_kill_service(self, future, request: Kill.Request, turtle_name: str):
        for (i, turtle) in enumerate(self.alive_turtles_):
            if turtle.name == turtle_name:
                del self.alive_turtles_[i]
                self.publish_alive_turtles()
                break




def main(args=None):
    rclpy.init(args=args)  # Initialize ROS 2
    node = TurtleSpawnerNode() # Create an instance of your node
    rclpy.spin(node)  # Keep the node running
    rclpy.shutdown()  # Shutdown ROS 2 when done

if __name__ == '__main__':
    main()