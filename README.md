# 🌍 Disaster Detection & Seismic Activity Monitoring System

<p align="center">
  <strong>Real-Time Seismic Simulation & Disaster Alert Dashboard</strong>
</p>

<p align="center">
  A Python Flask-based application that simulates seismic sensor readings, monitors signal amplitude, and generates alerts for potential earthquake, flood, and landslide events.
</p>

---

## 🌟 Overview

The **Disaster Detection & Seismic Activity Monitoring System** is a Python-based project designed to demonstrate basic disaster event monitoring through simulated sensor data.

The application generates seismic-like signals using NumPy, processes the readings through a threshold-based detection algorithm, and provides data through Flask API endpoints.

It supports three simulated event categories:

- Earthquake Detection
- Flood Warning
- Landslide Warning

The system continuously updates sensor readings and maintains a rolling data buffer for visualization on a monitoring dashboard.

> **Note:** This project uses simulated data and rule-based detection. It is an educational prototype, not a real-world disaster prediction or early-warning system.

## ✨ Key Features

### 📊 1. Seismic Data Simulation
- Generates background sensor noise using NumPy.
- Simulates different event patterns.
- Applies intensity decay over time.
- Produces continuously changing amplitude readings.

### 🚨 2. Disaster Detection
Uses a threshold-based algorithm to identify simulated events.

| Amplitude Condition | Detection Result |
|---|---|
| Greater than 4.0 | Earthquake Detected |
| Greater than 2.5 | Flood Warning |
| Greater than 1.5 | Landslide Warning |
| 1.5 or below | No alert |

### 📡 3. Real-Time Data Endpoint
- Provides updated sensor readings through `/data`.
- Maintains a rolling buffer of up to 200 readings.
- Returns the latest alert and current event information in JSON format.

### ⏱️ 4. Alert Cooldown
- Implements a 2-second alert cooldown.
- Helps prevent repeated alerts from being generated continuously.

### 🌐 5. Flask Web Application
- Uses Flask for web application routing.
- Serves the monitoring dashboard through the homepage.
- Provides sensor information through a JSON API.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Flask | Web application and API |
| NumPy | Numerical operations and signal simulation |
| Random | Python random module |
| Time | Timing and event intensity updates |
| JSON | Sensor data API responses |

## 🏗️ System Architecture

```text
Sensor Data Simulation
        |
        v
Generate Seismic Amplitude
        |
        v
Background Noise + Event Simulation
        |
        v
Threshold-Based Detection
        |
        v
Earthquake / Flood / Landslide Alert
        |
        v
Update Sensor Data Buffer
        |
        v
Flask JSON API (/data)
        |
        v
Monitoring Dashboard
```

## 📁 Project Structure

```text
Disaster-Detection-System/
│
├── app.py
│
├── templates/
│   └── index.html
│
├── requirements.txt
│
└── README.md
```

*This is a suggested structure based on the provided Flask code. Add or rename files according to your actual repository.*

## ⚡ Getting Started

### Prerequisites

- Python 3.9+
- pip
- Basic knowledge of Python and Flask

### 1. Clone the Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd Disaster-Detection-System
```

### 2. Create a Virtual Environment

**Windows:**

```bash
python -m venv venv
venv\Scripts\activate
```

**macOS / Linux:**

```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install flask numpy
```

Alternatively, create a `requirements.txt` file containing:

```text
Flask
numpy
```

Then run:

```bash
pip install -r requirements.txt
```

### 4. Run the Application

```bash
python app.py
```

Open your browser and visit:

```text
http://127.0.0.1:5000/
```

## 📡 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Loads the monitoring dashboard |
| GET | `/data` | Generates and returns sensor readings and alert information |

### Example JSON Response

```json
{
  "data": [0.25, -0.31, 0.48, 1.12],
  "status": null,
  "current_event": null
}
```

The actual response changes as new simulated readings are generated.

## ⚙️ Configuration

The application includes the following configuration values:

| Parameter | Default Value | Description |
|---|---:|---|
| `SAMPLE_RATE` | 10 | Configured samples per second |
| `BUFFER_SIZE` | 200 | Maximum sensor readings retained |
| Alert Cooldown | 2 seconds | Minimum interval between alerts |
| Earthquake Threshold | 4.0 | Amplitude threshold |
| Flood Threshold | 2.5 | Amplitude threshold |
| Landslide Threshold | 1.5 | Amplitude threshold |

**Implementation note:** `SAMPLE_RATE` is defined in the supplied code but is not currently used to schedule sampling.

## 🧠 How It Works

1. **Signal Generation:** NumPy generates background noise using a normal distribution.
2. **Event Simulation:** Active events modify the generated signal using different patterns.
3. **Intensity Decay:** Event intensity decreases over time.
4. **Threshold Detection:** The application checks amplitude against predefined thresholds.
5. **Alert Generation:** A matching warning is generated when the cooldown condition allows it.
6. **Data Storage:** Sensor readings are appended to a rolling buffer.
7. **API Response:** Flask returns the latest readings, alert status, and current event as JSON.

## 🔮 Future Improvements

- Integrate real IoT sensors and hardware devices.
- Add real-time charts and dashboard visualizations.
- Implement WebSocket-based live updates.
- Improve event classification using machine learning.
- Add historical sensor data storage.
- Introduce alert notifications.
- Add location-based monitoring.
- Implement proper validation using real sensor datasets.

## ⚠️ Limitations

- Sensor readings are simulated rather than collected from physical sensors.
- Disaster detection uses simple amplitude thresholds.
- Flood and landslide classifications are illustrative, not validated detection methods.
- No real-world prediction accuracy is established.
- The configured sampling rate is not enforced by the current implementation.

## 👨‍💻 Developer

**Chahat Kumar**

- GitHub: [@chahat777](https://github.com/chahat777)
- LinkedIn: [Chahat Kumar](https://www.linkedin.com/in/chahat-kumar-0134b2255/)

## 🤝 Contributions

Suggestions and improvements are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Submit a Pull Request.

---

<p align="center">
  <strong>Monitor Signals. Detect Events. Explore Smarter Disaster Monitoring. 🌍</strong>
</p>
