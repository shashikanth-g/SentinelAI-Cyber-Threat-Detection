def generate_recommendations(event):
    threat_level = event.get("threat_level", "LOW")
    threat_type = event.get("threat_type", "")
    
    recommendations = []
    
    if threat_level in ["CRITICAL", "HIGH"]:
        recommendations.append({
            'priority': 'CRITICAL',
            'action': 'Revoke all access tokens immediately',
            'reason': 'Account appears compromised or actively exfiltrating data',
            'estimated_time': '2 minutes',
            'impact': 'Prevents further unauthorized access or data loss'
        })
        
    if threat_type in ["Credential Compromise", "Brute Force Attack"]:
        recommendations.append({
            'priority': 'URGENT',
            'action': 'Force password reset and clear active sessions',
            'reason': 'Credentials have likely been exposed',
            'estimated_time': '5 minutes',
            'impact': 'Secures the account from current attackers'
        })
        
    if event.get("download_mb", 0) > 100:
        recommendations.append({
            'priority': 'HIGH',
            'action': 'Review accessed files and downloads',
            'reason': 'Determine exact scope of potential data breach',
            'estimated_time': '15-30 minutes',
            'impact': 'Identifies regulatory or intellectual property exposure'
        })
        
    recommendations.append({
        'priority': 'MEDIUM',
        'action': 'Contact employee to verify activity',
        'reason': 'Confirm if activity was authorized but unusual',
        'estimated_time': '5-10 minutes',
        'impact': 'Clarifies if threat is real or a false positive'
    })
    
    if threat_level in ["SAFE", "LOW"]:
        recommendations = [
            {
                'priority': 'LOW',
                'action': 'Monitor account for suspicious activity next 30 days',
                'reason': 'Ongoing vigilance for minor anomalies',
                'estimated_time': 'Continuous',
                'impact': 'Early detection of slow-burn attacks'
            }
        ]
        
    return recommendations
