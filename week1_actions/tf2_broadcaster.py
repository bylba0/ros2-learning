import rclpy
from rclpy.node import Node
from tf2_ros import TransformBroadcaster
from geometry_msgs.msg import TransformStamped

class TF2Broadcaster(Node):
    def __init__(self):
        super().__init__('tf2_broadcaster')
        self.br = TransformBroadcaster(self)
        # Публикуем трансформацию каждые 100мс
        self.timer = self.create_timer(0.1, self.broadcast)

    def broadcast(self):
        t = TransformStamped()

        # Обязательно: временная метка
        t.header.stamp = self.get_clock().now().to_msg()

        # Связь: camera_link находится относительно base_link
        t.header.frame_id = 'base_link'    # родитель
        t.child_frame_id  = 'camera_link'  # дочерний

        # Позиция камеры относительно центра робота
        t.transform.translation.x = 0.1   # 10см вперёд
        t.transform.translation.y = 0.0
        t.transform.translation.z = 0.3   # 30см вверх

        # Поворот в quaternion. Без поворота = (0,0,0,1)
        t.transform.rotation.x = 0.0
        t.transform.rotation.y = 0.0
        t.transform.rotation.z = 0.0
        t.transform.rotation.w = 1.0

        self.br.sendTransform(t)


def main(args=None):
    rclpy.init(args=args)
    rclpy.spin(TF2Broadcaster())


if __name__ == '__main__':
    main()
