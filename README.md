# Treasury-Liquidity-Stress-Intelligence-TLSI-
Built an AI-driven treasury risk platform using FastAPI, React, Prophet, and XGBoost to forecast liquidity and detect financial stress. Implemented anomaly detection (Isolation Forest) and simulated banking shocks (Deposit Runs) on synthetic datasets to proactively monitor cash-flow and support strategic funding decisions.
# 🏦 Treasury Liquidity Stress Intelligence (TLSI)

![TLSI Banner](docs/banner.png)

## 📌 Overview
An enterprise-grade AI platform enabling banking treasury teams to proactively monitor liquidity positions, forecast short-term cash flows, and identify financial stress. This system provides interactive decision support for strategic funding and risk mitigation.

## 🏗 System Architecture

![Architecture Diagram](docs/architecture_diagram.png)

*Workflow: Synthetic data ingestion (PostgreSQL) → Predictive Engine (Prophet/XGBoost) → Stress Simulator → FastAPI Backend → React.js Dashboard.*

## 📊 Dashboard Previews

### 1. Liquidity Forecasting
![Forecasting Dashboard](docs/forecasting.png)
*Automated pipelines using Prophet and XGBoost to predict short-term cash flow, liquidity coverage, and future funding requirements.*

### 2. Configurable Stress Testing
![Stress Testing](docs/stress_testing.png)
*Simulates severe financial scenarios based on banking risk management principles, including Deposit Runs, Funding Freezes, and Market Shocks.*

### 3. Anomaly Detection
![Anomaly Detection](docs/anomaly_detection.png)
*Unsupervised machine learning (Isolation Forest) flags abnormal liquidity behavior and unusual treasury events in real-time.*

## ⚙️ Tech Stack
* **Frontend:** React.js
* **Backend:** Python, FastAPI, REST APIs
* **Machine Learning:** XGBoost, Prophet, Scikit-learn (Isolation Forest)
* **Database:** PostgreSQL
* **Deployment & DevOps:** Docker, Git

## 🚀 Local Installation & Setup

```bash
# Clone the repository
git clone [https://github.com/Bitu-Singh-Rathoud/Treasury-Liquidity-Stress-Intelligence.git](https://github.com/Bitu-Singh-Rathoud/Treasury-Liquidity-Stress-Intelligence.git)
cd Treasury-Liquidity-Stress-Intelligence

# Start the application stack using Docker
docker-compose up --build


Project Structure
/frontend - React.js user interface and components.

/backend - FastAPI server, API endpoints, and ML inference logic.

/data - Synthetic banking transaction datasets and stress matrices.

/notebooks - Jupyter notebooks containing model training and exploratory data analysis.

🔮 Future Scope
Live Data Integration: Hook into real-time financial market data APIs for live macroeconomic indicators.

Explainable AI (XAI): Implement SHAP values to interpret XGBoost forecasting drivers for compliance and auditing teams.

Automated CI/CD: Pipeline integration for continuous model retraining and drift detection.
