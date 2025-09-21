import json
import random
from datetime import datetime, timedelta

def generate_sensor_data(num_records=1000):
    """
    Generates a list of random sensor data records for electric scooters.
    Each record includes a status label based on predefined thresholds.
    """
    data = []
    start_time = datetime.now()
    for i in range(num_records):
        timestamp = start_time + timedelta(minutes=i)
        scooter_id = f"ES-{random.randint(100, 999)}"
        
        motor_temp = random.uniform(40.0, 95.0)
        battery_voltage = random.uniform(35.0, 52.0)
        vibration = random.uniform(0.5, 7.0)

        status = "OK"
        if motor_temp > 80 or battery_voltage < 40 or vibration > 5.0:
            status = "Critical"
        elif motor_temp > 65 or battery_voltage < 45 or vibration > 2.5:
            status = "Warning"
        
        record = {
            "timestamp": timestamp.isoformat(),
            "scooter_id": scooter_id,
            "motor_temp_c": round(motor_temp, 2),
            "battery_voltage_v": round(battery_voltage, 2),
            "vibration_ms2": round(vibration, 2),
            "status": status
        }
        data.append(record)
        
    return data

def save_data_to_json(data, filename="scooter_data.json"):
    """Saves the generated data to a JSON file."""
    with open(filename, 'w') as f:
        json.dump(data, f, indent=4)
        print(f"Data saved to {filename}")

if __name__ == "__main__":
    synthetic_data = generate_sensor_data()
    save_data_to_json(synthetic_data)