# AgriGuard AI
### IoT-Enabled Livestock Monitoring and Farm Early-Warning System

**AgriGuard AI** is a smart livestock monitoring prototype designed to help farmers monitor environmental conditions, manage livestock records and receive early warnings when potentially risky environmental conditions are detected.

The project combines Python, Flask, MySQL and simulated IoT sensor readings to demonstrate how technology can support livestock management and farm monitoring.

## 1. Project Overview

Livestock farmers face challenges in monitoring farm environments, maintaining animal health records and identifying potentially risky environmental conditions.

AgriGuard AI aims to address these challenges through a centralized digital monitoring platform.

## 2. Key Features

- **Farm Management:** Register and manage multiple farms.
- **Livestock Management:** Register livestock and associate animals with farms.
- **Health Records:** Record animal health information, medication and veterinary follow-ups.
- **IoT Sensor Monitoring:** Receive temperature and humidity readings from simulated sensor devices.
- **Environmental Risk Detection:** Identify normal, watch, attention and critical environmental conditions using demonstration rules.
- **Environmental Alert Centre:** Store, display and monitor environmental alerts.
- **Automatic Alert Resolution:** Resolve active alerts when subsequent readings return to normal.
- **Multi-Farm Dashboard:** Monitor farms independently using farm-specific filtering.
- **Sensor History:** View recorded environmental readings.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Backend programming |
| Flask | Web application framework |
| MySQL | Database management |
| HTML5 | Dashboard structure |
| CSS3 | User interface styling |
| JavaScript | Dashboard functionality |
| Requests | Communication with simulated sensor devices |
| IoT Simulation | Demonstration of sensor data collection |

## 4. System Architecture

The prototype follows this workflow:

1. Simulated sensor devices generate temperature and humidity readings.
2. Sensor readings are transmitted to the Flask application.
3. The application evaluates environmental conditions using demonstration rules.
4. Readings and environmental alerts are stored in MySQL.
5. The dashboard retrieves and displays monitoring information.
6. Subsequent normal readings automatically resolve active environmental alerts.

## 5. Environmental Monitoring Levels

The prototype uses four demonstration indicator levels:

- **Normal:** No environmental warning triggered.
- **Watch:** One environmental condition reaches a warning level.
- **Attention:** Both temperature and humidity reach the configured warning levels.
- **Critical:** A configured critical temperature or humidity condition is detected.

These are demonstration rules, not validated veterinary thresholds or animal-health diagnoses.

## 6. Project Structure

```text
agriguard-ai-prototype/
│
├── app.py
├── db.py
├── risk.py
├── simulator.py
├── README.md
│
├── templates/
│   ├── index.html
│   ├── farms.html
│   ├── livestock.html
│   └── health_records.html
│
├── .env
└── .venv/
```

Additional files may be present depending on the development environment.

## 7. Installation and Setup

### Requirements

- Python 3
- MySQL Server
- MySQL Workbench (optional)
- Web browser

### Step 1: Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### Step 2: Enter the project directory

```bash
cd agriguard-ai-prototype
```

### Step 3: Create a virtual environment

```bash
python -m venv .venv
```

### Step 4: Activate the environment

Windows:

```bash
.venv\Scripts\activate
```

### Step 5: Install dependencies

```bash
pip install flask requests mysql-connector-python python-dotenv
```

### Step 6: Configure database credentials

Create a `.env` file containing the required database configuration.

Never publish database passwords or private credentials.

### Step 7: Start the application

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

### Step 8: Start the sensor simulator

Open another terminal, activate the virtual environment and execute:

```bash
python simulator.py
```

The simulator generates readings for registered farms.

## 8. Current Development Status

AgriGuard AI is currently a functional software prototype.

Implemented components include:

- Flask backend and MySQL database integration.
- Farm registration and management.
- Livestock registration and management.
- Animal health record management.
- Simulated IoT sensor readings.
- Environmental risk assessment.
- Environmental alert storage and retrieval.
- Automatic environmental alert resolution.
- Multi-farm monitoring and dashboard filtering.

## 9. Future Development

Planned improvements include:

- Integration with physical IoT sensors.
- ESP32 and Arduino-based monitoring devices.
- Real-time sensor communication.
- Mobile application development.
- SMS and WhatsApp notifications.
- AI-assisted environmental trend analysis.
- Livestock health prediction support.
- Advanced farm analytics.

## 10. Project Limitations

This version uses simulated sensor readings rather than physical IoT hardware.

The environmental monitoring rules are demonstration logic and should not be interpreted as veterinary advice.

Further field testing, hardware integration, validation and security improvements are required before production deployment.

## 11. Project Vision

AgriGuard AI aims to contribute to smarter, more informed livestock farming through accessible digital technologies, environmental monitoring and early-warning capabilities.

**Project:** AgriGuard AI  
**Category:** AgriTech | IoT | Livestock Monitoring | Artificial Intelligence  
**Initial Implementation Focus:** Kenya  
**Development Stage:** Functional Software Prototype