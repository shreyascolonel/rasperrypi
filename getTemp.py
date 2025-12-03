from gpiozero import CPUTemperature
import time
import requests

cpu = CPUTemperature()

def notify_high_temperature(temperature):
    """Hit API endpoint when temperature exceeds 60°C"""
    try:
        response = requests.post(
            "https://api.example.com/alert",
            json={"temperature": temperature, "status": "high"},
            timeout=5
        )
        print(f"API Alert sent: {response.status_code}")
    except Exception as e:
        print(f"Failed to send API alert: {e}")

while True:
    temp = cpu.temperature
    print(f"CPU Temperature: {temp:.2f}°C")
    
    if temp > 60:
        notify_high_temperature(temp)
    
    time.sleep(1) # Read temperature every second