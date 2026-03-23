import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class NumberCounterNode(Node):
    def __init__(self):
        super().__init__('number_counter_node')
        self.publisher_ = self.create_publisher(Int32, 'number', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)  # Call every 1 second
        self.count = 0

    def timer_callback(self):
        msg = Int32()
        msg.data = self.count
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: {self.count}')
        self.count += 1  # Increment the count

def main(args=None):
    rclpy.init(args=args)
    node = NumberCounterNode()
    rclpy.spin(node)
    rclpy.shutdown()

if __name__ == '__main__':
    main()