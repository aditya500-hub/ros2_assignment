import rclpy
from rclpy.node import Node
from std_msgs.msg import String

class IntroductionPublisher(Node):
    def __init__(self):
        super().__init__('introduction')
        self.publisher_ = self.create_publisher(String, '/greetings', 10)
        timer_period = 0.2  # 5 Hz
        self.timer = self.create_timer(timer_period, self.timer_callback)

    def timer_callback(self):
        msg = String()
        msg.data = "Hello, I am Aditya. Nice to meet you."
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publishing: "{msg.data}"')

def main(args=None):
    rclpy.init(args=args)
    node = IntroductionPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
