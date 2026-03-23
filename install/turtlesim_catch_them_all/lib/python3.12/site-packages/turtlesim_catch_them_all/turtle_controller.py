#!/usr/bin/env python3
import math
import rclpy
from rclpy.node import Node
from turtlesim import msg
from turtlesim.msg import Pose
from geometry_msgs.msg import Twist
from my_robot_interfaces.msg import TurtleArray
from my_robot_interfaces.msg import Turtle
from my_robot_interfaces.srv import CatchTurtle
from functools import partial

class TurtleControllerNode(Node):
    def __init__(self):
        super().__init__('turtle_controller')  # Replace 'my_node_name' with your desired node name
        self.declare_parameter("catch_closest_turtle_first", True)

        self.catch_closest_turtle_first_ = self.get_parameter(
            "catch_closest_turtle_first").value
        self.turtle_to_catch:Turtle = None # Name of the turtle to catch
 # Flag to determine whether to catch the closest turtle first or not
        
        
        self.pose_:Pose = None #:Pose tells pose_ should contain a Pose message
        self.cmd_vel_publisher_ = self.create_publisher(Twist, "/turtle1/cmd_vel", 10)
        
        self.pose_subscriber_ = self.create_subscription(Pose,"/turtle1/pose", self.callback_pose, 10 )
        
        self.alive_turtles_subscriber_ = self.create_subscription(TurtleArray,"alive_turtles", self.callback_alive_turtles, 10 )
        self.catch_turtle_client_ = self.create_client(CatchTurtle, "catch_turtle")
        self.control_loop_timer_ = self.create_timer(0.01, self.control_loop)  # Control loop at 100 Hz


    def callback_pose(self, pose: Pose):
        self.pose_ = pose

    def callback_alive_turtles(self, msg: TurtleArray):
        if len(msg.turtles) > 0:
            if self.catch_closest_turtle_first_:
                closest_turtle = None
                closest_turtle_distance_ = None

                for turtle in msg.turtles:
                    dist_x = turtle.x - self.pose_.x
                    dist_y = turtle.y - self.pose_.y
                    distance = math.sqrt(dist_x**2 + dist_y**2)

                    if closest_turtle is None or distance < closest_turtle_distance_:
                        closest_turtle = turtle
                        closest_turtle_distance_ = distance

                self.turtle_to_catch = closest_turtle
                

        else:
            self.turtle_to_catch = msg.turtles[0]
            


        
    def control_loop(self):
        if self.pose_ == None or self.turtle_to_catch == None:    #We have to verify that we have a pos to continue 
            return
        
        dist_x = self.turtle_to_catch.x - self.pose_.x
        dist_y = self.turtle_to_catch.y - self.pose_.y
        distance = math.sqrt(dist_x**2 + dist_y**2)  #ptythogoras theorem to calculate distance 

        cmd = Twist()
        if distance >0.5: #tolerance in order to avoid infinite loop of trying to reach the target when we are already close enough
            #position 
            cmd.linear.x = 2* distance
            goal_theta = math.atan2(dist_y, dist_x) #atan2 gives the angle between the x-axis and the line connecting the origin to the point (dist_x, dist_y)
            diff = goal_theta - self.pose_.theta 
            if diff > math.pi:
                diff -= 2*math.pi  #we verify that the angle difference is between -pi and pi to avoid unnecessary rotation

            elif diff < -math.pi:
                diff += 2*math.pi

            cmd.angular.z = 6* diff  # Proportional control for angular velocity
        else:
            #target reached, stop the turtle
            cmd.linear.x = 0.0
            cmd.angular.z = 0.0
            self.call_catch_turtle_service(self.turtle_to_catch.name) #call the service to catch the turtle
            self.turtle_to_catch = None #reset the target turtle to catch



        self.cmd_vel_publisher_.publish(cmd)

    def call_catch_turtle_service(self, turtle_name):
        while not self.catch_turtle_client_.wait_for_service(timeout_sec=1.0):
            self.get_logger().error('Catch turtle service is not available')
            
        
        request = CatchTurtle.Request()
        request.name = turtle_name

        future = self.catch_turtle_client_.call_async(request)
        future.add_done_callback(partial(self.callback_call_catch_turtle_service, turtle_name=turtle_name))


    def callback_call_catch_turtle_service(self, future, turtle_name):
        response:CatchTurtle.Response = future.result()
        if not response.success:
            self.get_logger().info(f'Failed to catch turtle: {turtle_name}')
            
        


def main(args=None):
    rclpy.init(args=args)  # Initialize ROS 2
    node = TurtleControllerNode()  # Create an instance of your node
    rclpy.spin(node)  # Keep the node running
    rclpy.shutdown()  # Shutdown ROS 2 when done

if __name__ == '__main__':
    main()