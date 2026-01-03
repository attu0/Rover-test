import rclpy
from rclpy.node import Node
import serial
import time
import tkinter as tk
import threading

class LedGuiNode(Node):

    def __init__(self):
        super().__init__('led_gui_node')

        # Serial
        self.ser = serial.Serial('/dev/ttyACM0', 9600, timeout=1)
        time.sleep(2)

        self.get_logger().info("LED GUI Node started")

        # Start GUI in separate thread
        gui_thread = threading.Thread(target=self.start_gui)
        gui_thread.daemon = True
        gui_thread.start()

    def send_on(self):
        self.ser.write(b'1')
        self.get_logger().info("LED ON")

    def send_off(self):
        self.ser.write(b'0')
        self.get_logger().info("LED OFF")

    def start_gui(self):
        root = tk.Tk()
        root.title("ROS2 LED Control")

        root.geometry("250x150")

        on_btn = tk.Button(
            root,
            text="LED ON",
            font=("Arial", 14),
            bg="green",
            fg="white",
            command=self.send_on
        )
        on_btn.pack(pady=10)

        off_btn = tk.Button(
            root,
            text="LED OFF",
            font=("Arial", 14),
            bg="red",
            fg="white",
            command=self.send_off
        )
        off_btn.pack(pady=10)

        root.mainloop()

    def destroy_node(self):
        self.ser.close()
        super().destroy_node()

def main(args=None):
    rclpy.init(args=args)
    node = LedGuiNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    finally:
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
