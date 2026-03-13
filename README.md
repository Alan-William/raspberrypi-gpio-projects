# 🍓 树莓派 GPIO 项目集

[![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)](https://www.python.org/)
[![Platform](https://img.shields.io/badge/Platform-Raspberry%20Pi%205-red.svg)](https://www.raspberrypi.com/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

> 基于 Raspberry Pi 5 的 GPIO 硬件控制项目集合
> 作者：Alan William | 小爪 Claw 🐾

---

## 📋 项目简介

本项目包含树莓派 GPIO 硬件控制的示例代码，使用 `gpiozero` 库实现简单的硬件交互。

### 🎯 适用硬件

- **开发板**: Raspberry Pi 5 (4GB/8GB)
- **摄像头**: 索尼 IMX219 (800万像素)
- **GPIO 库**: gpiozero
- **Python**: 3.9+

---

## 🚀 项目结构

```
raspberrypi/
├── led/                    # LED 控制项目
│   ├── blink_led.py       # LED 闪烁程序
│   └── breathe_led.py     # LED 呼吸灯效果
├── servo/                 # 舵机控制项目
│   ├── servo_control.py   # 双舵机控制
│   ├── servo_swing.py     # 舵机摆动测试
│   ├── servo_init.py      # 舵机初始化
│   └── ...
└── pinout_result.png      # GPIO 引脚图
```

---

## 💡 LED 项目

### 1. 闪烁 LED (blink_led.py)

**功能**: 让 LED 以 1 秒间隔闪烁

**硬件连接**:
- LED 正极 → GPIO17 (J8-11)
- LED 负极 → GND (通过 220Ω 电阻)

**运行**:
```bash
python3 led/blink_led.py
```

### 2. 呼吸灯 (breathe_led.py)

**功能**: LED 渐亮渐暗的呼吸效果

**特点**:
- 使用 PWM 实现亮度调节
- 正弦波平滑过渡
- 完全熄灭的停留效果

**运行**:
```bash
python3 led/breathe_led.py
```

---

## 🎯 舵机项目

### 1. 双舵机控制 (servo_control.py)

**功能**: 同时控制两个舵机

**硬件连接**:
- 舵机1 信号线 → GPIO17 (J8-11)
- 舵机2 信号线 → GPIO27 (J8-13)
- 电源线 → 5V / GND

**运行**:
```bash
python3 servo/servo_control.py
```

### 2. 舵机摆动测试 (servo_swing.py)

**功能**: 测试舵机左右摆动

**运行**:
```bash
python3 servo/servo_swing.py
```

### 3. 舵机初始化 (servo_init.py)

**功能**: 舵机归零和校准

**运行**:
```bash
python3 servo/servo_init.py
```

---

## 📷 摄像头项目

### 硬件信息

- **型号**: 索尼 IMX219
- **分辨率**: 800万像素 (3280×2464)
- **视场角**: 77°
- **接口**: MIPI-CSI (22pin FPC)
- **驱动**: libcamera / rpicam-still

### 拍照命令

```bash
# 拍摄照片 (180度旋转)
rpicam-still -o output.jpg --width 1920 --height 1080 --timeout 2000 --rotation 180
```

### Python 控制

见 `scripts/test_picamera2.py`

---

## 🔧 环境配置

### 1. 安装依赖

```bash
# 更新系统
sudo apt update && sudo apt upgrade -y

# 安装 gpiozero
sudo apt install python3-gpiozero

# 或 pip 安装
pip3 install gpiozero
```

### 2. 启用 GPIO

```bash
# 检查 GPIO 是否启用
raspi-config
# Interface Options → GPIO → Enable
```

### 3. 摄像头配置

```bash
# 启用摄像头接口
sudo raspi-config
# Interface Options → Camera → Enable

# 验证摄像头
libcamera-hello
```

---

## 📌 GPIO 引脚图

![GPIO Pinout](pinout_result.png)

**常用引脚**:
- GPIO17 (J8-11): LED / 舵机1
- GPIO27 (J8-13): 舵机2
- 5V (J8-02/04): 舵机电源
- GND (J8-06/09/14/20/25/30/34/39): 接地

---

## 🛠️ 硬件清单

| 组件 | 数量 | 说明 |
|------|------|------|
| Raspberry Pi 5 | 1 | 4GB 或 8GB 版本 |
| 索尼 IMX219 摄像头 | 1 | 800万像素 MIPI-CSI |
| 5mm LED | 若干 | 红色/绿色 |
| 220Ω 电阻 | 若干 | LED 限流 |
| SG90 舵机 | 2 | 9g 微型舵机 |
| 面包板 | 1 | 原型测试 |
| 杜邦线 | 若干 | 连接线缆 |

---

## ⚠️ 注意事项

1. **GPIO 电压**: 树莓派 GPIO 为 3.3V，不要直接连接 5V 设备
2. **舵机供电**: 舵机使用外部 5V 电源，信号线接 GPIO
3. **电流限制**: 单个 GPIO 引脚最大 16mA，总电流不超过 50mA
4. **摄像头**: 使用 `--rotation 180` 因为摄像头安装方向导致图像倒置

---

## 📚 参考资料

- [gpiozero 文档](https://gpiozero.readthedocs.io/)
- [Raspberry Pi GPIO 指南](https://www.raspberrypi.com/documentation/computers/raspberry-pi.html)
- [IMX219 摄像头模块](https://www.raspberrypi.com/documentation/accessories/camera.html)
- [libcamera 文档](https://libcamera.org/)

---

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

## 📄 许可

MIT License © 2026 Alan William

---

**作者**: [Alan William](https://github.com/Alan-William)  
**创建时间**: 2026-03  
**最后更新**: 2026-03-13
