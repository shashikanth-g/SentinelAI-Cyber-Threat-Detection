import random
from datetime import datetime, timedelta
from utils.constants import THREAT_TYPES, FILE_TYPES, LOCATIONS

def generate_threat_event(employee, current_time=None):
    if current_time is None:
        current_time = datetime.now()
        
    scenario = random.choice(THREAT_TYPES)
    
    event = {
        "id": f"THR-{random.randint(1000, 9999)}",
        "timestamp": current_time,
        "employee_name": employee["name"],
        "employee_id": employee["id"],
        "department": employee["department"],
        "threat_type": scenario,
        "risk_score": 0, # Will be calculated
        "threat_level": "SAFE", # Will be calculated
        "status": "New",
        "is_critical": False,
        "location": random.choice(LOCATIONS),
        "device": "Unknown Device" if random.random() > 0.5 else employee["normal_device"]
    }
    
    # Configure specific scenario details
    if scenario == "Insider Threat":
        event["action"] = f"Downloaded {random.choice(FILE_TYPES)}"
        event["details"] = "Large file transfer to external drive detected."
        event["failed_logins"] = 0
        event["download_mb"] = random.randint(500, 2000)
        event["hour_of_day"] = random.choice([2, 3, 4, 23]) # midnight
    elif scenario == "Credential Compromise":
        event["action"] = "Multiple Failed Logins"
        event["details"] = "Followed by successful login from unusual location."
        event["failed_logins"] = random.randint(3, 10)
        event["download_mb"] = random.randint(0, 50)
        event["hour_of_day"] = current_time.hour
        event["location"] = "Moscow, RU" # unusual
    elif scenario == "Brute Force Attack":
        event["action"] = "Authentication Failure Burst"
        event["details"] = "15+ failed attempts in 5 minutes."
        event["failed_logins"] = random.randint(15, 50)
        event["download_mb"] = 0
        event["hour_of_day"] = current_time.hour
    elif scenario == "Data Exfiltration Attempt":
        event["action"] = "Mass File Access"
        event["details"] = f"Rapid access of {random.randint(100, 500)} sensitive files."
        event["failed_logins"] = 0
        event["download_mb"] = random.randint(1000, 5000)
        event["hour_of_day"] = current_time.hour
    else:
        event["action"] = "Suspicious Network Activity"
        event["details"] = "Deviation from baseline behavior."
        event["failed_logins"] = random.randint(0, 2)
        event["download_mb"] = random.randint(0, 200)
        event["hour_of_day"] = random.choice([22, 23, 0, 1, 2, 3, 4])
        
    return event
