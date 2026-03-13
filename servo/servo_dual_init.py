#!/usr/bin/env python3
"""
双舵机初始化
将两个舵机都设置到相同角度（中位 90°）
"""

from gpiozero import Servo
import time

print("🐾 双舵机初始化")
print("📍 舵机1: GPIO17")
print("📍 舵机2: GPIO27")
print("🎯 目标角度: 中位 (90°)")
print("=" * 40)

# 创建两个舵机
servo1 = Servo(17, min_pulse_width=0.0005, max_pulse_width=0.0025)
servo2 = Servo(27, min_pulse_width=0.0005, max_pulse_width=0.0025)

print("\n🎯 正在初始化...")
print("   舵机1 → 中位")
servo1.mid()
print("   舵机2 → 中位")
servo2.mid()

print("\n✅ 初始化完成！")
print("   两个舵机都在中位 (90°)")
print("\n保持 3 秒...")

time.sleep(3)

# 释放舵机
servo1.close()
servo2.close()

print("🐾 舵机已释放，初始化结束")
print("\n现在两个舵机处于相同初始位置，可以进行后续操作")
