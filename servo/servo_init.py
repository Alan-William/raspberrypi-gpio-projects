#!/usr/bin/env python3
"""
舵机初始化程序
将两个舵机都设置到中位 (90°)
"""

from gpiozero import Servo
import time

print("🐾 舵机初始化中...")
print("   将两个舵机都设置到中位 (90°)")

# 创建舵机对象
servo1 = Servo(17)  # GPIO17
servo2 = Servo(27)  # GPIO27

# 设置到中位
servo1.mid()
servo2.mid()

print("✅ 初始化完成！")
print("   舵机1 (GPIO17): 中位")
print("   舵机2 (GPIO27): 中位")
print("\n保持中位 3 秒后释放...")

time.sleep(3)

# 释放舵机（停止发送 PWM 信号）
servo1.close()
servo2.close()

print("🐾 舵机已释放，初始化结束")
