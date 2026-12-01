# AGRIGUARD AI
## Prototype Demonstration Guide
**Demonstration Type:** Functional Software Prototype  
**Estimated Duration:** 8–12 minutes  
**Project Lead:** Sewalu Sudais

## 1. Demonstration Objective

The purpose of this demonstration is to show how AgriGuard AI supports digital livestock management and environmental monitoring.

The demonstration covers:

- Farm registration and management.
- Livestock registration.
- Animal health records.
- Environmental sensor simulation.
- Environmental risk classification.
- Environmental alert generation.
- Automatic alert resolution.
- Multi-farm monitoring.

## 2. System Requirements

Before starting:

- Windows computer.
- Python installed.
- MySQL Server running.
- Project dependencies installed.
- Project database configured.
- Project files available locally.

## 3. Starting the Application

### Step 1: Open the project directory

Open CMD and execute:

```bash
cd "C:\Users\user\Downloads\agriguard ai prototype\agriguard-ai-prototype"
```

### Step 2: Activate the virtual environment

```bash
.venv\Scripts\activate
```

### Step 3: Start the Flask application

```bash
python app.py
```

Expected local address:

```text
http://127.0.0.1:5000
```

Keep this terminal running.

### Step 4: Start the sensor simulator

Open another CMD terminal.

Navigate to the project directory and activate the virtual environment.

Execute:

```bash
python simulator.py
```

The simulator begins generating environmental readings for registered farms.

## 4. Demonstration Sequence

### Demonstration 1: Main Dashboard

Open:

```text
http://127.0.0.1:5000
```

Show:

- Dashboard overview.
- Total livestock.
- Health records.
- Temperature and humidity.
- Farm selector.
- Environmental monitoring indicator.
- Sensor reading history.

**Explain:**

"The AgriGuard AI dashboard provides a centralized monitoring interface where users can view livestock information, environmental conditions and farm-level statistics."

### Demonstration 2: Farm Management

Open the Farms section.

Show:

- Registered farms.
- Farm names.
- Farm locations.
- Farm descriptions.

**Explain:**

"The system supports multiple farms, allowing users to maintain separate farm information and monitor environmental readings associated with individual locations."

### Demonstration 3: Livestock Management

Open the Livestock section.

Show:

- Registered animals.
- Animal identification information.
- Breed and gender information.
- Farm association.

**Explain:**

"AgriGuard AI provides digital livestock registration and management, helping farmers organize information about their animals."

### Demonstration 4: Animal Health Records

Open the Health Records section.

Show:

- Health record information.
- Medication details where recorded.
- Veterinary information where recorded.
- Follow-up dates.
- Upcoming and overdue follow-up alerts.

**Explain:**

"The health record component provides a digital way to maintain animal health information and track scheduled follow-ups."

### Demonstration 5: Simulated IoT Monitoring

Return to the dashboard.

Show the simulator terminal generating readings.

Explain:

"The current prototype uses simulated IoT devices to demonstrate how environmental readings can be transmitted to the application. This establishes the software foundation for future physical sensor integration."

### Demonstration 6: Critical Environmental Alert

Use a separate CMD terminal while Flask remains running.

Execute:

```bash
python -c "import requests; r=requests.post('http://127.0.0.1:5000/api/readings',json={'device_id':'demo-critical-sensor','temperature_c':39,'humidity_pct':70,'farm_location':'Butambala'}); print(r.status_code); print(r.json())"
```

Expected response:

- HTTP status: 201.
- Environmental level: critical.
- Alert action: created, assuming no existing active alert for that device and farm.

Return to the dashboard and refresh the Environmental Alert Centre.

Show the newly created critical alert.

**Explain:**

"When a submitted reading meets the configured critical demonstration rule, the application generates and stores an environmental alert. The alert becomes visible through the dashboard."

### Demonstration 7: Automatic Alert Resolution

Execute:

```bash
python -c "import requests; r=requests.post('http://127.0.0.1:5000/api/readings',json={'device_id':'demo-critical-sensor','temperature_c':28,'humidity_pct':60,'farm_location':'Butambala'}); print(r.status_code); print(r.json())"
```

Expected response:

- HTTP status: 201.
- Environmental level: normal.
- Alert action: resolved.

Refresh the dashboard.

Show that the previous critical alert now has a resolved status.

**Explain:**

"When subsequent readings return to normal under the configured rules, the system automatically resolves the active environmental alert while retaining its history."

### Demonstration 8: Multi-Farm Filtering

Return to the farm selector.

Select different registered farms.

Show how the dashboard and Environmental Alert Centre filter information according to the selected farm.

**Explain:**

"This feature allows the platform to support monitoring across multiple farm locations rather than treating all farm data as one collection."

## 5. Suggested Presentation Script

"AgriGuard AI is an IoT-enabled livestock monitoring and farm early-warning initiative.

The project addresses challenges associated with environmental monitoring, livestock record management and timely identification of potentially risky farm conditions.

Our current prototype combines Python, Flask and MySQL to provide a centralized livestock and environmental monitoring platform.

The system supports multiple farms, animal registration, health records, simulated environmental sensor readings and an environmental alert management system.

One of its key capabilities is the ability to detect configured environmental warning conditions, store alerts and automatically resolve active alerts when readings return to normal.

Although the current demonstration uses simulated sensor devices, our next development phase focuses on integrating affordable physical IoT hardware and conducting field testing.

Our long-term vision is to develop an accessible and scalable digital monitoring solution that supports more informed livestock farming, particularly in climate-vulnerable agricultural communities."

## 6. Demonstration Evidence Checklist

Capture screenshots of:

1. Main AgriGuard AI dashboard.
2. Farm registration and farm list.
3. Livestock registration and records.
4. Animal health records.
5. Live simulated sensor readings.
6. Environmental monitoring indicators.
7. Critical environmental alert.
8. Resolved environmental alert.
9. Multi-farm dashboard filtering.
10. GitHub project repository.

## 7. Important Presentation Notes

Always distinguish between implemented and planned capabilities.

**Currently implemented:**
- Web-based livestock management.
- MySQL database integration.
- Simulated sensor readings.
- Rule-based environmental monitoring.
- Environmental alert management.
- Automatic alert resolution.
- Multi-farm dashboard filtering.

**Planned developments:**
- Physical IoT sensor integration.
- Field deployment.
- AI-assisted predictive analytics.
- Mobile application.
- SMS and WhatsApp notifications.
- Advanced environmental trend analysis.

Do not present simulated sensor readings as physical measurements or rule-based indicators as validated veterinary diagnoses.

## 8. Expected Demonstration Outcome

By the end of the demonstration, reviewers should understand:

- The problem AgriGuard AI intends to address.
- How the current platform works.
- The implemented software capabilities.
- How environmental alerts are generated and resolved.
- How the system supports multiple farms.
- What remains to be developed.
- The project's potential agricultural and social impact.
**Project:** AgriGuard AI  
**Project Lead:** Sewalu Sudais  
**Repository:** https://github.com/sudaissewalu-maker/AgriGuard-AI