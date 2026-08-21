# 🛡️ SENTINEL AI

### Autonomous Cyber Threat Detection & Intelligence Platform

> **See the threat. Understand the behavior. Investigate the breach.**

SentinelAI is an AI-powered cybersecurity intelligence platform designed to transform raw security activity into an interactive **Security Operations Center (SOC)** experience.

It combines **behavioral threat analysis, identity risk scoring, real-time monitoring, forensic investigation, attack simulation, and tactical visualization** into a unified command interface.

Instead of presenting security information as disconnected logs and alerts, SentinelAI creates an interactive security environment where threats evolve, risk propagates, and investigators can trace the context behind suspicious behavior.

---

## ⚡ What SentinelAI Does

```text
                  SECURITY EVENTS
                         │
                         ▼
                ┌─────────────────┐
                │     MONITOR     │
                │  Live Activity  │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │     ANALYZE     │
                │ AI Behavioral   │
                │    Detection    │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │      SCORE      │
                │ Identity Risk   │
                │ Threat Level    │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │   INVESTIGATE   │
                │    Forensics    │
                │  Attack Chain   │
                └────────┬────────┘
                         │
                         ▼
                ┌─────────────────┐
                │     RESPOND     │
                │ Recommendations │
                │   Mitigation    │
                └─────────────────┘
````

The platform is designed around a complete security intelligence workflow:

**Monitor → Detect → Analyze → Score → Investigate → Respond**

---

# 🎯 Why SentinelAI?

Traditional security dashboards can overwhelm analysts with large volumes of alerts, logs, and disconnected events.

SentinelAI focuses on the **story behind the alert**.

It attempts to answer:

* 👤 **Who** is behaving abnormally?
* 🔍 **What** changed?
* 🧠 **Why** is the activity suspicious?
* 🌍 **Where** did the activity originate?
* 🕸️ **How** is the threat propagating?
* 🚨 **What** should an analyst investigate next?

The goal is to move from isolated security alerts toward **context-driven security intelligence**.

---

# 🧠 Core Capabilities

## 🔴 Behavioral Threat Detection

SentinelAI analyzes simulated security activity and identifies suspicious behavioral patterns such as:

* Impossible travel
* Unusual login activity
* Data exfiltration
* Privilege escalation
* Session anomalies
* Device inconsistencies
* Abnormal access patterns

The behavioral analysis layer is separated from the presentation layer, allowing detection logic to evolve independently from the user interface.

---

## 👤 Identity Intelligence

Every monitored employee is treated as a security identity node.

The platform tracks behavioral context including:

```text
Identity
 ├── Known Devices
 ├── Typical Locations
 ├── Security History
 ├── Current Activity
 └── Trust / Risk Score
```

This allows the platform to move from:

> "An unusual login occurred."

toward:

> "This identity has deviated significantly from its normal behavioral baseline."

---

## 📡 Live Threat Monitoring

The Command Center continuously updates the security state of the simulated environment.

The monitoring interface includes:

* Live threat feed
* Severity indicators
* Active threat counts
* Security posture
* Network activity
* Threat status changes
* Real-time UI refresh

The application uses Streamlit's autorefresh functionality to provide the live monitoring experience.

---

## 🛰️ Tactical Threat Visualization

SentinelAI is designed as an operational security interface rather than a conventional analytics dashboard.

The visualization layer provides:

* Tactical radar
* Threat hotspots
* Global activity visualization
* Attack trajectories
* Threat clusters
* Network intelligence views

**Plotly** powers the data visualization layer while custom styling creates the HUD-style SOC experience.

---

## 🔎 Forensic Investigation

When an identity becomes high-risk, investigators can perform deeper analysis.

The forensic workflow reconstructs available incident context and presents it as a structured investigation:

```text
IDENTITY
   │
   ▼
SUSPICIOUS EVENT
   │
   ▼
TIMELINE
   │
   ▼
ACCESS ACTIVITY
   │
   ▼
ANOMALY DETECTION
   │
   ▼
THREAT EXPLANATION
```

This transforms raw security events into an understandable incident narrative.

---

## ⚔️ Attack Simulation

SentinelAI includes an attack simulation environment for demonstrating how the security system responds to synthetic attack scenarios.

Simulation scenarios can represent:

* Malware injection
* Ransomware activity
* Suspicious privilege escalation
* Abnormal access
* Compromised identities

This makes the platform useful for **cybersecurity demonstrations, defensive experimentation, and security visualization**.

---

## 🧮 Risk Scoring Engine

The dedicated `risk_engine` module provides the scoring layer used to evaluate security risk.

Conceptually:

```text
                    BEHAVIOR
                       │
        ┌──────────────┼──────────────┐
        │              │              │
        ▼              ▼              ▼
 Location          Device          Access
 Anomaly           Anomaly         Anomaly
        │              │              │
        └──────────────┼──────────────┘
                       │
                       ▼
                ┌─────────────┐
                │ RISK ENGINE │
                └──────┬──────┘
                       │
                       ▼
                RISK ASSESSMENT
```

Different behavioral signals contribute to a unified security assessment.

---

# 🖥️ SOC Command Center

SentinelAI is divided into focused security workspaces.

| Workspace            | Purpose                            |
| -------------------- | ---------------------------------- |
| 🛰️ Dashboard        | Real-time SOC overview             |
| 🚨 Threats           | Monitor and inspect active threats |
| 👤 Employees         | Analyze identity behavior          |
| 🔎 Investigation     | Perform forensic analysis          |
| 📊 Analytics         | Explore security patterns          |
| ⚔️ Attack Simulation | Simulate attack scenarios          |

These workspaces form the primary operational interface of the platform.

---

# 🏗️ Architecture

```text
                         ┌─────────────────────────┐
                         │      STREAMLIT UI       │
                         │                         │
                         │  Dashboard              │
                         │  Threats                │
                         │  Employees              │
                         │  Investigation          │
                         │  Analytics              │
                         │  Attack Simulation      │
                         └────────────┬────────────┘
                                      │
                                      ▼
                         ┌─────────────────────────┐
                         │    APPLICATION LAYER    │
                         │                         │
                         │  Components             │
                         │  Authentication         │
                         │  Recommendations        │
                         │  Session State          │
                         └────────────┬────────────┘
                                      │
                   ┌──────────────────┼──────────────────┐
                   │                  │                  │
                   ▼                  ▼                  ▼
          ┌────────────────┐  ┌────────────────┐  ┌────────────────┐
          │  AI ANALYSIS   │  │  RISK ENGINE   │  │   MOCK DATA    │
          │                │  │                │  │                │
          │ Threat         │  │ Risk Scoring   │  │ Security       │
          │ Analyzer       │  │                │  │ Events         │
          └────────────────┘  └────────────────┘  └────────────────┘
                   │                  │                  │
                   └──────────────────┼──────────────────┘
                                      │
                                      ▼
                         ┌─────────────────────────┐
                         │ SECURITY INTELLIGENCE   │
                         │                         │
                         │ Threats                 │
                         │ Identity Risk           │
                         │ Incident Context        │
                         │ Recommendations         │
                         └─────────────────────────┘
```

---

# 📂 Project Structure

```text
SentinelAI-Cyber-Threat-Detection/
│
├── ai_analysis/
│   ├── __init__.py
│   └── threat_analyzer.py
│
├── authentication/
│
├── components/
│   ├── kpi_card.py
│   ├── sidebar.py
│   └── threat_card.py
│
├── config/
│
├── mock_data/
│
├── pages/
│   ├── 1_dashboard.py
│   ├── 2_threats.py
│   ├── 3_employees.py
│   ├── 4_investigation.py
│   ├── 5_analytics.py
│   └── 6_attack_sim.py
│
├── recommendations/
│
├── risk_engine/
│   ├── __init__.py
│   └── scorer.py
│
├── styles/
│
├── utils/
│
├── app.py
├── requirements.txt
└── PROJECT_OVERVIEW.txt
```

The project separates:

* AI analysis
* Risk scoring
* UI components
* Authentication
* Application pages
* Recommendations
* Styling
* Utilities

This modular structure allows individual security intelligence components to evolve independently.

---

# 🛠️ Technology Stack

| Technology                   | Role                      |
| ---------------------------- | ------------------------- |
| 🐍 **Python**                | Core application          |
| 🎛️ **Streamlit**            | Interactive SOC interface |
| 📊 **Plotly**                | Security visualization    |
| 🐼 **Pandas**                | Data processing           |
| 🔢 **NumPy**                 | Numerical analysis        |
| 🧪 **Faker**                 | Synthetic security data   |
| 🔄 **Streamlit Autorefresh** | Live monitoring           |

---

# 🔐 Detection Scenarios

SentinelAI is designed around realistic security behavior patterns.

## 🌍 Impossible Travel

```text
        LONDON
           │
           │
        12 MINUTES
           │
           ▼
       NEW YORK
           │
           ▼
        🚨 ALERT
```

An identity appearing in geographically incompatible locations within an impossible timeframe becomes suspicious.

---

## 📤 Data Exfiltration

```text
NORMAL DATA FLOW

██████


SUDDEN SPIKE

██████████████████████████
                          ▲
                       SUSPICIOUS
```

A sudden increase in data movement can indicate potentially suspicious activity.

---

## 🔑 Privilege Escalation

```text
USER
 │
 ├── Normal Access
 │
 └── Unexpected Admin Access
              │
              ▼
          🔴 HIGH RISK
```

Unexpected elevation of privileges can increase an identity's risk score.

---

## 🖥️ Session Anomaly

```text
KNOWN USER
    │
    ├── Known Device
    ├── Normal Location
    └── Normal Hours
            │
            ▼
         ANOMALY
            │
            ▼
    Unknown Device
    Unexpected Location
    Unusual Session
            │
            ▼
         🚨 ALERT
```

---

# 🧭 Security Intelligence Workflow

```text
┌─────────────┐
│   MONITOR   │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   DETECT    │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│    SCORE    │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ INVESTIGATE │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│ RECOMMEND   │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│   RESPOND   │
└─────────────┘
```

The objective is to provide a complete security intelligence workflow rather than simply displaying isolated alerts.

---

# 🎨 Design Philosophy

SentinelAI uses a **cinematic cyber-defense / SOC interface aesthetic**.

The interface is built around:

* 🌑 Dark security environments
* 📡 High information density
* 🎯 Tactical HUD elements
* 🚨 Threat-focused visual hierarchy
* ✨ Animated indicators
* 🛰️ Radar-style visualization
* 🔴 Critical-event emphasis
* 🧠 Intelligence-focused layouts

The objective is:

> **Make security intelligence feel operational, not static.**

---

# 🧩 Core Intelligence Flow

```text
                    SECURITY EVENT
                          │
                          ▼
                  BEHAVIOR ANALYSIS
                          │
                          ▼
                    ANOMALY FOUND
                          │
                          ▼
                     RISK ENGINE
                          │
                          ▼
                   RISK ASSESSMENT
                          │
                ┌─────────┴─────────┐
                ▼                   ▼
           LOW / MEDIUM            HIGH
                │                   │
                │                   ▼
                │             INVESTIGATION
                │                   │
                │                   ▼
                │             INCIDENT CONTEXT
                │                   │
                └─────────┬─────────┘
                          ▼
                    RECOMMENDATION
                          │
                          ▼
                       RESPONSE
```

---

# 🚀 Getting Started

## 1. Clone the Repository

```bash
git clone https://github.com/shashikanth-g/SentinelAI-Cyber-Threat-Detection.git
cd SentinelAI-Cyber-Threat-Detection
```

---

## 2. Create a Virtual Environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Launch SentinelAI

```bash
streamlit run app.py
```

The application will start through Streamlit and open the SOC interface in your browser.

---

# 🧪 Example Investigation

A typical investigation can follow this path:

```text
             EMPLOYEE NODE
                   │
                   ▼
             BEHAVIOR CHANGE
                   │
                   ▼
             THREAT ANALYZER
                   │
                   ▼
             RISK EVALUATION
                   │
                   ▼
              HIGH RISK EVENT
                   │
                   ▼
              FORENSIC SCAN
                   │
                   ▼
             INCIDENT TIMELINE
                   │
                   ▼
          SECURITY RECOMMENDATION
```

This provides a structured path from:

**Behavioral anomaly → Risk → Investigation → Response**

---

# 📈 Intelligence Layer

SentinelAI separates the interface from the underlying security intelligence logic.

```text
                         UI
                          │
        ┌─────────────────┼─────────────────┐
        │                 │                 │
        ▼                 ▼                 ▼
    Dashboard          Threats          Employees
        │                 │                 │
        └─────────────────┼─────────────────┘
                          │
                          ▼
                  Investigation
                          │
                          ▼
                    Analytics
                          │
                          ▼
                  Attack Simulation
                          │
                          ▼
                 APPLICATION SERVICES
                          │
              ┌───────────┴───────────┐
              ▼                       ▼
       Authentication          Recommendations
              │                       │
              └───────────┬───────────┘
                          ▼
                  INTELLIGENCE LAYER
                          │
              ┌───────────┴───────────┐
              ▼                       ▼
       AI Threat Analysis       Risk Scoring
```

---

# 🔮 Roadmap

## Phase I — Intelligence Foundation

* [x] Behavioral threat analysis
* [x] Risk scoring
* [x] Threat monitoring
* [x] Identity intelligence
* [x] Forensic investigation
* [x] Attack simulation

## Phase II — Security Intelligence

* [ ] Persistent event storage
* [ ] Historical threat analytics
* [ ] Real security log ingestion
* [ ] SIEM integration
* [ ] External threat intelligence feeds
* [ ] Advanced anomaly detection

## Phase III — Autonomous Defense

* [ ] Predictive threat detection
* [ ] Automated incident response
* [ ] Threat correlation
* [ ] Multi-tenant SOC
* [ ] Production authentication
* [ ] Enterprise deployment architecture

---

# ⚠️ Important Note

SentinelAI currently uses **synthetic/simulated security activity** for demonstration and development.

It is intended as an engineering project and cybersecurity visualization platform — **not as a production security monitoring system**.

Do not connect the project to real infrastructure without implementing appropriate security controls, data validation, access control, logging, and operational safeguards.

---

# 🔒 Security Philosophy

SentinelAI is built around a simple principle:

```text
          ALERT
            │
            ▼
         CONTEXT
            │
            ▼
       UNDERSTANDING
            │
            ▼
       INVESTIGATION
            │
            ▼
         RESPONSE
```

The objective is not simply to generate more alerts.

The objective is to provide analysts with enough **context and intelligence to understand why an event matters.**

---

# 🤝 Development

SentinelAI was developed as an engineering project exploring the intersection of:

* Artificial Intelligence
* Cybersecurity
* Behavioral Analytics
* Risk Intelligence
* Data Visualization
* Security Operations Centers
* Interactive Applications

The project focuses on building an immersive SOC experience while keeping the intelligence layer modular and extensible.

---

# 📄 License

This project is available for educational, research, and portfolio purposes.

Refer to the repository for the applicable license and project terms.

---

# 👨‍💻 Author

## Shashikanth Gidaganti

Computer Science Engineering Student
RNS Institute of Technology

### Interests

**AI × Cybersecurity × Software Engineering × Intelligent Systems**

### GitHub

[github.com/shashikanth-g](https://github.com/shashikanth-g)

---

# ⭐ Support

If you find **SentinelAI** interesting, consider giving the repository a ⭐.

It helps increase the project's visibility and supports continued development.

---

<div align="center">

# 🛡️ SENTINEL AI

### Monitor. Detect. Investigate. Defend.

**Built with Python, Streamlit, AI-driven analysis, and a passion for cybersecurity.**

</div>
