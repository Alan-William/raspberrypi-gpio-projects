#!/usr/bin/env python3
"""
GPIO15 LED 闪烁程序
小爪 Claw 🐾 为 小顾同学 定制
"""

from gpiozero import LED
from signal import pause
import time

GPIO_PIN = 17  # 改用 GPIO17 (J8-11)，避免与串口冲突

# 创建 LED 对象
led = LED(GPIO_PIN)

print("=" * 40)
print("🐾 LED 闪烁程序启动")
print(f"📍 GPIO 引脚：GPIO{GPIO_PIN} (J8-11)")
print("💡 LED 将开始闪烁 (0.5 秒间隔)")
print("按 Ctrl+C 停止")
print("=" * 40)

blink_count = 0
try:
    while True:
        led.on()
        time.sleep(1)
        led.off()
        time.sleep(1)
        blink_count += 1
        print(f"✨ 闪烁次数：{blink_count}", end="\r")
except KeyboardInterrupt:
    print("\n\n🐾 程序已停止，LED 关闭")
    led.off()
