# 🛡️ SENTINEL AI

### Autonomous Cyber Threat Detection & Intelligence Platform

> **See the threat. Understand the behavior. Investigate the breach.**

SentinelAI is an AI-powered cybersecurity intelligence platform designed to transform raw security activity into an interactive **Security Operations Center (SOC)** experience.

It combines **behavioral threat analysis, identity risk scoring, real-time monitoring, forensic investigation, attack simulation, and tactical visualization** into a single command interface.

Instead of presenting security data as static logs, SentinelAI turns the network into a **living security environment** where threats evolve, risk propagates, and investigators can trace what happened.

---

## ⚡ What SentinelAI Does

```text
        SECURITY EVENTS
              │
              ▼
      ┌───────────────┐
      │   MONITOR     │
      │ Live Activity │
      └───────┬───────┘
              │
              ▼
      ┌───────────────┐
      │    ANALYZE    │
      │ AI Behavioral │
      │   Detection   │
      └───────┬───────┘
              │
              ▼
      ┌───────────────┐
      │     SCORE     │
      │ Identity Risk │
      │ Threat Level  │
      └───────┬───────┘
              │
              ▼
      ┌───────────────┐
      │  INVESTIGATE  │
      │   Forensics   │
      │ Attack Chain  │
      └───────┬───────┘
              │
              ▼
      ┌───────────────┐
      │    RESPOND    │
      │ Recommendations│
      │   Mitigation  │
      └───────────────┘
```

---

# 🎯 Why SentinelAI?

Traditional security dashboards often overwhelm analysts with alerts, logs, and disconnected events.

SentinelAI focuses on the **story behind the alert**.

It attempts to answer:

* **Who** is behaving abnormally?
* **What** changed?
* **Why** is the activity suspicious?
* **Where** did the activity originate?
* **How** is the threat propagating?
* **What** should an analyst investigate next?

The result is an interactive security environment built around **context instead of isolated alerts**.

---

# 🧠 Core Capabilities

### 🔴 Behavioral Threat Detection

SentinelAI analyzes simulated security activity and identifies suspicious behavioral patterns such as:

* Impossible travel
* Unusual login activity
* Data exfiltration
* Privilege escalation
* Session anomalies
* Device inconsistencies
* Abnormal access patterns

The behavioral analysis layer is implemented separately from the presentation layer, allowing detection logic to evolve independently.

---

### 👤 Identity Intelligence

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

This makes it possible to move from:

> "An unusual login occurred."

to:

> "This identity has deviated significantly from its normal behavioral baseline."

---

### 📡 Live Threat Monitoring

The Command Center continuously updates the security state of the simulated environment.

The platform includes:

* Live threat feed
* Severity indicators
* Active threat counts
* Security posture
* Network activity
* Real-time UI refresh
* Threat status changes

The application uses Streamlit's autorefresh functionality for the live monitoring experience.

---

### 🛰️ Tactical Threat Visualization

SentinelAI isn't designed to look like a spreadsheet.

The visualization layer provides a cinematic security interface featuring:

* Tactical radar
* Threat hotspots
* Global activity visualization
* Attack trajectories
* Threat clusters
* Network intelligence views

Plotly powers the data visualization layer while custom styling creates the HUD-style SOC interface.

---

### 🔎 Forensic Investigation

When an identity becomes high-risk, investigators can perform a deeper investigation.

The forensic workflow reconstructs the available incident context and presents:

```text
IDENTITY
   ↓
SUSPICIOUS EVENT
   ↓
TIMELINE
   ↓
ACCESS ACTIVITY
   ↓
ANOMALY DETECTION
   ↓
THREAT EXPLANATION
```

This helps transform a raw security event into an understandable incident narrative.

---

### ⚔️ Attack Simulation

SentinelAI includes an attack simulation environment for demonstrating how the security system responds to synthetic attack scenarios.

Simulation scenarios can represent events such as:

* Malware injection
* Ransomware activity
* Suspicious privilege escalation
* Abnormal access
* Compromised identities

This makes the platform useful not only for monitoring but also for **security demonstrations and defensive experimentation**.

---

### 🧮 Risk Scoring Engine

The dedicated `risk_engine` module provides the scoring layer used to evaluate security risk.

Conceptually:

```text
Behavior
   │
   ├── Location anomaly
   ├── Device anomaly
   ├── Access anomaly
   ├── Incident history
   └── Activity deviation
             │
             ▼
       ┌─────────────┐
       │ Risk Engine │
       └──────┬──────┘
              ▼
        Risk Assessment
```

This allows different signals to contribute to a unified security assessment.

---

# 🖥️ SOC Command Center

The application is divided into focused security workspaces.

| Workspace            | Purpose                            |
| -------------------- | ---------------------------------- |
| 🛰️ Dashboard        | Real-time SOC overview             |
| 🚨 Threats           | Monitor and inspect active threats |
| 👤 Employees         | Analyze identity behavior          |
| 🔎 Investigation     | Perform forensic analysis          |
| 📊 Analytics         | Explore security patterns          |
| ⚔️ Attack Simulation | Simulate attack scenarios          |

These correspond directly to the six application pages currently present in the repository.

---

# 🏗️ Architecture

```text
                         ┌─────────────────────────┐
                         │      Streamlit UI       │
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
                         │    Application Layer    │
                         │                         │
                         │  Components              │
                         │  Authentication          │
                         │  Recommendations         │
                         │  Session State           │
                         └────────────┬────────────┘
                                      │
                 ┌────────────────────┼───────────────────┐
                 │                    │                   │
                 ▼                    ▼                   ▼
        ┌────────────────┐   ┌────────────────┐   ┌────────────────┐
        │  AI Analysis   │   │  Risk Engine   │   │   Mock Data    │
        │                │   │                │   │                │
        │ Threat        │   │ Risk Scoring   │   │ Security       │
        │ Analyzer      │   │                │   │ Events         │
        └────────────────┘   └────────────────┘   └────────────────┘
                 │                    │                   │
                 └────────────────────┼───────────────────┘
                                      ▼
                         ┌─────────────────────────┐
                         │   Security Intelligence │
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

The repository currently follows this modular structure, separating AI analysis, risk scoring, UI components, application pages, recommendations, authentication, styling, and utilities.

---

# 🛠️ Technology Stack

<div align="center">

| Technology                   | Role                      |
| ---------------------------- | ------------------------- |
| 🐍 **Python**                | Core application          |
| 🎛️ **Streamlit**            | Interactive SOC interface |
| 📊 **Plotly**                | Security visualization    |
| 🐼 **Pandas**                | Data processing           |
| 🔢 **NumPy**                 | Numerical analysis        |
| 🧪 **Faker**                 | Synthetic security data   |
| 🔄 **Streamlit Autorefresh** | Live monitoring           |

</div>

These dependencies are defined in the project's current `requirements.txt`.

---

# 🔐 Detection Scenarios

SentinelAI is designed around realistic security behavior patterns.

### Impossible Travel

```text
London
  │
  │  12 minutes
  ▼
New York
```

An identity appearing in geographically incompatible locations within an impossible timeframe becomes suspicious.

### Data Exfiltration

```text
Normal Data Flow
██████

Sudden Spike
██████████████████████████
                         ▲
                    suspicious
```

### Privilege Escalation

```text
User
 │
 ├── Normal Access
 │
 └── Unexpected Admin Access
                    │
                    ▼
              HIGH RISK
```

### Session Hijacking

```text
Known User
    │
    ├── Known Device
    ├── Normal Location
    └── Normal Hours

          ↓ anomaly

Unknown Device
Unexpected Location
Unusual Session
          │
          ▼
       ALERT
```

---

# 🧭 Security Intelligence Workflow

```text
┌─────────────┐
│   MONITOR   │
└──────┬──────┘
       ↓
┌─────────────┐
│   DETECT    │
└──────┬──────┘
       ↓
┌─────────────┐
│    SCORE    │
└──────┬──────┘
       ↓
┌─────────────┐
│ INVESTIGATE │
└──────┬──────┘
       ↓
┌─────────────┐
│ RECOMMEND   │
└──────┬──────┘
       ↓
┌─────────────┐
│   RESPOND   │
└─────────────┘
```

The goal is to provide a complete security workflow rather than simply showing isolated alerts.

---

# 🎨 Design Philosophy

SentinelAI deliberately uses a **cinematic cyber-defense aesthetic**.

The interface is built around:

* Dark SOC-style environments
* High information density
* Tactical HUD elements
* Threat-focused visual hierarchy
* Animated indicators
* Radar-style visualization
* Glowing status states
* Critical-event emphasis

The project's design documentation explicitly describes this as a cinematic cyberpunk/HUD-inspired visual language.

The intention is simple:

> **Make security intelligence feel operational, not static.**

---

# 🚀 Getting Started

## 1. Clone the repository

```bash
git clone https://github.com/shashikanth-g/SentinelAI-Cyber-Threat-Detection.git
cd SentinelAI-Cyber-Threat-Detection
```

## 2. Create a virtual environment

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

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

## 4. Launch SentinelAI

```bash
streamlit run app.py
```

The application will start through Streamlit and open the SOC interface in your browser.

---

# 🧪 Example Investigation

A typical investigation can follow this path:

```text
        Employee Node
             │
             ▼
       Behavior Change
             │
             ▼
      Threat Analyzer
             │
             ▼
       Risk Evaluation
             │
             ▼
       High Risk Event
             │
             ▼
      Forensic Scan
             │
             ▼
     Incident Timeline
             │
             ▼
    Security Recommendation
```

This provides analysts with a structured path from **behavioral anomaly → risk → investigation → response**.

---

# 📈 Current Architecture

SentinelAI is intentionally structured so that the security intelligence engine can evolve independently from the interface.

```text
UI
 │
 ├── Dashboard
 ├── Threat Monitoring
 ├── Identity Intelligence
 ├── Investigation
 ├── Analytics
 └── Attack Simulation
       │
       ▼
Application Services
       │
       ├── Authentication
       ├── Recommendations
       └── Shared Components
       │
       ▼
Intelligence Layer
       │
       ├── AI Threat Analysis
       └── Risk Scoring
```

---

# 🔮 Roadmap

### Phase I — Intelligence Foundation

* [x] Behavioral threat analysis
* [x] Risk scoring
* [x] Threat monitoring
* [x] Identity intelligence
* [x] Forensic investigation
* [x] Attack simulation

### Phase II — Security Intelligence

* [ ] Persistent event storage
* [ ] Historical threat analytics
* [ ] Real security log ingestion
* [ ] SIEM integration
* [ ] External threat intelligence feeds
* [ ] Advanced anomaly detection

### Phase III — Autonomous Defense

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

# 👨‍💻 Author

### Shashikanth Gidaganti

Computer Science Engineering
RNS Institute of Technology

Building at the intersection of:

**AI × Software Engineering × Cybersecurity × Intelligent Systems**

[GitHub](https://github.com/shashikanth-g)

---

# ⭐ Support

If you find SentinelAI interesting, consider giving the repository a ⭐.

It helps the project gain visibility and motivates further development.

---

<div align="center">

### 🛡️ SENTINEL AI

**Monitor. Detect. Investigate. Defend.**

Built with Python, Streamlit, AI-driven analysis, and a passion for cybersecurity.

</div>
