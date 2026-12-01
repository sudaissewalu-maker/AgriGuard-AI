# AGRIGUARD AI
## Technical Architecture and System Design

**Version:** 1.0  
**Architecture Type:** Client-Server Web Application with Simulated IoT Integration  
**Backend:** Python / Flask  
**Database:** MySQL

## 1. Architecture Overview

AgriGuard AI follows a modular client-server architecture.

The application consists of five primary layers:

1. Presentation Layer
2. Application Layer
3. Environmental Risk Assessment Layer
4. Data Persistence Layer
5. Sensor Simulation Layer

The architecture separates user interaction, application processing, environmental assessment and database operations.

## 2. System Architecture Diagram

```text
             AGRIGUARD AI SYSTEM
                     |
          +----------------------+
          |   Presentation Layer |
          |                      |
          | HTML / CSS / JavaScript
          | Web Dashboard        |
          +----------+-----------+
                     |
                     | HTTP Requests
                     |
          +----------v-----------+
          |   Application Layer  |
          |                      |
          | Python / Flask       |
          | REST API Endpoints   |
          | Application Logic    |
          +----------+-----------+
                     |
          +----------v-----------+
          | Environmental Risk   |
          | Assessment Engine    |
          |                      |
          | risk.py              |
          | Rule-Based Analysis  |
          +----------+-----------+
                     |
          +----------v-----------+
          |    Data Layer        |
          |                      |
          | MySQL Database       |
          |                      |
          | Sensor Readings      |
          | Farms                |
          | Livestock            |
          | Health Records       |
          | Environmental Alerts |
          +----------------------+
                     ^
                     |
             Sensor Readings
                     |
          +----------+-----------+
          | Sensor Simulation    |
          |                      |
          | simulator.py         |
          | Simulated Devices    |
          +----------------------+

          Future Integration:
          ESP32 / Arduino / DHT22
```

## 3. Technology Stack

| Component | Technology | Responsibility |
|---|---|---|
| Backend | Python | Application processing |
| Web Framework | Flask | HTTP routes and API services |
| Database | MySQL | Persistent data storage |
| Frontend | HTML5 | Dashboard structure |
| Styling | CSS3 | User interface |
| Client Logic | JavaScript | Dashboard updates and filtering |
| HTTP Communication | Requests | Simulator-to-server communication |
| Sensor Simulation | Python | Generation of environmental readings |
| Hardware Development | ESP32 / DHT22 | Planned physical sensor integration |

## 4. Application Components

### 4.1 app.py — Application Server

The main Flask application manages:

- Dashboard rendering.
- Farm management routes.
- Livestock management routes.
- Health record operations.
- Sensor reading submission.
- Environmental alert retrieval.
- Dashboard statistics.
- API communication.

### 4.2 db.py — Database Management

The database module manages MySQL connectivity and database operations.

Responsibilities include:

- Database initialization.
- Table creation.
- Saving sensor readings.
- Retrieving readings.
- Registering farms.
- Registering livestock.
- Saving health records.
- Creating and updating environmental alerts.
- Retrieving alert history.

### 4.3 risk.py — Environmental Risk Engine

The risk module evaluates incoming temperature and humidity readings using configurable demonstration rules.

The current implementation classifies environmental conditions into:

- Normal
- Watch
- Attention
- Critical

It also evaluates animal health follow-up dates to identify overdue and upcoming records.

The environmental classification is rule-based and is not a validated veterinary diagnosis.

### 4.4 simulator.py — IoT Sensor Simulator

The simulator demonstrates communication between sensor devices and the Flask application.

It:

1. Retrieves registered farms.
2. Generates temperature and humidity values.
3. Assigns simulated device identifiers.
4. Sends readings to the Flask API.
5. Repeats the process at regular intervals.

The simulator currently uses generated data rather than physical sensor measurements.

### 4.5 Frontend Templates

The templates directory contains the web interface:

- `index.html` — Main dashboard.
- `farms.html` — Farm management.
- `livestock.html` — Livestock management.
- `health_records.html` — Animal health records.

## 5. Database Architecture

The MySQL database stores the system's operational information.

The implemented data model includes the following entities:

| Entity | Purpose |
|---|---|
| Farms | Stores registered farm information |
| Livestock | Stores animal registration information |
| Health Records | Stores animal health and follow-up information |
| Sensor Readings | Stores environmental sensor measurements |
| Environmental Alerts | Stores detected environmental warnings and their status |

### 5.1 Data Relationships

The intended logical relationships include:

- One farm can have multiple livestock records.
- One animal can have multiple health records.
- Sensor readings are associated with simulated devices and farm locations.
- Environmental alerts are associated with sensor devices and farm locations.

The current environmental alert implementation identifies matching active alerts using device ID and farm location.

## 6. Environmental Monitoring Data Flow

The environmental monitoring process follows these steps:

1. A sensor device generates temperature and humidity readings.
2. The device submits the readings to the Flask application.
3. The application validates the submitted information.
4. The reading is saved to MySQL.
5. The risk engine evaluates the environmental conditions.
6. The application determines whether an alert should be created, updated or resolved.
7. The environmental alert is saved or updated in MySQL.
8. The dashboard retrieves and displays the latest alert information.

### Alert Lifecycle

```text
      Sensor Reading
             |
             v
     Validate Reading
             |
             v
     Save to Database
             |
             v
      Risk Assessment
             |
       +-----+-----+
       |           |
       v           v
    Normal      Warning
       |           |
       v           v
 Resolve Active  Create or
 Alert           Update Alert
       |           |
       +-----+-----+
             |
             v
       Dashboard
```

## 7. API Architecture

The current application exposes HTTP endpoints for its main operations.

| Endpoint | Method | Function |
|---|---|---|
| `/` | GET | Main dashboard |
| `/api/readings` | GET | Retrieve sensor readings |
| `/api/readings` | POST | Submit sensor readings |
| `/api/environmental-alerts` | GET | Retrieve environmental alerts |
| `/api/dashboard-farms` | GET | Retrieve dashboard farm information |
| `/api/dashboard-stats` | GET | Retrieve dashboard statistics |
| `/api/farms` | GET | Retrieve farm information |
| `/api/register-farm` | POST | Register a farm |
| `/api/livestock` | GET | Retrieve livestock information |
| `/api/livestock` | POST | Register livestock |

Additional routes support health records and livestock management.

## 8. Security and Data Responsibility

Security improvements required for production include:

- Secure authentication and authorization.
- Password hashing.
- Role-based access control.
- HTTPS deployment.
- Input validation.
- Secure database credential management.
- Database backup procedures.
- Audit logging.
- Protection of personal and farm information.

The prototype uses environment variables for configuration. Private credentials should never be committed to the public repository.

## 9. Scalability and Future Architecture

Future improvements may include:

- Physical ESP32 sensor devices.
- DHT22 or equivalent environmental sensors.
- MQTT-based communication.
- Real-time event processing.
- Cloud-hosted database infrastructure.
- Mobile application interfaces.
- AI-assisted environmental trend analysis.
- Predictive analytics using validated datasets.
- SMS and WhatsApp notification services.

## 10. Current Limitations

The current architecture is a functional software prototype.

Important limitations:

1. Sensor readings are simulated.
2. Physical IoT hardware integration is not yet demonstrated.
3. Environmental assessment uses configurable rules rather than trained predictive models.
4. The system has not yet undergone large-scale field testing.
5. Production authentication, deployment and security hardening remain necessary.

**Project:** AgriGuard AI  
**Architecture Version:** 1.0  
**Repository:** https://github.com/sudaissewalu-maker/AgriGuard-AI