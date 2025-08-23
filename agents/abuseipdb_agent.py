# agents/abuseipdb_agent.py

import requests
from agents.base import BaseAgent

class AbuseIPDBAgent(BaseAgent):
    def __init__(self, config):
        super().__init__(config=config)

    def fetch_data(self):
        self.log("Fetching data from AbuseIPDB...")
        url = self.config["endpoint"]
        headers = {
            "Key": self.config["api_key"],
            "Accept": "application/json"
        }
        params = {
            "confidenceMinimum": self.config.get("confidenceMinimum", 85),
            "limit": self.config.get("limit", 10)
        }

        try:
            response = requests.get(url, headers=headers, params=params)
            response.raise_for_status()
            return response.json().get("data", [])
        except Exception as e:
            self.log(f"Error fetching AbuseIPDB data: {e}")
            return []

    def normalize_data(self, raw_data):
        self.log("Normalizing AbuseIPDB data...")
        normalized = []
        for entry in raw_data:
            normalized.append({
                "Indicator": entry.get("ipAddress"),
                "Type": "IP",
                "Source": "AbuseIPDB",
                "Tags": ["abuse", "blacklisted"],
                "Confidence": entry.get("abuseConfidenceScore"),
                "Industry": "General",
                "Timestamp": entry.get("lastReportedAt")
            })
        return normalized

    def fetch(self):
        return self.fetch_data()

    def normalize(self, raw_data):
        return self.normalize_data(raw_data)