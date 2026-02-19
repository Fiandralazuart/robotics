#!/usr/bin/env python3

import rospy
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan
import math

pub = None

def get_min_range(ranges):
    # fungsi ini digunakan untul validasi nilai dan mengambil jarak terdekat dari object
    valid = [r for r in ranges if not math.isinf(r) and not math.isnan(r)]
    if len(valid) == 0:
        return 10.0
    return min(valid)


def callback_scan(msg):
    move = Twist()

    ranges = msg.ranges
    total = len(ranges)

    # mengambil jarak didepan robot sebesar 15 derajat kiri dan kanan dari titik 0
    front = get_min_range(ranges[0:15] + ranges[-15:])

    # ambil jarak area kiri object
    left_index = total // 4
    left = get_min_range(ranges[left_index-10:left_index+10])

    # ambil jarak area kanan object
    right_index = (3 * total) // 4
    right = get_min_range(ranges[right_index-10:right_index+10])

    rospy.loginfo("Front: %.2f | Left: %.2f | Right: %.2f",
                front, left, right)

    if front < 0.8:
        move.linear.x = 0.0
        diff = left - right
        tol = 0.05

        if diff > tol:
            move.angular.z = 0.6
            rospy.logwarn("Obstacle! Belok kiri")
        elif diff < -tol:
            move.angular.z = -0.6
            rospy.logwarn("Obstacle! Belok kanan")
        else:
            move.angular.z = 0.0
            rospy.logwarn("Obstacle! Lurus karena kiri-kanan hampir sama")
    else:
        move.linear.x = 0.2
        move.angular.z = 0.0


    pub.publish(move)


def main():
    global pub
    rospy.init_node('smart_obstacle_avoidance')

    pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)
    rospy.Subscriber('/scan', LaserScan, callback_scan)

    rospy.loginfo("Smart obstacle avoidance aktif...")
    rospy.spin()


if __name__ == '__main__':
    main()
