import json
from datetime import datetime

def generate_report(data: dict) -> dict:
    report = {
        "Indicator": data.get("title"),
        "Summary": data.get("summary"),
        "Type": data.get("Type"),
        "Source": data.get("Source"),
        "Tags": data.get("Tags"),
        "Confidence": data.get("Confidence"),
        "Industry": data.get("Industry"),
        "Link": data.get("link"),
        "Timestamp": data.get("Timestamp") or datetime.utcnow().isoformat()
    }
    import os
    os.makedirs("reports", exist_ok=True)
    with open("reports/latest_news_report.json", "a") as f:
        f.write(json.dumps(report) + "\n")
    return report
