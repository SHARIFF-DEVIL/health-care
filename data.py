import pandas as pd
import random
from datetime import datetime, timedelta

# --- Generate users.csv ---
users_data = [
    {"username": "admin", "password": "admin123", "role": "admin", "patient_id": ""},
    {"username": "doc1", "password": "doc123", "role": "doctor", "patient_id": ""},
    {"username": "pat1", "password": "pat123", "role": "patient", "patient_id": "P001"},
    {"username": "pat2", "password": "pat234", "role": "patient", "patient_id": "P002"},
    {"username": "pat3", "password": "pat345", "role": "patient", "patient_id": "P003"}
]
users_df = pd.DataFrame(users_data)

# --- Generate transactions.csv ---
actions = ["Record Created", "Data Accessed", "Data Updated", "Insurance Claimed", "Prescription Issued"]
locations = ["Delhi", "Mumbai", "Chennai", "Bangalore"]
transaction_data = []

for i in range(1, 21):
    patient_id = f"P00{random.randint(1, 3)}"
    action = random.choice(actions)
    timestamp = datetime.now() - timedelta(days=random.randint(0, 30), hours=random.randint(0, 23))
    verified = random.choice(["True", "False"])
    location = random.choice(locations)
    transaction_data.append({
        "Transaction ID": f"TX{i:03}",
        "Patient ID": patient_id,
        "Action": action,
        "Timestamp": timestamp.strftime("%Y-%m-%d %H:%M:%S"),
        "Verified": verified,
        "Location": location
    })
transactions_df = pd.DataFrame(transaction_data)

# --- Generate vitals.csv ---
names = {"P001": "John", "P002": "Alice", "P003": "Ravi"}
vitals_data = []

for pid, name in names.items():
    hr = random.randint(60, 100)
    bp_systolic = random.randint(110, 140)
    bp_diastolic = random.randint(70, 90)
    bp = f"{bp_systolic}/{bp_diastolic}"
    last_checked = datetime.now() - timedelta(minutes=random.randint(0, 120))
    vitals_data.append({
        "Patient ID": pid,
        "Name": name,
        "HR": hr,
        "BP": bp,
        "Last Checked": last_checked.strftime("%Y-%m-%d %H:%M:%S")
    })
vitals_df = pd.DataFrame(vitals_data)

# --- Save all to CSV ---
users_df.to_csv("data/users.csv", index=False)
transactions_df.to_csv("data/transactions.csv", index=False)
vitals_df.to_csv("data/vitals.csv", index=False)

print("✅ All CSV files generated in 'data/' folder.")
