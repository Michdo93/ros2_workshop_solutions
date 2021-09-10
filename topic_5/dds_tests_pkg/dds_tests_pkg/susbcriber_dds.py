import rclpy
# import the ROS2 python libraries
from rclpy.node import Node
# import the LaserScan module from sensor_msgs interface
from std_msgs.msg import String
# import Quality of Service library, to set the correct profile and reliability in order to read sensor data.
from rclpy.qos import ReliabilityPolicy, QoSProfile

class SubscriberDDS(Node):

    def __init__(self):
        # Here we have the class constructor
        # call super() in the constructor in order to initialize the Node object
        # the parameter we pass is the node name
        super().__init__('susbcriber_dds_obj')
        # create the subscriber object
        self.subscriber= self.create_subscription(
            String,
            '/dds_test',
            self.listener_callback,
            QoSProfile(depth=10, reliability=ReliabilityPolicy.BEST_EFFORT)) #is the most used to read LaserScan data and some sensor data too.
        # prevent unused variable warning
        self.subscriber
        # define the variable to save the received info
        self.dds_test_data = 0
        

    def listener_callback(self, msg):
        # print the log info in the terminal
        
        self.get_logger().info('I receive: "%s"' % str(msg))
        # save the received data
        self.dds_test_data = msg.data
        # print the received data
        print(self.dds_test_data)
        
        
            
def main(args=None):
    # initialize the ROS communication
    rclpy.init(args=args)
    # declare the node constructor
    susbcriber_dds_obj = SubscriberDDS()
    # pause the program execution, waits for a request to kill the node (ctrl+c)
    rclpy.spin(susbcriber_dds_obj)
    # Explicity destroy the node
    susbcriber_dds_obj.destroy_node()
    # shutdown the ROS communication
    rclpy.shutdown()

if __name__ == '__main__':
    main()