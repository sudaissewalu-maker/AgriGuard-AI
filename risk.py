from datetime import date
def indicator(temp_c, humidity_pct):
    """
    Demonstration-only environmental monitoring rules.
    These are NOT veterinary thresholds or animal-health diagnoses.
    """

    reasons = []

    # Temperature monitoring
    if temp_c >= 38:
        reasons.append(
            "Critical ambient temperature detected under demo rules."
        )
    elif temp_c >= 35:
        reasons.append(
            "High ambient temperature detected under demo rules."
        )

    # Humidity monitoring
    if humidity_pct >= 90:
        reasons.append(
            "Critical ambient humidity detected under demo rules."
        )
    elif humidity_pct >= 80:
        reasons.append(
            "High ambient humidity detected under demo rules."
        )

    # Determine environmental indicator level
    if temp_c >= 38 or humidity_pct >= 90:
        level = "critical"

    elif temp_c >= 35 and humidity_pct >= 80:
        level = "attention"

    elif temp_c >= 35 or humidity_pct >= 80:
        level = "watch"

    else:
        level = "normal"

    return {
        "level": level,
        "reasons": reasons,
        "notice": (
            "Environmental monitoring indicator only. "
            "Not a veterinary threshold or animal-health diagnosis."
        )
    }


def health_record_alerts(records):
    """
    Identify overdue and upcoming animal health follow-ups.
    """

    today = date.today()
    alerts = []

    for record in records:

        due_date = record.get("next_due_date")

        if not due_date:
            continue

        if isinstance(due_date, str):
            due_date = date.fromisoformat(due_date)

        days_remaining = (due_date - today).days

        if days_remaining < 0:

            alerts.append({
                "level": "high",
                "message": (
                    f"{record['record_type']} follow-up is overdue."
                ),
                "due_date": str(due_date),
                "days_overdue": abs(days_remaining)
            })

        elif days_remaining <= 7:

            alerts.append({
                "level": "medium",
                "message": (
                    f"{record['record_type']} follow-up is due soon."
                ),
                "due_date": str(due_date),
                "days_remaining": days_remaining
            })

    return alerts
