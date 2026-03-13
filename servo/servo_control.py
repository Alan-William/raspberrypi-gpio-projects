#!/usr/bin/env python3
"""
双舵机控制程序
小爪 Claw 🐾 为 小顾同学 定制
GPIO17 - 舵机1
GPIO27 - 舵机2
"""

from gpiozero import Servo
import time

# 创建舵机对象（使用默认后端）
servo1 = Servo(17)  # GPIO17
servo2 = Servo(27)  # GPIO27

print("=" * 40)
print("🐾 双舵机控制程序启动")
print("📍 舵机1: GPIO17 (J8-11)")
print("📍 舵机2: GPIO27 (J8-13)")
print("🎯 测试序列: 中位 → 左 → 右 → 中位")
print("按 Ctrl+C 停止")
print("=" * 40)

def test_servo1():
    """测试舵机1"""
    print("\n🎯 测试舵机1 (GPIO17)...")
    print("   中位 (90°)")
    servo1.mid()
    time.sleep(1)
    
    print("   左转 (0°)")
    servo1.min()
    time.sleep(1)
    
    print("   右转 (180°)")
    servo1.max()
    time.sleep(1)
    
    print("   回到中位")
    servo1.mid()
    time.sleep(1)

def test_servo2():
    """测试舵机2"""
    print("\n🎯 测试舵机2 (GPIO27)...")
    print("   中位 (90°)")
    servo2.mid()
    time.sleep(1)
    
    print("   左转 (0°)")
    servo2.min()
    time.sleep(1)
    
    print("   右转 (180°)")
    servo2.max()
    time.sleep(1)
    
    print("   回到中位")
    servo2.mid()
    time.sleep(1)

def test_both():
    """同时测试两个舵机"""
    print("\n🎯 同时测试两个舵机...")
    print("   都到中位")
    servo1.mid()
    servo2.mid()
    time.sleep(1)
    
    print("   都左转")
    servo1.min()
    servo2.min()
    time.sleep(1)
    
    print("   都右转")
    servo1.max()
    servo2.max()
    time.sleep(1)
    
    print("   回到中位")
    servo1.mid()
    servo2.mid()
    time.sleep(1)

def sweep_test():
    """平滑扫描测试"""
    print("\n🎯 平滑扫描测试...")
    for i in range(-10, 11):
        value = i / 10.0  # -1.0 到 1.0
        servo1.value = value
        servo2.value = -value  # 反向
        time.sleep(0.1)
    servo1.mid()
    servo2.mid()

try:
    # 先测试舵机1
    test_servo1()
    
    # 再测试舵机2
    test_servo2()
    
    # 同时测试
    test_both()
    
    # 平滑扫描
    sweep_test()
    
    print("\n✅ 测试完成！舵机回到中位")
    
    # 保持中位
    while True:
        time.sleep(1)
        
except KeyboardInterrupt:
    print("\n\n🐾 程序已停止")
    print("   舵机回到中位并释放")
    servo1.mid()
    servo2.mid()
    time.sleep(0.5)
    servo1.close()
    servo2.close()
