# 📡 Raspberry Pi Ultrasonic Distance Meter

Measure distance using HC-SR04 ultrasonic sensor and 
display results on 16x2 I2C LCD with zone alerts!

## 📋 Description
This project measures distance using HC-SR04 ultrasonic 
sensor connected to Raspberry Pi and displays the result 
on a 16x2 I2C LCD display with three zone alerts —
SAFE, WARNING and DANGER.

## ✨ Features
- 📏 Real-time distance measurement
- 🟢 SAFE zone — more than 30cm
- 🟡 WARNING zone — 10cm to 30cm
- 🔴 DANGER zone — less than 10cm
- 📟 LCD display with zone messages
- ⚡ Fast refresh in danger zone

## 🛠️ Hardware Required
- Raspberry Pi
- HC-SR04 Ultrasonic Sensor
- 16x2 I2C LCD Display (PCF8574)
- Jumper Wires
- Breadboard

## 📌 Pin Configuration
| Component | GPIO Pin | Physical Pin |
|-----------|----------|--------------|
| TRIG | GPIO 23 | Pin 16 |
| ECHO | GPIO 24 | Pin 18 |
| LCD SDA | GPIO 2 | Pin 3 |
| LCD SCL | GPIO 3 | Pin 5 |

## 🔰 Distance Zones
| Zone | Distance | Message |
|------|----------|---------|
| 🟢 SAFE | More than 30cm | All Clear! |
| 🟡 WARNING | 10cm to 30cm | Move Back! |
| 🔴 DANGER | Less than 10cm | TOO CLOSE! |

## 💻 Libraries Required
```bash
pip install RPi.GPIO RPLCD smbus2
```

## ▶️ How to Run
```bash
python3 ultrasonic_distance_meter.py
```

## 👨‍💻 Author
**C. P. Ravi**
Embedded Developer | Aislyn Technologies Pvt. Ltd.
📧 raviembedded3@gmail.com
🔗 [GitHub](https://github.com/raviembedded3-stack)
🔗 [LinkedIn](https://www.linkedin.com/in/cp-ravi-7716173b2)
