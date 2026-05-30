# 🌡️ Smart Weather Monitoring System

A real-time weather monitoring system built with Raspberry Pi 4 and DHT11 sensor.

## Hardware Used
- Raspberry Pi 4 Model B (8GB RAM)
- DHT11 Temperature & Humidity Sensor

## Wiring
| DHT11 Pin | Raspberry Pi Pin |
|-----------|-----------------|
| VCC       | 3.3V (Pin 1)    |
| DATA      | GPIO4 (Pin 7)   |
| GND       | GND (Pin 6)     |

## Features
- Live temperature & humidity readings every 3 seconds
- Real-time charts in browser dashboard
- Comfort index classification
- Reading log with timestamps
- Alerts for high temperature (≥40°C) or humidity (≥85%)
- Accessible from any device on the same WiFi

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/smart-weather-monitor.git
cd smart-weather-monitor
python3 -m venv venv
source venv/bin/activate
pip install adafruit-circuitpython-dht flask flask-socketio
```

## Run

```bash
source venv/bin/activate
python3 weather_server.py
```

Then open `http://<your-pi-ip>:5000` in your browser.

## Libraries Used
- adafruit-circuitpython-dht
- Flask
- Flask-SocketIO
- Chart.js
