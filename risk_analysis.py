def analyze():

    try:

        with open("reports/nikto_report.txt", "r") as file:

            data = file.read().lower()

        if "critical" in data or "high" in data:
            return "HIGH"

        elif "apache" in data or "medium" in data:
            return "MEDIUM"

        else:
            return "LOW"

    except Exception:

        return "UNKNOWN"
