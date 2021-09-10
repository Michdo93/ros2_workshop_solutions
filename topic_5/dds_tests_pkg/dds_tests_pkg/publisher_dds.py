import rclpy
# import the ROS2 python libraries
from rclpy.node import Node
# import the Twist module from geometry_msgs interface
from std_msgs.msg import String

class PublisherDDS(Node):

    def __init__(self):
        # Here we have the class constructor
        # call super() in the constructor in order to initialize the Node object
        # the parameter we pass is the node name
        super().__init__('publisher_dds_obj')
        # create the publisher object
        # in this case the publisher will publish on /cmd_vel topic with a queue size of 1 message.
        self.publisher_ = self.create_publisher(String, '/dds_test', 1)
        # define the timer period for 0.5 seconds
        timer_period = 0.5
        # create a timer sending two parameters:
        # - the duration between 2 callbacks (0.5 seeconds)
        # - the timer function (timer_callback)
        self.timer = self.create_timer(timer_period, self.timer_callback)

    def timer_callback(self):
        # Here we have the callback method
        # create a Twist message
        msg = String()
        msg.data = "ID-7-Time-0000001"
        # Publish the message to the topic
        self.publisher_.publish(msg)
        # Display the message on the console
        self.get_logger().info('Publishing: "%s"' % msg)
            
def main(args=None):
    # initialize the ROS communication
    rclpy.init(args=args)
    # declare the node constructor
    publisher_dds_obj = PublisherDDS()
    # pause the program execution, waits for a request to kill the node (ctrl+c)
    rclpy.spin(publisher_dds_obj)
    # Explicity destroy the node
    publisher_dds_obj.destroy_node()
    # shutdown the ROS communication
    rclpy.shutdown()

if __name__ == '__main__':
    main()