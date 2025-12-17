import requests
import csv
import time
from datetime import datetime


# --------------------------
# CONFIGURATION
# --------------------------
HOST = "http://10.194.136.70"
HA_URL = HOST + ":8123/api/states/"  # Replace with your HA URL
print(HA_URL)
TOKEN = "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiIyZjZlYzg4ODI5ZWM0MDA5Yjg3MzBlMmQyOTYwNTk5ZSIsImlhdCI6MTc2NDMzMzA0NCwiZXhwIjoyMDc5NjkzMDQ0fQ.2wVq0ushjJwgMMM4QwrTQfwnyhTYJqXUMW9VkvYPFsw"            # Replace with your token


SENSORS = [
    "sensor.sonoff_s60zbtpf_potencia",
    "sensor.sonoff_snzb_02wd_temperature",
    "sensor.sonoff_snzb_02wd_humidity"
]


CSV_FILE = r"/home/adrien/Documents/sensors/tempAguilaFrigo.csv"
INTERVAL = 10  # seconds


HEADERS = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
}


# --------------------------
# INITIALIZE CSV FILE
# --------------------------
def fetch_sensor_data():
    data = {}
    for sensor in SENSORS:
        try:
            response = requests.get(HA_URL + sensor, headers=HEADERS, timeout=5)
            response.raise_for_status()
            sensor_json = response.json()
            
            # Get the 'state' and convert to float if possible
            state = sensor_json.get("state", None)
           
            try:
                state = float(state)
            except (TypeError, ValueError):
                state = None


            data[sensor.split('.')[-1]] = state


        except requests.exceptions.RequestException as e:
            print(f"Error fetching {sensor}: {e}")
            data[sensor.split('.')[-1]] = None


    return data


# -------------------------------
# MAIN LOOP / EXAMPLE USAGE
# -------------------------------
if __name__ == "__main__":
    import time


    # --------------------------
    # INITIALIZE CSV FILE
    # --------------------------
    headers = ["Minute", "Nominal", "Power", "Temperature", "Humidity"]


    with open(CSV_FILE, mode="w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)  # writes header row


    while True:
        sensor_data = fetch_sensor_data()
        print(sensor_data)
        # Append to CSV
        with open(CSV_FILE, mode="a", newline="") as f:
            writer = csv.writer(f)
            # Prepare row with timestamp
            timestamp = datetime.now().strftime("%H:%M")  # readable format
            row = [timestamp]
            row.append(700)
            for s in SENSORS:
                row.append(sensor_data.get(s.replace("sensor.",""), None))
            writer.writerow(row)
        time.sleep(INTERVAL)  # fetch every 60 seconds


        # Format the following CSV to give the values by minute ( If the values per minute are different, average them, keeping the decimal precision ) :
        # Analyse the following CSV of this microwave ( the power is the instantaneous power) : Minute,Power
        # it is not a problem to get sometimes an instantaneous power of more than 1100 W according to the properties/parameters of this microwave ?
        # explain why the magnetron cycles on and off (duty cycle regulation), since that’s exactly why you see alternating ~1100 W and ~0–20 W readings ?
        # Are inverter microwave better ? What I win to use it ?

