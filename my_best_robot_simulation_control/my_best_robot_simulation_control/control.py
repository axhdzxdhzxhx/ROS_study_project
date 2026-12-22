import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from std_msgs.msg import Float64MultiArray

class Controller(Node):
    def __init__(self):
        super().__init__('controller')
        self.get_logger().info("Node started...")
        
        self.wheel_radius = 0.05
        self.wheel_separation = 0.18  

        self.subscription = self.create_subscription(
            Twist,
            '/cmd_vel',
            self.controller_callback,
            10
        )
            
        self.publisher = self.create_publisher(
            Float64MultiArray,
            '/velocity_controller/commands',
            10
        )

    def controller_callback(self, msg):
        v = msg.linear.x
        w = msg.angular.z
        
        v_left = (v - w * (self.wheel_separation / 2.0)) / self.wheel_radius
        v_right = (v + w * (self.wheel_separation / 2.0)) / self.wheel_radius
    
        command_msg = Float64MultiArray()
        command_msg.data = [v_left, v_right]
        
        self.publisher.publish(command_msg)
        self.get_logger().info(f'Send: Left={v_left:.2f}, Right={v_right:.2f}')

def main(args=None):
    rclpy.init(args=args)
    node = Controller()
    
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()