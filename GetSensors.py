import requests

url = "http://192.168.1.140:8123/api/states/sensor.sonoff_snzb_02wd_temperature"
headers = {
    "Authorization": "Bearer eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJpc3MiOiIyZjZlYzg4ODI5ZWM0MDA5Yjg3MzBlMmQyOTYwNTk5ZSIsImlhdCI6MTc2NDMzMzA0NCwiZXhwIjoyMDc5NjkzMDQ0fQ.2wVq0ushjJwgMMM4QwrTQfwnyhTYJqXUMW9VkvYPFsw",
    "Content-Type": "application/json",
}

response = requests.get(url, headers=headers)
print(response.json())
