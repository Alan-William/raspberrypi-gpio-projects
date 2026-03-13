#!/usr/bin/env python3
"""
双舵机同时驱动
舵机1 (GPIO17) + 舵机2 (GPIO27)
"""

from gpiozero import Servo
import time

print("🐾 双舵机驱动程序")
print("📍 舵机1: GPIO17")
print("📍 舵机2: GPIO27")
print("🔄 同步摆动: 0° ↔ 180°")
print("按 Ctrl+C 停止")
print("=" * 40)

# 创建两个舵机
servo1 = Servo(17, min_pulse_width=0.0005, max_pulse_width=0.0025)
servo2 = Servo(27, min_pulse_width=0.0005, max_pulse_width=0.0025)

cycle = 0
try:
    while True:
        cycle += 1
        print(f"\n🔄 第 {cycle} 轮 - 同步摆动")
        
        print("   → 都转到最左 (0°)")
        servo1.min()  # 0°
        servo2.min()  # 0°
        time.sleep(1)
        
        print("   → 都转到最右 (180°)")
        servo1.max()  # 180°
        servo2.max()  # 180°
        time.sleep(1)
        
except KeyboardInterrupt:
    print("\n\n🐾 停止双舵机")
    print("   都回到中位并释放")
    servo1.mid()
    servo2.mid()
    time.sleep(0.5)
    servo1.close()
    servo2.close()
    print("✅ 已停止")
