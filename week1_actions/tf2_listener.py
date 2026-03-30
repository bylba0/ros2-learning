import rclpy
from rclpy.node import Node
from tf2_ros import TransformListener, Buffer

class TF2Listener(Node):
    def __init__(self):
        super().__init__('tf2_listener')
        self.tf_buffer   = Buffer()
        self.tf_listener = TransformListener(self.tf_buffer, self)
        # Buffer накапливает историю трансформаций
        # Listener подписывается на /tf и /tf_static

        self.timer = self.create_timer(1.0, self.lookup)

    def lookup(self):
        try:
            trans = self.tf_buffer.lookup_transform(
                'base_link',    # куда хотим
                'camera_link',  # откуда
                rclpy.time.Time()
            )
            t = trans.transform.translation
            self.get_logger().info(
                f'Камера: x={t.x:.2f} y={t.y:.2f} z={t.z:.2f}')
        except Exception as e:
            self.get_logger().warn(f'Нет трансформации: {e}')


def main(args=None):
    rclpy.init(args=args)
    rclpy.spin(TF2Listener())


if __name__ == '__main__':
    main()
