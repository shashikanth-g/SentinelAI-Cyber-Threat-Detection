import pandas as pd
import numpy as np
from faker import Faker
from datetime import datetime, timedelta
import random

fake = Faker()
Faker.seed(42)
random.seed(42)

DEPARTMENTS = ["Engineering", "Finance", "HR", "Sales", "Admin"]
DEVICES = ["MacBook Pro", "Windows 11 PC", "iPhone 15", "Android Phone", "Linux Workstation"]
LOCATIONS = ["San Francisco, CA", "New York, NY", "London, UK", "Austin, TX", "Remote"]
SUSPICIOUS_LOCATIONS = ["Moscow, RU", "Beijing, CN", "Unknown VPN", "Lagos, NG", "Bucharest, RO"]

THREAT_TYPES = [
    "Insider Threat",
    "Credential Compromise",
    "Brute Force Attack",
    "Unauthorized Access",
    "Data Exfiltration Attempt",
    "Suspicious File Transfer",
    "Privilege Escalation",
]

SENSITIVE_FILES = [
    "payroll_2024.xlsx", "Q3_financials.csv", "employee_records.db",
    "source_code.zip", "customer_data.csv", "hr_salaries.xlsx",
    "api_keys.json", "database_backup.sql",
]

NORMAL_FILES = [
    "meeting_notes.docx", "presentation.pptx", "report.pdf",
    "project_plan.xlsx", "readme.md", "config.yaml",
]


def generate_employees(count=50):
    """Generate a DataFrame of realistic employees."""
    employees = []
    for i in range(count):
        emp = {
            "employee_id": f"EMP{1000 + i}",
            "name": fake.name(),
            "email": fake.company_email(),
            "department": random.choice(DEPARTMENTS),
            "job_title": fake.job(),
            "normal_location": random.choice(LOCATIONS),
            "normal_device": random.choice(DEVICES),
            "normal_hours_start": 9,
            "normal_hours_end": 18,
            "risk_score": 0,
            "threat_level": "SAFE",
            "status": random.choice(["Online", "Online", "Offline"]),
        }
        employees.append(emp)
    return pd.DataFrame(employees)


def generate_activities(employees_df, count=300):
    """Generate a DataFrame of activity logs with embedded risk data."""
    activities = []
    now = datetime.now()

    for _ in range(count):
        emp = employees_df.sample(1).iloc[0]
        is_suspicious = random.random() < 0.30  # 30 % anomalous
        hours_ago = random.randint(0, 168)
        ts = now - timedelta(hours=hours_ago, minutes=random.randint(0, 59))

        if is_suspicious:
            login_hour = random.choice([0, 1, 2, 3, 4, 22, 23])
            failed_logins = random.randint(3, 15)
            download_mb = random.randint(200, 2000)
            location = random.choice(SUSPICIOUS_LOCATIONS)
            device = random.choice(["Unknown Device", "Unknown Device", emp["normal_device"]])
            file_accessed = random.choice(SENSITIVE_FILES)
            threat_type = random.choice(THREAT_TYPES)
        else:
            login_hour = random.randint(8, 18)
            failed_logins = random.randint(0, 1)
            download_mb = random.randint(1, 80)
            location = emp["normal_location"]
            device = emp["normal_device"]
            file_accessed = random.choice(NORMAL_FILES)
            threat_type = "Normal Activity"

        # --- inline risk scoring ---
        risk = 0
        factors = []

        if login_hour in [22, 23, 0, 1, 2, 3, 4]:
            risk += 15
            factors.append("Midnight login")
        if failed_logins >= 3:
            pts = min(failed_logins * 3, 25)
            risk += pts
            factors.append(f"{failed_logins} failed attempts")
        if download_mb > 500:
            risk += 20
            factors.append(f"Large download ({download_mb} MB)")
        elif download_mb > 200:
            risk += 15
            factors.append(f"Unusual download ({download_mb} MB)")
        elif download_mb > 100:
            risk += 10
        if device != emp["normal_device"]:
            risk += 15
            factors.append("Unknown device")
        if location != emp["normal_location"]:
            risk += 15
            factors.append(f"Unusual location: {location}")
        sensitive_kw = ["payroll", "employee", "financial", "database", "api_keys", "salaries", "customer"]
        if any(k in file_accessed.lower() for k in sensitive_kw):
            risk += 10
            factors.append(f"Sensitive file: {file_accessed}")

        risk = min(risk, 100)
        if risk < 20:
            threat_level = "SAFE"
        elif risk < 35:
            threat_level = "LOW"
        elif risk < 60:
            threat_level = "MEDIUM"
        elif risk < 80:
            threat_level = "HIGH"
        else:
            threat_level = "CRITICAL"

        activities.append({
            "activity_id": fake.uuid4()[:8],
            "timestamp": ts,
            "employee_id": emp["employee_id"],
            "employee_name": emp["name"],
            "department": emp["department"],
            "login_hour": login_hour,
            "failed_logins": failed_logins,
            "download_size_mb": download_mb,
            "file_accessed": file_accessed,
            "device": device,
            "location": location,
            "ip_address": fake.ipv4(),
            "vpn_used": random.choice([True, False]),
            "threat_type": threat_type,
            "risk_score": risk,
            "threat_level": threat_level,
            "risk_factors": factors,
        })

    df = pd.DataFrame(activities).sort_values("timestamp", ascending=False).reset_index(drop=True)
    return df


def roll_up_employee_risk(employees_df, activities_df):
    """Update each employee's risk_score / threat_level from their activities."""
    emp = employees_df.copy()
    for idx, row in emp.iterrows():
        acts = activities_df[activities_df["employee_id"] == row["employee_id"]]
        if len(acts) == 0:
            continue
        max_risk = int(acts["risk_score"].max())
        avg_risk = int(acts["risk_score"].mean())
        # Use the higher of max and avg weighted toward max
        combined = int(max_risk * 0.6 + avg_risk * 0.4)
        combined = min(combined, 100)

        if combined < 20:
            lvl = "SAFE"
        elif combined < 35:
            lvl = "LOW"
        elif combined < 60:
            lvl = "MEDIUM"
        elif combined < 80:
            lvl = "HIGH"
        else:
            lvl = "CRITICAL"

        emp.at[idx, "risk_score"] = combined
        emp.at[idx, "threat_level"] = lvl
        if combined >= 60:
            emp.at[idx, "status"] = "Suspicious"
    return emp
