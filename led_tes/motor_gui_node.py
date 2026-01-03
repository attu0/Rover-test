import rclpy
from rclpy.node import Node
import serial
import time
import tkinter as tk
import threading

class MotorGuiNode(Node):

    def __init__(self):
        super().__init__('motor_gui_node')

        # Serial (same as LED test)
        self.ser = serial.Serial('/dev/ttyACM0', 115200, timeout=1)
        time.sleep(2)

        self.get_logger().info("Motor GUI Node started")

        # GUI thread
        gui_thread = threading.Thread(target=self.start_gui)
        gui_thread.daemon = True
        gui_thread.start()

    # ---- Serial Commands ----
    def forward(self):
        self.ser.write(b'F')
        self.get_logger().info("FORWARD")

    def backward(self):
        self.ser.write(b'B')
        self.get_logger().info("BACKWARD")

    def left(self):
        self.ser.write(b'L')
        self.get_logger().info("LEFT")

    def right(self):
        self.ser.write(b'R')
        self.get_logger().info("RIGHT")

    def stop(self):
        self.ser.write(b'S')
        self.get_logger().info("STOP")

    # ---- GUI ----
    def start_gui(self):
        root = tk.Tk()
        root.title("ROS2 Motor Control")

        root.geometry("300x300")

        btn_forward = tk.Button(
            root, text="FORWARD", font=("Arial", 14),
            bg="green", fg="white", command=self.forward
        )
        btn_forward.pack(pady=5)

        btn_left = tk.Button(
            root, text="LEFT", font=("Arial", 14),
            bg="blue", fg="white", command=self.left
        )
        btn_left.pack(pady=5)

        btn_right = tk.Button(
            root, text="RIGHT", font=("Arial", 14),
            bg="blue", fg="white", command=self.right
        )
        btn_right.pack(pady=5)

        btn_backward = tk.Button(
            root, text="BACKWARD", font=("Arial", 14),
            bg="orange", fg="white", command=self.backward
        )
        btn_backward.pack(pady=5)

        btn_stop = tk.Button(
            root, text="STOP", font=("Arial", 14),
            bg="red", fg="white", command=self.stop
        )
        btn_stop.pack(pady=10)

        root.mainloop()

    def destroy_node(self):
        self.ser.write(b'S')   # safety stop
        self.ser.close()
        super().destroy_node()

def main(args=None):
    rclpy.init(args=args)
    node = MotorGuiNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
