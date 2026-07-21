import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from cv_bridge import CvBridge
import cv2


class ImageSubscriber(Node):
    def __init__(self):
        super().__init__('image_subscriber') # creates node image_subscriber

        self.bridge = CvBridge() # to convert ros img msg to openCV img

        self.subscription = self.create_subscription(
            Image,
            '/camera/image_raw', #topic to subscribe to 
            self.listener_callback,  #function to call when a new image is published to topic
            10 # queue size so ROS can queue up to 10 images if they are temp delayed
        )

        self.get_logger().info('Image subscriber node started.')

    def listener_callback(self, msg):
        try:
            self.get_logger().info('Received image frame')

            cv_image = self.bridge.imgmsg_to_cv2(
                msg,
                desired_encoding='bgr8'
            ) # converts ROS img message to openCV

            cv2.imshow('ROS 2 Image Viewer', cv_image) # opens/updates openCV window with latest frame recieved on topic subscribed to
            cv2.waitKey(1) # used to ipdate OpenVC GUI window

        except Exception as e:
            self.get_logger().error(f'Error displaying image: {e}')


def main(args=None):
    rclpy.init(args=args) # initiates ROS 2 Python system

    node = ImageSubscriber() # creates subscriber

    try:
        rclpy.spin(node) # keeps the node running and allows for callback, without it the program would start and end imediatly
    except KeyboardInterrupt:
        pass

    cv2.destroyAllWindows() #clean exit of OpenCV window on exit
    node.destroy_node() #destroys node on exit so theres no lingering processes
    rclpy.shutdown() #stops ROS 2 python system


if __name__ == '__main__':
    main()
