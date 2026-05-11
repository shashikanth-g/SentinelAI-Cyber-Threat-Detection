import random


def generate_threat_explanation(threat, employee):
    """Generate a contextual AI threat explanation from activity + employee data."""
    risk_score = threat.get("risk_score", 50)
    confidence = min(98, max(60, risk_score + random.randint(-5, 5)))

    threat_type = threat.get("threat_type", "Suspicious Activity")
    factors = threat.get("risk_factors", [])

    # Build explanation
    lines = ["**AI ANALYSIS:**\n"]

    if employee is not None:
        lines.append(
            f"{employee['name']} typically logs in "
            f"{employee['normal_hours_start']}:00 – {employee['normal_hours_end']}:00 "
            f"from {employee['normal_location']} on their {employee['normal_device']}.\n"
        )

    lines.append("**Detected Anomalies:**\n")
    if not factors:
        lines.append("- General deviation from behavioral baseline.\n")
    else:
        for f in factors:
            lines.append(f"- {f}\n")

    lines.append("\n**Conclusion:**\n")

    conclusions = {
        "Insider Threat": f"This pattern matches intentional data exfiltration by an authorized user ({confidence}% confidence). Immediate containment is recommended.",
        "Credential Compromise": f"Activity strongly indicates credential theft and account takeover ({confidence}% confidence). Lock the account and reset credentials immediately.",
        "Brute Force Attack": f"High volume of authentication failures indicates an automated brute force attack ({confidence}% confidence). Block the source IP.",
        "Data Exfiltration Attempt": f"Rapid mass file access and large data transfers suggest data staging for exfiltration ({confidence}% confidence).",
        "Unauthorized Access": f"Login from unauthorized location and time indicates unauthorized access ({confidence}% confidence).",
        "Suspicious File Transfer": f"Large file transfer to unrecognized destination detected ({confidence}% confidence).",
        "Privilege Escalation": f"Activity suggests an attempt to escalate privileges beyond authorized level ({confidence}% confidence).",
    }
    lines.append(conclusions.get(threat_type, f"Behavior deviates significantly from baseline ({confidence}% confidence). Investigation recommended."))

    return {
        "explanation": "\n".join(lines),
        "confidence": confidence,
        "threat_type": threat_type,
    }


def generate_recommendations(threat_level, risk_factors):
    """Generate priority-ordered security recommendations."""
    recs = []

    if threat_level == "CRITICAL":
        recs = [
            {"priority": "CRITICAL", "action": "Revoke all active sessions immediately", "reason": "High confidence of account compromise or active data exfiltration", "timeframe": "< 2 minutes"},
            {"priority": "CRITICAL", "action": "Force password reset", "reason": "Prevent further unauthorized access", "timeframe": "< 5 minutes"},
            {"priority": "URGENT", "action": "Contact employee to verify activity", "reason": "Confirm if activity was authorized", "timeframe": "< 15 minutes"},
            {"priority": "HIGH", "action": "Review all accessed files and downloads", "reason": "Determine scope of potential data breach", "timeframe": "< 30 minutes"},
            {"priority": "MEDIUM", "action": "Enable MFA for this account", "reason": "Prevent future credential attacks", "timeframe": "Within 1 hour"},
        ]
    elif threat_level == "HIGH":
        recs = [
            {"priority": "HIGH", "action": "Monitor employee activity closely", "reason": "Suspicious pattern detected that requires observation", "timeframe": "Immediate"},
            {"priority": "HIGH", "action": "Verify file access legitimacy", "reason": "Unusual file access pattern detected", "timeframe": "< 30 minutes"},
            {"priority": "MEDIUM", "action": "Request additional authentication", "reason": "Confirm user identity before allowing continued access", "timeframe": "< 1 hour"},
        ]
    elif threat_level == "MEDIUM":
        recs = [
            {"priority": "MEDIUM", "action": "Monitor activity for next 24 hours", "reason": "Anomaly may indicate early stage threat", "timeframe": "Continuous"},
            {"priority": "LOW", "action": "Review security awareness training", "reason": "Ensure employee follows security best practices", "timeframe": "This week"},
        ]
    else:
        recs = [
            {"priority": "LOW", "action": "Continue standard monitoring", "reason": "No immediate action required", "timeframe": "Ongoing"},
        ]

    return recs
