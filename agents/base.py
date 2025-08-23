# agents/base.py

import time
from abc import ABC, abstractmethod


class BaseAgent(ABC):
    """
    Abstract Base Class for all threat intelligence agents.
    Enforces a standard interface and shared behavior.
    """

    def __init__(self, config: dict):
        self.config = config
        self.name = config.get("name", self.__class__.__name__)
        self.api_key = config.get("api_key")
        self.base_url = config.get("base_url", "")
        self.rate_limit = config.get("rate_limit", 1)  # requests per second
        self.cache_enabled = config.get("cache_enabled", True)

    @abstractmethod
    def fetch(self):
        """
        Fetch data from the threat intelligence source.
        Must be implemented by subclass.
        """
        raise NotImplementedError

    @abstractmethod
    def normalize(self, raw_data):
        """
        Convert raw feed data into unified IOC schema.
        Must be implemented by subclass.
        """
        raise NotImplementedError

    def log(self, message):
        print(f"[{self.name}] {message}")

    def cache_result(self, data):
        """
        Optionally cache results to file or memory.
        Can be overridden or ignored.
        """
        if self.cache_enabled:
            print(f"[{self.name}] Caching is enabled (stub).")
            # In Phase 1: implement file or Redis caching
        else:
            print(f"[{self.name}] Caching is disabled.")

    def throttle(self):
        """
        Enforce basic rate-limiting via sleep.
        """
        delay = 1 / self.rate_limit
        print(f"[{self.name}] Throttling for {delay:.2f} seconds...")
        time.sleep(delay)

    def run(self):
        """
        Standard agent workflow: fetch → normalize → cache → return
        """
        print(f"[{self.name}] Starting agent run.")
        self.throttle()
        raw_data = self.fetch()
        normalized_data = self.normalize(raw_data)
        self.cache_result(normalized_data)
        self.log(f"Run complete. Processed {len(normalized_data)} IOCs.")
        print("Processed IOCs:")
        for ioc in normalized_data:
            print(ioc)
        return normalized_data