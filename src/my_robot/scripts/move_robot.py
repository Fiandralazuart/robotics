#!/usr/bin/env python3

import rospy
from geometry_msgs.msg import Twist

# twist digunakan untuk kontrol terhadap kecepatan robot
# dari fungsi linear dan angular

def move_robot():
    # pertama kita inisiasi node dengan nama dibawah
    rospy.init_node('move_robot')
    pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
    rate = rospy.Rate(10)

    move = Twist()
    rospy.loginfo("Robot is Moving...")

    # 🔹 Maju 3 detik
    move.linear.x = 0.5
    for _ in range(50):  
        pub.publish(move)
        rate.sleep()

    # 🔹 Mundur 2 detik
    move.angular.z = 0.5
    for _ in range(20):  # 2 detik
        pub.publish(move)
        rate.sleep()

    move.linear.x = 0.5
    for _ in range(30):  # 3 detik
        pub.publish(move)
        rate.sleep()


    # 🔹 Stop
    move.linear.x = 0.0
    move.angular.z = 0.0
    pub.publish(move)

if __name__ == '__main__':
    move_robot()
