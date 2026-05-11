def calculate_risk_score(event, employee):
    base_risk = 0
    factors = []
    
    # Factor 1: Login Time Anomaly (0-25 points)
    login_hour = event.get("hour_of_day", event["timestamp"].hour)
    if login_hour in [22, 23, 0, 1, 2, 3, 4]:
        base_risk += 15
        factors.append("Midnight/Unusual hour login (+15)")
    elif login_hour < employee["normal_hours"][0] or login_hour > employee["normal_hours"][1]:
        base_risk += 10
        factors.append("Outside normal working hours (+10)")
        
    # Factor 2: Failed Login Attempts (0-25 points)
    failed_attempts = event.get("failed_logins", 0)
    if failed_attempts >= 3:
        points = min(failed_attempts * 3, 25)
        base_risk += points
        factors.append(f"{failed_attempts} failed login attempts (+{points})")
        
    # Factor 3: Download Size (0-20 points)
    download_mb = event.get("download_mb", 0)
    if download_mb > 500:
        base_risk += 20
        factors.append(f"Large data transfer >500MB (+20)")
    elif download_mb > 200:
        base_risk += 15
        factors.append(f"Unusual data transfer >200MB (+15)")
    elif download_mb > 100:
        base_risk += 10
        factors.append(f"Data transfer >100MB (+10)")
        
    # Factor 4: Location Change (0-15 points)
    if event["location"] != employee["normal_location"]:
        if "," in event["location"] and "," in employee["normal_location"]:
            event_country = event["location"].split(",")[-1].strip()
            emp_country = employee["normal_location"].split(",")[-1].strip()
            if event_country != emp_country:
                base_risk += 15
                factors.append("Cross-border location change (+15)")
            else:
                base_risk += 8
                factors.append("Unusual city location (+8)")
        else:
            base_risk += 10
            factors.append("Unusual location (+10)")
            
    # Factor 5: Device Change (0-15 points)
    if event["device"] != employee["normal_device"]:
        base_risk += 15
        factors.append("Unrecognized device connection (+15)")
        
    # Final Normalization
    risk_percentage = min(base_risk, 100)
    
    # Classify
    if risk_percentage < 20: threat_level = "SAFE"
    elif risk_percentage < 35: threat_level = "LOW"
    elif risk_percentage < 60: threat_level = "MEDIUM"
    elif risk_percentage < 80: threat_level = "HIGH"
    else: threat_level = "CRITICAL"
    
    return {
        "risk_score": risk_percentage,
        "threat_level": threat_level,
        "factors": factors
    }
