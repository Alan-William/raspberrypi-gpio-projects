#!/usr/bin/env python3
"""
舵机最大幅度来回摆动
舵机1 (GPIO17) - 0° 到 180° 连续摆动
"""

from gpiozero import Servo
import time

print("🐾 舵机最大幅度摆动测试")
print("📍 舵机1: GPIO17")
print("🔄 摆动范围: 0° ↔ 180° (最大幅度)")
print("⏱️  摆动速度: 每位置停留 1 秒")
print("按 Ctrl+C 停止")
print("=" * 40)

# 创建舵机
servo1 = Servo(17, min_pulse_width=0.0005, max_pulse_width=0.0025)

cycle = 0
try:
    while True:
        cycle += 1
        print(f"\n🔄 第 {cycle} 轮摆动")
        
        print("   → 最左 (0°)")
        servo1.min()  # 0°
        time.sleep(1)
        
        print("   → 最右 (180°)")
        servo1.max()  # 180°
        time.sleep(1)
        
except KeyboardInterrupt:
    print("\n\n🐾 停止摆动")
    print("   回到中位并释放")
    servo1.mid()
    time.sleep(0.5)
    servo1.close()
    print("✅ 已停止")
