import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from nav2_msgs.action import NavigateToPose
from geometry_msgs.msg import PoseStamped

class DeskNavigator(Node):

    def __init__(self):
        super().__init__('desk_navigator')

        self.client = ActionClient(self, NavigateToPose, 'navigate_to_pose')

        # Desk positions (tune if needed)
        self.locations = {
            "desk1": (-2.0, 2.0),
            "desk2": (-2.0,-2.0),
            "desk3": (0.0, -2.0),
            "desk4": (0.0, 2.0),
            "teacher": (-2.0, 0.0)
        }

        self.get_logger().info("Waiting for Nav2 server...")
        self.client.wait_for_server()
        self.get_logger().info("Nav2 Ready!")

        self.run()

    def send_goal(self, x, y, name):

        goal_msg = NavigateToPose.Goal()

        goal_msg.pose.header.frame_id = 'map'
        goal_msg.pose.header.stamp = self.get_clock().now().to_msg()

        goal_msg.pose.pose.position.x = float(x)
        goal_msg.pose.pose.position.y = float(y)
        goal_msg.pose.pose.orientation.w = 1.0

        self.get_logger().info(f"Sending goal → {name}")

        send_goal_future = self.client.send_goal_async(goal_msg)
        send_goal_future.add_done_callback(self.goal_response_callback)

    def goal_response_callback(self, future):
        goal_handle = future.result()

        if not goal_handle.accepted:
            self.get_logger().info("Goal rejected")
            return

        self.get_logger().info("Goal accepted")

        result_future = goal_handle.get_result_async()
        result_future.add_done_callback(self.result_callback)

    def result_callback(self, future):
        self.get_logger().info("Reached destination!")

    def run(self):
        while True:
            cmd = input("\nEnter location (desk1/desk2/desk3/desk4/teacher): ").strip().lower()

            if cmd in self.locations:
                x, y = self.locations[cmd]
                self.send_goal(x, y, cmd)
            else:
                print("Invalid command")

def main():
    rclpy.init()
    node = DeskNavigator()
    rclpy.spin(node)

if __name__ == '__main__':
    main()
