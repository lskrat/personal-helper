import requests
import time
import uuid

BASE_URL = "http://127.0.0.1:8000/api/records"

# 2026-01-05
DATE = "2026-01-05"

# Data from user
# 1. Finance
finance_data = {
    "type": "FINANCE",
    "date": DATE,
    "value1": 200000.0, # Total Assets
    "value2": 0.0, # Market Value
    "note": "Initial Seed Data"
}

# 2. Weight (Converted to Jin)
weight_data = {
    "type": "WEIGHT",
    "date": DATE,
    "value1": 189.0, # 94.5 kg * 2
    "note": "Initial Seed Data"
}

# 3. BP AM
# Readings: 143-84, 150-84, 139-86
# Avg Sys: (143+150+139)/3 = 144
# Avg Dia: (84+84+86)/3 = 84.67 -> 85
bp_am_data = {
    "type": "BP_AM",
    "date": DATE,
    "value1": 144.0,
    "value2": 85.0,
    "note": "Initial Seed Data (Avg of 3)"
}

# 4. BP PM
# Readings: 132-84, 132-85, 129-85
# Avg Sys: (132+132+129)/3 = 131
# Avg Dia: (84+85+85)/3 = 84.67 -> 85
bp_pm_data = {
    "type": "BP_PM",
    "date": DATE,
    "value1": 131.0,
    "value2": 85.0,
    "note": "Initial Seed Data (Avg of 3)"
}

def seed():
    records = [finance_data, weight_data, bp_am_data, bp_pm_data]
    
    for record in records:
        try:
            # Add a small delay so timestamps are distinct for sorting logic
            time.sleep(0.1) 
            response = requests.post(BASE_URL, json=record)
            if response.status_code == 200:
                print(f"Successfully seeded {record['type']}: {response.json()}")
            else:
                print(f"Failed to seed {record['type']}: {response.text}")
        except Exception as e:
            print(f"Error seeding {record['type']}: {e}")

if __name__ == "__main__":
    seed()

