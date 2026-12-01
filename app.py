import os

from flask import (
    Flask,
    jsonify,
    render_template,
    request,
    redirect,
    url_for,
    flash
)

from dotenv import load_dotenv

from db import (
    initialise,
    save_reading,
    latest_readings,
    connect,
    register_livestock as save_livestock_record,
    get_livestock as fetch_livestock,
    save_health_record,
    get_animal_health_records,
    register_farm,
    get_registered_farms,
    save_environmental_alert,
    get_environmental_alerts
)

from risk import indicator, health_record_alerts


load_dotenv()

app = Flask(__name__)

app.secret_key = os.getenv(
    "SECRET_KEY",
    "development-only-change-this"
)


# =====================================================
# HOME DASHBOARD
# =====================================================

@app.get("/")
def home():
    return render_template("index.html")


# =====================================================
# FARM MANAGEMENT PAGE
# =====================================================

@app.route("/farms")
def farms_page():
    return render_template("farms.html")


# =====================================================
# SYSTEM HEALTH CHECK
# =====================================================

@app.get("/api/health")
def health():
    return jsonify({"status": "ok"})


# =====================================================
# ADD SENSOR READING
# AUTOMATIC ENVIRONMENTAL ALERT GENERATION
# =====================================================

@app.post("/api/readings")
def add_reading():

    data = request.get_json(silent=True) or {}

    try:

        device = str(data["device_id"]).strip()

        temp = float(data["temperature_c"])

        humidity = float(data["humidity_pct"])

        farm_location = str(
            data.get("farm_location", "")
        ).strip()

    except (KeyError, TypeError, ValueError):

        return jsonify({
            "error": (
                "Provide device_id, temperature_c "
                "and humidity_pct"
            )
        }), 400

    if (
        not device
        or len(device) > 80
        or not -20 <= temp <= 80
        or not 0 <= humidity <= 100
    ):

        return jsonify({
            "error": "Invalid device ID, temperature or humidity range"
        }), 400

    try:

        # Save sensor reading
        row_id = save_reading(
            device,
            temp,
            humidity,
            farm_location
        )

        # Evaluate environmental conditions
        environmental_status = indicator(
            temp,
            humidity
        )

        risk_level = environmental_status["level"]

        reasons = environmental_status["reasons"]

        # Prepare alert message
        if reasons:

            alert_message = " ".join(reasons)

        else:

            alert_message = (
                "Environmental conditions returned to normal."
            )

        # Save, update or automatically resolve alert
        alert_result = save_environmental_alert(
            device,
            farm_location,
            temp,
            humidity,
            risk_level,
            alert_message
        )

        return jsonify({

            "message": "Sensor reading saved successfully",

            "id": row_id,

            "indicator": environmental_status,

            "alert": alert_result

        }), 201

    except Exception:

        app.logger.exception(
            "Sensor reading or environmental alert processing failed"
        )

        return jsonify({
            "error": "Could not process sensor reading"
        }), 500


# =====================================================
# GET SENSOR READINGS
# SUPPORTS FARM-SPECIFIC FILTERING
# =====================================================

@app.get("/api/readings")
def readings():

    try:

        limit = request.args.get(
            "limit",
            50,
            type=int
        )

        farm_location = request.args.get(
            "farm_location",
            default=None,
            type=str
        )

        if farm_location:
            farm_location = farm_location.strip()

        rows = latest_readings(
            limit,
            farm_location
        )

        for row in rows:

            row["indicator"] = indicator(
                row["temperature_c"],
                row["humidity_pct"]
            )

        return jsonify(rows)

    except Exception:

        app.logger.exception(
            "Could not retrieve sensor readings"
        )

        return jsonify({
            "error": "Could not read database"
        }), 500


# =====================================================
# GET ENVIRONMENTAL ALERTS
# SUPPORTS FARM AND STATUS FILTERING
# =====================================================

@app.get("/api/environmental-alerts")
def environmental_alerts():

    try:

        limit = request.args.get(
            "limit",
            100,
            type=int
        )

        farm_location = request.args.get(
            "farm_location",
            default=None,
            type=str
        )

        status = request.args.get(
            "status",
            default=None,
            type=str
        )

        if farm_location:
            farm_location = farm_location.strip()

        if status:

            status = status.strip().capitalize()

            if status not in ("Active", "Resolved"):

                return jsonify({
                    "error": "Status must be Active or Resolved"
                }), 400

        alerts = get_environmental_alerts(
            limit=limit,
            farm_location=farm_location,
            status=status
        )

        return jsonify({

            "total_alerts": len(alerts),

            "alerts": alerts

        })

    except Exception:

        app.logger.exception(
            "Could not retrieve environmental alerts"
        )

        return jsonify({
            "error": "Could not retrieve environmental alerts"
        }), 500


# =====================================================
# GET REGISTERED FARM LOCATIONS
# =====================================================

@app.get("/api/farms")
def get_farms():

    connection = None
    cursor = None

    try:

        connection = connect()

        cursor = connection.cursor(dictionary=True)

        cursor.execute("""
            SELECT farm_location
            FROM sensor_readings
            WHERE farm_location IS NOT NULL
            AND farm_location != ''

            UNION

            SELECT farm_location
            FROM livestock
            WHERE farm_location IS NOT NULL
            AND farm_location != ''

            ORDER BY farm_location
        """)

        farms = cursor.fetchall()

        return jsonify(farms)

    except Exception:

        app.logger.exception(
            "Could not retrieve farm locations"
        )

        return jsonify({
            "error": "Could not retrieve farms"
        }), 500

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()


# =====================================================
# FARM REGISTRATION API
# =====================================================

@app.route("/api/register-farm", methods=["POST"])
def create_farm():

    try:

        data = request.get_json(silent=True) or request.form

        farm_name = str(
            data.get("farm_name", "")
        ).strip()

        farm_location = str(
            data.get("farm_location", "")
        ).strip()

        description = str(
            data.get("description", "")
        ).strip()

        if not farm_name or not farm_location:

            return jsonify({
                "error": "Farm name and location are required"
            }), 400

        farm_id = register_farm(
            farm_name,
            farm_location,
            description
        )

        return jsonify({

            "message": "Farm registered successfully",

            "farm_id": farm_id

        }), 201

    except Exception:

        app.logger.exception(
            "Farm registration failed"
        )

        return jsonify({
            "error": "Could not register farm"
        }), 500


# =====================================================
# GET REGISTERED FARMS
# =====================================================

@app.route("/api/registered-farms", methods=["GET"])
def registered_farms():

    try:

        farms = get_registered_farms()

        for farm in farms:

            if farm.get("created_at"):

                farm["created_at"] = farm["created_at"].isoformat(
                    sep=" ",
                    timespec="seconds"
                )

        return jsonify(farms)

    except Exception:

        app.logger.exception(
            "Could not retrieve registered farms"
        )

        return jsonify({
            "error": "Could not retrieve farms"
        }), 500


# =====================================================
# LIVESTOCK MANAGEMENT API
# SUPPORTS FARM FILTERING
# =====================================================

@app.get("/api/livestock")
def get_livestock():

    try:

        farm_id = request.args.get(
            "farm_id",
            default=None,
            type=int
        )

        animals = fetch_livestock(farm_id)

        return jsonify(animals)

    except Exception:

        app.logger.exception(
            "Could not retrieve livestock"
        )

        return jsonify({
            "error": "Could not retrieve livestock"
        }), 500


# =====================================================
# REGISTER LIVESTOCK THROUGH API
# =====================================================

@app.post("/api/livestock")
def register_livestock():

    data = request.get_json(silent=True) or {}

    try:

        tag = str(data["animal_tag"]).strip()

        name = str(
            data.get("animal_name", "")
        ).strip()

        breed = str(
            data.get("breed", "")
        ).strip()

        gender = str(
            data["gender"]
        ).strip()

        dob = data.get("date_of_birth") or None

        location = str(
            data.get("farm_location", "")
        ).strip()

        farm_id = data.get("farm_id")

        if farm_id in ("", None):
            farm_id = None

        else:
            farm_id = int(farm_id)

        if (
            not tag
            or gender not in ("Male", "Female")
            or not breed
        ):

            return jsonify({
                "error": "Valid animal tag, breed and gender are required"
            }), 400

        animal_id = save_livestock_record(
            tag,
            name or None,
            breed,
            gender,
            dob,
            location or None,
            farm_id
        )

        return jsonify({

            "message": "Livestock registered successfully",

            "id": animal_id,

            "farm_id": farm_id

        }), 201

    except (ValueError, TypeError):

        return jsonify({
            "error": "Invalid farm ID or registration data"
        }), 400

    except Exception:

        app.logger.exception(
            "Livestock registration failed"
        )

        return jsonify({
            "error": "Registration failed. Check the data and animal tag."
        }), 500


# =====================================================
# UPDATE ANIMAL HEALTH STATUS
# =====================================================

@app.patch("/api/livestock/<int:animal_id>/health")
def update_health(animal_id):

    data = request.get_json(silent=True) or {}

    status = str(
        data.get("health_status", "")
    ).strip()

    allowed = (
        "Healthy",
        "Under Observation",
        "Needs Veterinary Attention"
    )

    if status not in allowed:

        return jsonify({
            "error": "Invalid health status"
        }), 400

    connection = None
    cursor = None

    try:

        connection = connect()

        cursor = connection.cursor()

        cursor.execute("""
            UPDATE livestock
            SET health_status = %s
            WHERE id = %s
        """, (status, animal_id))

        connection.commit()

        updated = cursor.rowcount

        if updated == 0:

            return jsonify({
                "error": "Animal not found"
            }), 404

        return jsonify({
            "message": "Health status updated successfully"
        })

    except Exception:

        app.logger.exception(
            "Health update failed"
        )

        return jsonify({
            "error": "Could not update health status"
        }), 500

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()


# =====================================================
# LIVESTOCK PAGE
# SUPPORTS FARM FILTERING
# =====================================================

@app.get("/livestock")
def livestock_page():

    farm_id = request.args.get(
        "farm_id",
        default=None,
        type=int
    )

    animals = fetch_livestock(farm_id)

    farms = get_registered_farms()

    return render_template(
        "livestock.html",
        animals=animals,
        farms=farms,
        selected_farm_id=farm_id
    )


# =====================================================
# REGISTER LIVESTOCK THROUGH WEB FORM
# =====================================================

@app.post("/livestock/register")
def livestock_register():

    tag = request.form.get(
        "animal_tag", ""
    ).strip()

    name = request.form.get(
        "animal_name", ""
    ).strip()

    breed = request.form.get(
        "breed", ""
    ).strip()

    gender = request.form.get(
        "gender", ""
    ).strip()

    dob = request.form.get(
        "date_of_birth"
    ) or None

    location = request.form.get(
        "farm_location", ""
    ).strip()

    farm_id = request.form.get(
        "farm_id"
    )

    try:

        if farm_id:
            farm_id = int(farm_id)

        else:
            farm_id = None

        if (
            not tag
            or not breed
            or gender not in ("Male", "Female")
        ):

            flash(
                "Please complete all required fields.",
                "error"
            )

            return redirect(url_for("livestock_page"))

        save_livestock_record(
            tag,
            name,
            breed,
            gender,
            dob,
            location or None,
            farm_id
        )

        flash(
            "Livestock registered successfully!",
            "success"
        )

    except Exception:

        app.logger.exception(
            "Livestock registration failed"
        )

        flash(
            "Registration failed. Check the farm, animal tag and database.",
            "error"
        )

    return redirect(url_for("livestock_page"))


# =====================================================
# ANIMAL HEALTH RECORDS PAGE
# =====================================================

@app.get("/livestock/<int:livestock_id>/health")
def animal_health_page(livestock_id):

    animals = fetch_livestock()

    animal = next(
        (
            a for a in animals
            if a["id"] == livestock_id
        ),
        None
    )

    if animal is None:
        return "Animal not found", 404

    records = get_animal_health_records(livestock_id)

    alerts = health_record_alerts(records)

    return render_template(
        "health_records.html",
        animal=animal,
        records=records,
        alerts=alerts
    )


# =====================================================
# SAVE ANIMAL HEALTH RECORD
# =====================================================

@app.post("/livestock/<int:livestock_id>/health")
def save_animal_health(livestock_id):

    record_type = request.form.get(
        "record_type", ""
    ).strip()

    description = request.form.get(
        "description", ""
    ).strip()

    medication = request.form.get(
        "medication", ""
    ).strip()

    veterinarian = request.form.get(
        "veterinarian", ""
    ).strip()

    record_date = request.form.get(
        "record_date"
    ) or None

    next_due_date = request.form.get(
        "next_due_date"
    ) or None

    if not record_type or not record_date:

        flash(
            "Record type and record date are required.",
            "error"
        )

        return redirect(url_for(
            "animal_health_page",
            livestock_id=livestock_id
        ))

    try:

        save_health_record(
            livestock_id,
            record_type,
            description,
            medication,
            veterinarian,
            record_date,
            next_due_date
        )

        flash(
            "Health record saved successfully!",
            "success"
        )

    except Exception:

        app.logger.exception(
            "Health record saving failed"
        )

        flash(
            "Could not save health record.",
            "error"
        )

    return redirect(url_for(
        "animal_health_page",
        livestock_id=livestock_id
    ))


# =====================================================
# DASHBOARD FARM LIST
# RETURNS REGISTERED FARMS WITH THEIR IDs
# =====================================================

@app.get("/api/dashboard-farms")
def dashboard_farms():

    try:

        farms = get_registered_farms()

        for farm in farms:

            if farm.get("created_at"):

                farm["created_at"] = farm["created_at"].isoformat(
                    sep=" ",
                    timespec="seconds"
                )

        return jsonify(farms)

    except Exception:

        app.logger.exception(
            "Dashboard farm retrieval failed"
        )

        return jsonify({
            "error": "Could not retrieve dashboard farms"
        }), 500


# =====================================================
# FARM-LEVEL DASHBOARD ANALYTICS
# LIVESTOCK AND HEALTH RECORD COUNTS
# =====================================================

@app.get("/api/dashboard-stats")
def dashboard_stats():

    farm_id = request.args.get(
        "farm_id",
        default=None,
        type=int
    )

    connection = None
    cursor = None

    try:

        connection = connect()

        cursor = connection.cursor(dictionary=True)

        # COUNT REGISTERED LIVESTOCK

        if farm_id:

            cursor.execute("""
                SELECT COUNT(*) AS total_livestock
                FROM livestock
                WHERE farm_id = %s
            """, (farm_id,))

        else:

            cursor.execute("""
                SELECT COUNT(*) AS total_livestock
                FROM livestock
            """)

        livestock_result = cursor.fetchone()

        # COUNT HEALTH RECORDS

        if farm_id:

            cursor.execute("""
                SELECT COUNT(*) AS total_health_records
                FROM health_records hr

                INNER JOIN livestock l
                    ON hr.livestock_id = l.id

                WHERE l.farm_id = %s
            """, (farm_id,))

        else:

            cursor.execute("""
                SELECT COUNT(*) AS total_health_records
                FROM health_records
            """)

        health_result = cursor.fetchone()

        return jsonify({

            "total_livestock":
                livestock_result["total_livestock"],

            "total_health_records":
                health_result["total_health_records"]

        })

    except Exception:

        app.logger.exception(
            "Dashboard analytics failed"
        )

        return jsonify({
            "error": "Could not retrieve dashboard statistics"
        }), 500

    finally:

        if cursor:
            cursor.close()

        if connection:
            connection.close()


# =====================================================
# APPLICATION STARTUP
# KEEP THIS AT THE VERY BOTTOM
# =====================================================

if __name__ == "__main__":

    initialise()

    app.run(
        host=os.getenv("HOST", "127.0.0.1"),
        port=int(os.getenv("PORT", "5000")),
        debug=os.getenv("FLASK_DEBUG", "false").lower() == "true"
    )