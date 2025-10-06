#!/usr/bin/env python3
import rospy
from std_msgs.msg import String

def calculator():
    rospy.init_node('calculator', anonymous=True)
    pub = rospy.Publisher('calc_result', String, queue_size=10)

    rospy.loginfo("Simple Calculator Node Started!")
    print("\n=== ROS Simple Calculator ===")
    print("Available operations: +, -, *, /")
    print("Press Ctrl+C to exit.\n")

    while not rospy.is_shutdown():
        try:
            a = float(input("Enter first number: "))
            op = input("Enter operator (+ - * /): ").strip()
            b = float(input("Enter second number: "))

            if op == '+':
                result = a + b
            elif op == '-':
                result = a - b
            elif op == '*':
                result = a * b
            elif op == '/':
                if b != 0:
                    result = a / b
                else:
                    result = "Error: Division by zero"
            else:
                result = "Invalid operator"

            msg = f"{a} {op} {b} = {result}"
            rospy.loginfo(msg)
            pub.publish(msg)

        except ValueError:
            rospy.logwarn("Invalid input. Please enter numbers only.")
        except rospy.ROSInterruptException:
            break

if __name__ == '__main__':
    try:
        calculator()
    except rospy.ROSInterruptException:
        pass
