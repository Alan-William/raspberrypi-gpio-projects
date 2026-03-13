#!/usr/bin/env python3
"""
单舵机测试 - 舵机1 (GPIO17)
使用更稳定的参数
"""

from gpiozero import Servo
import time

print("🐾 单舵机测试 - 舵机1 (GPIO17)")
print("   如果抽搐，可能是电源不足，建议外接 5V 电源")
print("=" * 40)

# 创建舵机，调整脉冲宽度以适应不同舵机
# SG90 标准舵机: 0.5ms ~ 2.5ms 脉冲宽度
servo1 = Servo(17, min_pulse_width=0.0005, max_pulse_width=0.0025)

print("\n🎯 测试开始...")
print("   转到中位 (90°) - 保持 2 秒")
servo1.mid()
time.sleep(2)

print("   转到最左 (0°) - 保持 2 秒")
servo1.min()
time.sleep(2)

print("   转到最右 (180°) - 保持 2 秒")
servo1.max()
time.sleep(2)

print("   回到中位 (90°)")
servo1.mid()
time.sleep(1)

print("\n✅ 测试完成")
print("   保持中位，按 Ctrl+C 停止")

try:
    while True:
        time.sleep(1)
except KeyboardInterrupt:
    print("\n🐾 停止，释放舵机")
    servo1.close()
