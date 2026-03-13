#!/usr/bin/env python3
"""
GPIO17 LED 呼吸灯程序
小爪 Claw 🐾 为 小顾同学 定制
"""

from gpiozero import PWMLED
import time
import math

GPIO_PIN = 17  # GPIO17 (J8-11)

# 创建 PWM LED 对象，支持亮度调节 (0.0 - 1.0)
led = PWMLED(GPIO_PIN)

print("=" * 40)
print("🐾 LED 呼吸灯程序启动")
print(f"📍 GPIO 引脚：GPIO{GPIO_PIN} (J8-11)")
print("💡 呼吸效果：渐亮 → 渐暗 → 循环")
print("⏱️  呼吸周期：约 4 秒")
print("按 Ctrl+C 停止")
print("=" * 40)

def breathe():
    """呼吸灯效果：完全熄灭并延长停留时间"""
    steps = 100  # 一个周期内的步数
    for i in range(steps):
        # 正弦波：完全熄灭 (0) 到最亮 (1)
        brightness = (math.sin(i / steps * math.pi) + 1) / 2  # 0.0 ~ 1.0
        led.value = brightness
        
        # 在亮度很低时增加停留时间，让熄灭更明显
        if brightness < 0.1:
            time.sleep(0.15)  # 熄灭时停留 150ms
        else:
            time.sleep(0.02)  # 正常速度 20ms
    
    # 额外增加完全熄灭的停留时间
    led.value = 0
    time.sleep(0.3)  # 额外熄灭 300ms

try:
    cycle_count = 0
    while True:
        breathe()
        cycle_count += 1
        print(f"🌬️  呼吸次数：{cycle_count}", end="\r")
except KeyboardInterrupt:
    print("\n\n🐾 程序已停止，LED 关闭")
    led.off()
    led.close()
