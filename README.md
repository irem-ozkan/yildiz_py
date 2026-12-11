# ROS2 - Kaplumbağayla Yıldız Çizme

Bu projede ROS2 ve Turtlesim kullanılarak beş köşeli yıldız çizimi gerçekleştirilmiştir.

## Kullanılan Teknolojiler

- Ubuntu 22.04
- ROS2 Humble
- Python
- Turtlesim
- rclpy
- geometry_msgs
- std_srvs

## Projenin Çalışma Mantığı

Kaplumbağanın go_to_goal metodu ile (3.0, 3.0) noktasına ulaşması ve yönünün 0 dereceye ayarlanması sağlanmıştır. Çizim öncesinde /clear servisi kullanılarak ekran temizlenmiştir. Kaplumbağa 5 kez 4 birim ileri hareket ettirilmiş ve her hareket sonrasında 144 derece sola döndürülmüştür. Kenar uzunluğu değiştirilebilir parametre olarak tanımlanmıştır.

## Derleme

```bash
cd ~/ros2_ws
colcon build --packages-select yildiz_py
source install/setup.bash
```

## Çalıştırma

Birinci terminal:

```bash
source /opt/ros/humble/setup.bash
ros2 run turtlesim turtlesim_node
```

İkinci terminal:

```bash
cd ~/ros2_ws
source install/setup.bash
ros2 run yildiz_py yildiz
```

Kenar parametresi ile çalıştırma:

```bash
ros2 run yildiz_py yildiz --ros-args -p kenar:=3.0
```

## Ekran Görüntüleri

![Yıldız çizimi](ekran_goruntuleri/01_yildiz.png)

**Şekil 1.** Varsayılan kenar uzunluğu ile beş köşeli yıldız çizimi.

![Kenar parametresi](ekran_goruntuleri/02_kenar_parametresi.png)

**Şekil 2.** Kenar parametresi değiştirilerek gerçekleştirilen yıldız çizimi.
