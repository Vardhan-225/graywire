# agents/dummy_agent.py

from agents.base import BaseAgent


class DummyAgent(BaseAgent):
    """
    A dummy agent for testing the BaseAgent contract.
    Simulates fetching and normalizing mock IOCs.
    """

    def fetch(self):
        print(f"[{self.name}] Fetching dummy data...")
        return [
            {"ip": "1.2.3.4", "threat": "botnet"},
            {"ip": "5.6.7.8", "threat": "malware"}
        ]

    def normalize(self, raw_data):
        print(f"[{self.name}] Normalizing data...")
        return [
            {
                "Indicator": entry["ip"],
                "Type": "IP",
                "Source": self.name,
                "Tags": [entry["threat"]],
                "Confidence": 85,
                "Industry": "General",
                "Timestamp": "2025-08-23T00:00:00Z"
            }
            for entry in raw_data
        ]