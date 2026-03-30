import rclpy
from rclpy.node import Node
from rclpy.action import ActionClient
from example_interfaces.action import Fibonacci

class RobotActionClient(Node):
    def __init__(self):
        super().__init__('robot_action_client')
        self._client = ActionClient(self, Fibonacci, 'fibonacci')

    def send_goal(self, order):
        self.get_logger().info('Жду сервер...')
        self._client.wait_for_server()

        goal = Fibonacci.Goal()
        goal.order = order

        # send_goal_async — не блокирует поток
        self._future = self._client.send_goal_async(
            goal,
            feedback_callback=self.feedback_cb
        )
        self._future.add_done_callback(self.goal_response_cb)

    def feedback_cb(self, msg):
        # Каждый раз когда сервер шлёт прогресс
        self.get_logger().info(
            f'Прогресс: {msg.feedback.sequence}')

    def goal_response_cb(self, future):
        self._goal_handle = future.result()
        if not self._goal_handle.accepted:
            self.get_logger().warn('Цель отклонена!')
            return
        self.get_logger().info('Принято! Жду результат...')
        self._result_future = self._goal_handle.get_result_async()
        self._result_future.add_done_callback(self.result_cb)

    def result_cb(self, future):
        result = future.result().result
        self.get_logger().info(f'Готово: {result.sequence}')
        rclpy.shutdown()

    def cancel_goal(self):
        # Вызови это чтобы отменить задачу
        self._goal_handle.cancel_goal_async()


def main(args=None):
    rclpy.init(args=args)
    client = RobotActionClient()
    client.send_goal(5)
    rclpy.spin(client)


if __name__ == '__main__':
    main()
