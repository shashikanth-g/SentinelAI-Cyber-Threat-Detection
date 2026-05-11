# App Settings
APP_NAME = "SentinelAI"
VERSION = "1.0.0"

# Mock Data Settings
NUM_EMPLOYEES = 50
NUM_ACTIVITIES = 500

# Live Feed Settings
REFRESH_RATE_SECONDS = 5

# Risk Thresholds
RISK_LEVELS = {
    "SAFE": (0, 20),
    "LOW": (20, 35),
    "MEDIUM": (35, 60),
    "HIGH": (60, 80),
    "CRITICAL": (80, 100)
}
