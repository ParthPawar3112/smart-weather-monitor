import time
import threading
from datetime import datetime
import board
import adafruit_dht
from flask import Flask, render_template, jsonify
from flask_socketio import SocketIO, emit

DHT_SENSOR  = adafruit_dht.DHT11(board.D4)
INTERVAL    = 3
MAX_HISTORY = 20

app = Flask(__name__)
app.config["SECRET_KEY"] = "weather_secret_key"
socketio = SocketIO(app, cors_allowed_origins="*")

history = []
latest  = {"temperature": None, "humidity": None, "timestamp": None, "status": "Waiting..."}

def classify_comfort(temp, hum):
    if temp is None or hum is None:
        return "Unknown"
    if 20 <= temp <= 26 and 40 <= hum <= 60:
        return "Comfortable"
    elif temp > 35:
        return "Very Hot"
    elif temp > 28:
        return "Warm"
    elif temp < 15:
        return "Cold"
    elif hum > 70:
        return "Humid"
    elif hum < 30:
        return "Dry"
    else:
        return "Moderate"

def read_sensor():
    global latest, history
    while True:
        try:
            temperature = DHT_SENSOR.temperature
            humidity    = DHT_SENSOR.humidity
            now = datetime.now().strftime("%H:%M:%S")
            if humidity is not None and temperature is not None:
                temperature = round(float(temperature), 1)
                humidity    = round(float(humidity), 1)
                comfort     = classify_comfort(temperature, humidity)
                latest = {
                    "temperature": temperature,
                    "humidity":    humidity,
                    "timestamp":   now,
                    "comfort":     comfort,
                    "status":      "OK"
                }
                history.append({"time": now, "temperature": temperature, "humidity": humidity})
                if len(history) > MAX_HISTORY:
                    history.pop(0)
                print(f"[{now}] Temp: {temperature}°C  Humidity: {humidity}%")
            else:
                latest["status"]    = "Sensor returned None"
                latest["timestamp"] = now
        except RuntimeError as e:
            print(f"Sensor error: {e}")
        socketio.emit("sensor_update", {**latest, "history": history})
        time.sleep(INTERVAL)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/api/latest")
def api_latest():
    return jsonify({**latest, "history": history})

@socketio.on("connect")
def on_connect():
    emit("sensor_update", {**latest, "history": history})

if __name__ == "__main__":
    print("Starting Weather Monitor...")
    print("Open http://<your-pi-ip>:5000 in your browser")
    t = threading.Thread(target=read_sensor, daemon=True)
    t.start()
    socketio.run(app, host="0.0.0.0", port=5000, debug=False)
