#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import rospy
from geometry_msgs.msg import Twist

def main():
    rospy.init_node('velocity_publisher', anonymous=True)
    pub = rospy.Publisher('/robot_velocity', Twist, queue_size=10)

    rate = rospy.Rate(10)  # 10Hz
    while not rospy.is_shutdown():
        msg = Twist()
        msg.linear.x = 0.5   # 前进速度
        msg.angular.z = 0.2  # 旋转速度
        pub.publish(msg)
        rospy.loginfo(f"发布速度: 线速度 {msg.linear.x}, 角速度 {msg.angular.z}")
        rate.sleep()

if __name__ == '__main__':
    main()
