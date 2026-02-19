#!/usr/bin/env python3


import rospy
from geometry_msgs.msg import Twist
from sensor_msgs.msg import LaserScan

pub = None

def callback_scan(msg):
    move = Twist()

    front = min(min(msg.ranges[0:15]),
                min(msg.ranges[-15:]))

    rospy.loginfo("Front: %.2f", front)

    if front < 0.8:
        move.linear.x = 0.0
        move.angular.z = 0.5
        rospy.logwarn("Obstacle! Belok...")
    else:
        move.linear.x = 0.15
        move.angular.z = 0.0

    pub.publish(move)



def main():
    global pub
    rospy.init_node('obstacle_avoidance')

    pub = rospy.Publisher('/cmd_vel', Twist, queue_size=10)

    rospy.Subscriber('/scan', LaserScan, callback_scan)

    rospy.loginfo("Node obstacle avoidance aktif...")
    rospy.spin()


if __name__ == '__main__':
    main()
