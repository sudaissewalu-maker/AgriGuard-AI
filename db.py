import os
import mysql.connector
from dotenv import load_dotenv

load_dotenv()


# ==========================================
# DATABASE CONNECTION
# ==========================================

def connect():
    return mysql.connector.connect(
        host=os.getenv("DB_HOST", "127.0.0.1"),
        port=int(os.getenv("DB_PORT", "3306")),
        database=os.getenv("DB_NAME", "agriguard"),
        user=os.getenv("DB_USER", "agriguard_user"),
        password=os.getenv("DB_PASSWORD", "")
    )


# ==========================================
# INITIALISE DATABASE TABLES
# ==========================================

def initialise():
    con = connect()
    cur = con.cursor()

    try:
        # SENSOR READINGS
        cur.execute("""
            CREATE TABLE IF NOT EXISTS sensor_readings (
                id BIGINT AUTO_INCREMENT PRIMARY KEY,
                device_id VARCHAR(80) NOT NULL,
                temperature_c DECIMAL(6,2) NOT NULL,
                humidity_pct DECIMAL(6,2) NOT NULL,
                farm_location VARCHAR(150),
                recorded_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                INDEX idx_recorded_at (recorded_at)
            )
        """)

        # LIVESTOCK
        cur.execute("""
            CREATE TABLE IF NOT EXISTS livestock (
                id INT AUTO_INCREMENT PRIMARY KEY,
                animal_tag VARCHAR(80) NOT NULL UNIQUE,
                animal_name VARCHAR(100),
                breed VARCHAR(100) NOT NULL,
                gender VARCHAR(20) NOT NULL,
                date_of_birth DATE,
                health_status VARCHAR(50) DEFAULT 'Healthy',
                farm_location VARCHAR(150),
                farm_id INT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
        """)

        # HEALTH RECORDS
        cur.execute("""
            CREATE TABLE IF NOT EXISTS health_records (
                id BIGINT AUTO_INCREMENT PRIMARY KEY,
                livestock_id INT NOT NULL,
                record_type VARCHAR(100) NOT NULL,
                description TEXT,
                medication VARCHAR(150),
                veterinarian VARCHAR(150),
                record_date DATE NOT NULL,
                next_due_date DATE,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                FOREIGN KEY (livestock_id)
                    REFERENCES livestock(id)
                    ON DELETE CASCADE
            )
        """)

        # ENVIRONMENTAL ALERTS
        cur.execute("""
            CREATE TABLE IF NOT EXISTS environmental_alerts (
                id BIGINT AUTO_INCREMENT PRIMARY KEY,
                device_id VARCHAR(80) NOT NULL,
                farm_location VARCHAR(150),
                temperature_c DECIMAL(6,2) NOT NULL,
                humidity_pct DECIMAL(6,2) NOT NULL,
                risk_level VARCHAR(30) NOT NULL,
                alert_message TEXT NOT NULL,
                status VARCHAR(20) DEFAULT 'Active',
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                    ON UPDATE CURRENT_TIMESTAMP,
                resolved_at TIMESTAMP NULL,

                INDEX idx_alert_status (status),
                INDEX idx_alert_location (farm_location),
                INDEX idx_alert_created (created_at)
            )
        """)

        con.commit()

    finally:
        cur.close()
        con.close()


# ==========================================
# SAVE SENSOR READING
# ==========================================

def save_reading(device, temp, humidity, farm_location=None):
    con = connect()
    cur = con.cursor()

    try:
        cur.execute("""
            INSERT INTO sensor_readings
            (device_id, temperature_c, humidity_pct, farm_location)
            VALUES (%s, %s, %s, %s)
        """, (device, temp, humidity, farm_location))

        con.commit()
        return cur.lastrowid

    finally:
        cur.close()
        con.close()


# ==========================================
# GET LATEST SENSOR READINGS
# ==========================================

def latest_readings(limit=50, farm_location=None):
    limit = max(1, min(int(limit), 200))

    con = connect()
    cur = con.cursor(dictionary=True)

    try:
        if farm_location:
            cur.execute("""
                SELECT id, device_id, temperature_c,
                       humidity_pct, farm_location, recorded_at
                FROM sensor_readings
                WHERE farm_location = %s
                ORDER BY recorded_at DESC
                LIMIT %s
            """, (farm_location, limit))

        else:
            cur.execute("""
                SELECT id, device_id, temperature_c,
                       humidity_pct, farm_location, recorded_at
                FROM sensor_readings
                ORDER BY recorded_at DESC
                LIMIT %s
            """, (limit,))

        rows = cur.fetchall()

        for row in rows:
            row["temperature_c"] = float(row["temperature_c"])
            row["humidity_pct"] = float(row["humidity_pct"])
            row["recorded_at"] = row["recorded_at"].isoformat(
                sep=" ", timespec="seconds"
            )

        return rows

    finally:
        cur.close()
        con.close()


# ==========================================
# REGISTER LIVESTOCK
# ==========================================

def register_livestock(
    tag,
    name,
    breed,
    gender,
    dob,
    location=None,
    farm_id=None
):
    con = connect()
    cur = con.cursor()

    try:
        cur.execute("""
            INSERT INTO livestock
            (
                animal_tag,
                animal_name,
                breed,
                gender,
                date_of_birth,
                farm_location,
                farm_id
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            tag,
            name,
            breed,
            gender,
            dob,
            location,
            farm_id
        ))

        con.commit()
        return cur.lastrowid

    finally:
        cur.close()
        con.close()


# ==========================================
# GET LIVESTOCK
# ==========================================

def get_livestock(farm_id=None):
    con = connect()
    cur = con.cursor(dictionary=True)

    try:
        if farm_id is not None:
            cur.execute("""
                SELECT
                    livestock.*,
                    farms.farm_name
                FROM livestock
                LEFT JOIN farms
                    ON livestock.farm_id = farms.id
                WHERE livestock.farm_id = %s
                ORDER BY livestock.created_at DESC
            """, (farm_id,))

        else:
            cur.execute("""
                SELECT
                    livestock.*,
                    farms.farm_name
                FROM livestock
                LEFT JOIN farms
                    ON livestock.farm_id = farms.id
                ORDER BY livestock.created_at DESC
            """)

        return cur.fetchall()

    finally:
        cur.close()
        con.close()


# ==========================================
# SAVE ANIMAL HEALTH RECORD
# ==========================================

def save_health_record(
    livestock_id,
    record_type,
    description,
    medication,
    veterinarian,
    record_date,
    next_due_date
):
    con = connect()
    cur = con.cursor()

    try:
        cur.execute("""
            INSERT INTO health_records
            (
                livestock_id,
                record_type,
                description,
                medication,
                veterinarian,
                record_date,
                next_due_date
            )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
        """, (
            livestock_id,
            record_type,
            description,
            medication,
            veterinarian,
            record_date,
            next_due_date
        ))

        con.commit()
        return cur.lastrowid

    finally:
        cur.close()
        con.close()


# ==========================================
# GET ANIMAL HEALTH RECORDS
# ==========================================

def get_animal_health_records(livestock_id):
    con = connect()
    cur = con.cursor(dictionary=True)

    try:
        cur.execute("""
            SELECT *
            FROM health_records
            WHERE livestock_id = %s
            ORDER BY record_date DESC
        """, (livestock_id,))

        return cur.fetchall()

    finally:
        cur.close()
        con.close()


# ==========================================
# REGISTER FARM
# ==========================================

def register_farm(farm_name, farm_location, description=None):
    con = connect()
    cur = con.cursor()

    try:
        cur.execute("""
            INSERT INTO farms
            (farm_name, farm_location, description)
            VALUES (%s, %s, %s)
        """, (farm_name, farm_location, description))

        con.commit()
        return cur.lastrowid

    finally:
        cur.close()
        con.close()


# ==========================================
# GET REGISTERED FARMS
# ==========================================

def get_registered_farms():
    con = connect()
    cur = con.cursor(dictionary=True)

    try:
        cur.execute("""
            SELECT
                id,
                farm_name,
                farm_location,
                description,
                created_at
            FROM farms
            ORDER BY created_at DESC
        """)

        return cur.fetchall()

    finally:
        cur.close()
        con.close()


# ==========================================
# SAVE OR UPDATE ENVIRONMENTAL ALERT
# PREVENTS DUPLICATE ACTIVE ALERTS
# ==========================================

def save_environmental_alert(
    device_id,
    farm_location,
    temperature,
    humidity,
    risk_level,
    alert_message
):
    con = connect()
    cur = con.cursor(dictionary=True)

    try:
        # Normal conditions resolve any existing active alert
        if risk_level == "normal":
            cur.execute("""
                UPDATE environmental_alerts
                SET
                    status = 'Resolved',
                    resolved_at = CURRENT_TIMESTAMP
                WHERE device_id = %s
                AND farm_location <=> %s
                AND status = 'Active'
            """, (device_id, farm_location))

            con.commit()

            return {
                "action": "resolved",
                "message": "Active environmental alerts resolved."
            }

        # Check whether this device already has an active alert
        cur.execute("""
            SELECT id
            FROM environmental_alerts
            WHERE device_id = %s
            AND farm_location <=> %s
            AND status = 'Active'
            ORDER BY id DESC
            LIMIT 1
            FOR UPDATE
        """, (device_id, farm_location))

        existing = cur.fetchone()

        if existing:
            # Update existing alert instead of creating duplicates
            cur.execute("""
                UPDATE environmental_alerts
                SET
                    temperature_c = %s,
                    humidity_pct = %s,
                    risk_level = %s,
                    alert_message = %s
                WHERE id = %s
            """, (
                temperature,
                humidity,
                risk_level,
                alert_message,
                existing["id"]
            ))

            con.commit()

            return {
                "action": "updated",
                "alert_id": existing["id"]
            }

        # Create a new alert
        cur.execute("""
            INSERT INTO environmental_alerts
            (
                device_id,
                farm_location,
                temperature_c,
                humidity_pct,
                risk_level,
                alert_message,
                status
            )
            VALUES (%s, %s, %s, %s, %s, %s, 'Active')
        """, (
            device_id,
            farm_location,
            temperature,
            humidity,
            risk_level,
            alert_message
        ))

        con.commit()

        return {
            "action": "created",
            "alert_id": cur.lastrowid
        }

    finally:
        cur.close()
        con.close()


# ==========================================
# GET ENVIRONMENTAL ALERTS
# SUPPORTS FARM AND STATUS FILTERING
# ==========================================

def get_environmental_alerts(
    limit=100,
    farm_location=None,
    status=None
):
    limit = max(1, min(int(limit), 500))

    con = connect()
    cur = con.cursor(dictionary=True)

    try:
        query = """
            SELECT *
            FROM environmental_alerts
            WHERE 1 = 1
        """

        params = []

        if farm_location:
            query += " AND farm_location = %s"
            params.append(farm_location)

        if status:
            query += " AND status = %s"
            params.append(status)

        query += " ORDER BY created_at DESC LIMIT %s"
        params.append(limit)

        cur.execute(query, tuple(params))

        alerts = cur.fetchall()

        for alert in alerts:
            alert["temperature_c"] = float(alert["temperature_c"])
            alert["humidity_pct"] = float(alert["humidity_pct"])

            for field in (
                "created_at",
                "updated_at",
                "resolved_at"
            ):
                if alert[field]:
                    alert[field] = alert[field].isoformat(
                        sep=" ", timespec="seconds"
                    )

        return alerts

    finally:
        cur.close()
        con.close()
