# 🛡️ HospitalGuard 2.0
### Risk-Adaptive Cybersecurity Monitoring for Hospital Information Systems

**HospitalGuard 2.0** is an independent cybersecurity research prototype that combines rule-based detection, supervised machine learning, and anomaly detection to identify potentially suspicious access activity in simulated hospital information systems.

The project explores how risk-aware monitoring can support the detection and investigation of potentially harmful access behaviour involving sensitive healthcare records.

[**Live Demo**](https://hospitalguard-check.streamlit.app/) | [**GitHub Repository**](https://github.com/cyberfawaz01/HospitalGuard)

---

## Project Overview

Hospital information systems manage sensitive patient records and require strong access controls. However, authorised access does not always guarantee safe behaviour. Suspicious activity may involve repeated failed logins, unusual devices, excessive record retrieval, bulk data exports, or access outside expected operational conditions.

HospitalGuard 2.0 explores an additional layer of security monitoring that evaluates access events, flags suspicious patterns, assigns risk levels, and provides explanations to support further investigation.

The system uses synthetic access-event data to demonstrate its functionality in a controlled research environment.

## Key Features

- **Multiple Detection Approaches:** Compares rule-based detection, Random Forest classification, and Isolation Forest anomaly detection.
- **Risk Scoring:** Assigns risk scores and risk levels to simulated access events.
- **Alert Explanations:** Highlights suspicious event characteristics that contribute to detection.
- **Interactive Monitoring Dashboard:** Displays event statistics, flagged activity, risk distributions, and simulated hospital activity.
- **Event Explorer:** Enables investigation and filtering of individual access events.
- **Model Comparison:** Presents precision, recall, F1-score, and accuracy for the implemented detection approaches.
- **Incident Simulator:** Supports exploration of simulated security scenarios.
- **CSV Export:** Allows selected monitoring results to be exported for further analysis.

## Detection Methods

| Method | Description |
|---|---|
| Rule-Based Detection | Flags events using predefined security conditions and suspicious access patterns. |
| Random Forest | Uses a supervised machine learning classifier to identify events associated with simulated suspicious activity. |
| Isolation Forest | Uses anomaly detection to identify access events that differ from learned patterns. |

## Model Evaluation

The detection methods were evaluated using a held-out portion of the synthetic dataset.

| Model | Precision | Recall | F1-Score | Accuracy |
|---|---:|---:|---:|---:|
| Rule-Based | 96.9% | 96.4% | 96.6% | 96.8% |
| Random Forest | 97.1% | 96.4% | 96.7% | 96.9% |
| Isolation Forest | 56.4% | 55.4% | 55.9% | 58.1% |

**Evaluation note:** These results reflect performance against labels in a synthetic dataset. They do not establish effectiveness against real-world hospital cyberattacks or validate the system for clinical deployment.

## Dashboard Screenshots

### Monitoring Dashboard

![HospitalGuard 2.0 Dashboard](screenshots/dashboard.png)

### Detection Model Comparison

![HospitalGuard Model Comparison](screenshots/model-comparison.png)

## Technology Stack

- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Joblib
- GitHub
- Streamlit Community Cloud

## Project Architecture

The prototype follows a simple monitoring and detection workflow:

1. Load synthetic hospital access-event data.
2. Validate the dataset and extract model features.
3. Evaluate access events using rule-based and machine learning detection approaches.
4. Generate detection results and risk indicators.
5. Present monitoring statistics, alerts, and model evaluation through an interactive dashboard.
6. Allow users to explore events, simulate incidents, and export results.

## Running Locally

### 1. Clone the repository

```bash
git clone https://github.com/cyberfawaz01/HospitalGuard.git
cd HospitalGuard
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it on Windows:

```bash
venv\Scripts\activate
```

On Linux or macOS:

```bash
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Train the detection models

```bash
python -m hospitalguard.train
```

### 5. Launch the dashboard

```bash
streamlit run app.py
```

The dashboard should become available at:

`http://localhost:8501`

## Research Scope and Limitations

HospitalGuard 2.0 is an exploratory cybersecurity research prototype.

- The dataset contains synthetic access events rather than real patient records.
- Detection metrics are based on synthetic labels and may not generalise to real hospital environments.
- Risk scores are heuristic indicators, not calibrated probabilities of malicious activity.
- The system is not intended to make autonomous clinical access decisions.
- Real-world deployment would require validation using representative data, security testing, privacy assessment, and integration with appropriate access-control and incident-response processes.

## Project Information

**Project Name:** HospitalGuard 2.0  
**Project Type:** Independent Cybersecurity Research Prototype  
**Role:** Sole Developer and Researcher  
**Focus Areas:** Healthcare Cybersecurity, Security Monitoring, Risk-Adaptive Detection, Machine Learning, Anomaly Detection, and Data Protection.


*HospitalGuard 2.0 demonstrates an exploratory approach to combining security rules and machine learning for risk-aware monitoring of healthcare information systems.*
