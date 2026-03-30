import time
import rclpy
from rclpy.node import Node
from rclpy.action import ActionServer, CancelResponse, GoalResponse
from rclpy.executors import MultiThreadedExecutor
from rclpy.callback_groups import ReentrantCallbackGroup
from example_interfaces.action import Fibonacci

class RobotActionServer(Node):
    def __init__(self):
        super().__init__('robot_action_server')
        self._group = ReentrantCallbackGroup()
        # ReentrantCallbackGroup — можно обрабатывать
        # несколько целей одновременно

        self._server = ActionServer(
            self,
            Fibonacci,           # тип action
            'fibonacci',        # имя (как адрес топика)
            execute_callback=self.execute_cb,
            goal_callback=self.goal_cb,
            cancel_callback=self.cancel_cb,
            callback_group=self._group
        )
        self.get_logger().info('Сервер запущен!')

    def goal_cb(self, goal):
        # Принять или отклонить цель
        if goal.order <= 0:
            return GoalResponse.REJECT
        self.get_logger().info(f'Цель принята: order={goal.order}')
        return GoalResponse.ACCEPT

    def cancel_cb(self, goal_handle):
        # Разрешить отмену
        self.get_logger().info('Запрос на отмену!')
        return CancelResponse.ACCEPT

    async def execute_cb(self, goal_handle):
        feedback = Fibonacci.Feedback()
        sequence = [0, 1]

        for i in range(1, goal_handle.request.order):
            # Проверяем отмену на каждом шаге
            if goal_handle.is_cancel_requested:
                goal_handle.canceled()
                self.get_logger().info('Отменено!')
                return Fibonacci.Result()

            sequence.append(sequence[-1] + sequence[-2])
            feedback.sequence = sequence
            goal_handle.publish_feedback(feedback)
            self.get_logger().info(f'Прогресс: {sequence}')
            time.sleep(0.5)

        goal_handle.succeed()
        result = Fibonacci.Result()
        result.sequence = sequence
        return result


def main(args=None):
    rclpy.init(args=args)
    node = RobotActionServer()
    executor = MultiThreadedExecutor()
    # MultiThreadedExecutor нужен для ReentrantCallbackGroup
    executor.add_node(node)
    executor.spin()


if __name__ == '__main__':
    main()
