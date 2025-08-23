# 🧩 GrayWire System Architecture

Project: GrayWire
Phase: 0 – Modular CLI-based MVP
Version: 1.0
Last Updated: August 23, 2025



## 🧠 High-Level Overview

GrayWire is an intelligent, modular Threat Intelligence Correlation Engine.
It ingests threat data from heterogeneous feeds, enforces responsible rate-limiting, normalizes formats into a canonical schema, performs cross-source correlation, and outputs enriched intelligence for security analysts or automation systems.

The system is designed around four guiding principles:
1.	**Isolation** — every layer is independent and testable.
2.	**Swappability** — components can be replaced without rewriting the entire pipeline.
3.	**CLI-first** — Phase 0 runs entirely from the command line for simplicity.
4.	**Statelessness** — all processing is ephemeral, with optional caching but no persistent state required.



## 🔄 Data Flow

flowchart LR

Agent[🔌 Source Agent] -->|Raw Feed| RateLimiter[🧊 Rate Control]
RateLimiter --> Normalizer[📦 Normalizer]
Normalizer --> Correlator[🔗 Correlation Engine]
Correlator --> Reporter[📝 Summarization Layer]
Reporter --> Output[📤 CLI Report / JSON / Email]

Step-by-step:
1.	Agent Layer pulls raw data from a CTI provider.
2.	Rate Control ensures feeds are not abused and provides retries/cache.
3.	Normalizer transforms varied inputs into a strict schema.
4.	Correlation Engine links recurring indicators across sources.
5.	Summarizer produces human-readable and machine-parseable reports.



## 🧱 Architectural Layers

### 1. 🔌 Agent Layer
	•	Purpose: Responsible for fetching raw data from CTI providers.
	•	Inputs: None — fetches on demand.
	•	Outputs: Unstructured or semi-structured data (JSON, CSV, RSS, HTML).
	•	Design Characteristics:
	•	Each agent is a self-contained Python module inside agents/.
	•	Each agent is configured via YAML (config/agent_name.yaml).
	•	Shared contract: fetch() -> List[RawItem].
	•	Examples:
	•	abuseipdb_agent.py → fetches IP abuse reports.
	•	urlhaus_agent.py → fetches malicious URL datasets.



### 2. 🧊 Rate Control Layer
	•	Purpose: Protects both GrayWire and the external providers from excessive requests.
	•	Features:
	•	Rate-limiting algorithms: token bucket or leaky bucket.
	•	Resilience: exponential backoff, retry logic.
	•	Abuse detection: handles provider bans (HTTP 429, captcha pages).
	•	Caching: maintains a local SQLite fallback (cache/sqlite.db).
	•	Implementation:
	•	Exposed as a middleware wrapper: RateLimiter(agent_id: str)
	•	Wraps around agent fetch calls to enforce access rules.



### 3. 📦 Normalization Layer
	•	Purpose: Standardizes heterogeneous feeds into GrayWire’s canonical schema.
	•	Output Schema (MVP):

```json
{
  "indicator": "1.2.3.4",
  "type": "IP",
  "source": "AbuseIPDB",
  "industry": ["Finance"],
  "timestamp": "2025-08-22T23:54:00Z",
  "confidence": 80,
  "tags": ["botnet", "scanner"],
  "geo": "US",
  "tlp": "white",
  "malware_family": "Mirai"
}
```

	•	Validation:
	•	Enforced by pydantic or marshmallow.
	•	Any malformed field results in rejection or quarantine.
	•	Benefits:
	•	Downstream layers can assume strict, predictable structure.
	•	Easy to extend by adding new fields in normalized_model.py.



### 4. 🔗 Correlation Layer
	•	Purpose: Identifies repeated or multi-source indicators of compromise (IOCs).
	•	Logic:
	•	Match indicators (indicator, type).
	•	Track number of distinct sources.
	•	Boost confidence if multiple feeds confirm the same IOC.
	•	Confidence Formula (Phase 0):

score = base_confidence + (#sources * 10)

	•	Future Enhancements:
	•	Enrich indicators with external threat DBs.
	•	Introduce weighted source credibility scores.
	•	Apply clustering for campaign-level correlation.



### 5. 📝 Summarization Layer
	•	Purpose: Turns raw correlations into analyst-friendly intelligence.
	•	Supported Formats:
	•	Markdown (.md) — human reports.
	•	Plaintext — email body.
	•	JSON — machine-readable export.
	•	Features:
	•	Group by indicator type (IP, Domain, Hash).
	•	Highlight multi-source hits in reports.
	•	Configurable modes: daily batch summary or incident-based run.



## 🛠️ Deployment Structure (Phase 0)

```
graywire/
├── agents/                      # Modular threat source fetchers
│   ├── abuseipdb_agent.py       # CTI Agent for AbuseIPDB
│   ├── urlhaus_agent.py      	 # CTI Agent for UrlHaus
│   ├── otx_agent.py       		 # CTI Agent for AlienVaultOTX
│   └── base.py                  # Base class or utils for all agents
│
├── api/                         # (Future) External API endpoints
│   └── __init__.py              # Placeholder for Phase 1+ (REST/gRPC)
│
├── config/                      # Configs per feed or global runtime
│   └── config.yaml              # Central YAML config (Phase 0)
│ 	└── requirements.txt		 # Central txt Config (Phase 0)
│
├── core/                        # Core logic for processing & correlation
│   ├── correlator.py            # Correlation logic across agents
│   ├── normalizer.py            # Schema harmonization logic
│   └── rate_limiter.py          # Token buckets / burst handling
│
├── data/                        # Raw data, logs, archive, correlated future database
│   ├── archive/                 
│   └── correlated/              
│   └── logs/                    
│   └── normalized/              
│
├── docs/                        # Internal documentation
│   ├── ARCHITECTURE.md
│   ├── GRAYWIRE.md
│   ├── SCOPE_OF_WORK.md
│   └── USE_CASES.md
│
├── llm/                         # Optional summarization using LLMs
│   └── summarizer.py            # Language-based summarizer logic
│
├── output/                      # Human + machine readable outputs
│   ├── email_sender.py          # SMTP-based report dispatch
│   ├── json_report.py           # JSON format generator
│   └── markdown_report.py       # Human-readable Markdown summary
│
├── visualizer/                  # Placeholder for future dashboards
│   └── __init__.py              # (Phase 2–3)
│
├── .gitignore
├── LICENSE
├── main.py                      # CLI runner entry point
├── README.md
```




## 🧪 Extensibility Principles

| Principle         | Strategy                                                                              |
|-------------------|---------------------------------------------------------------------------------------|
| Modular Agents    | All agents share a fetcher contract (`fetch() -> List[RawItem]`).                     |
| Pluggable Schema  | Add fields in `normalized_model.py` and update parsing logic.                         |
| CLI-first MVP     | End-to-end testing without infrastructure overhead.                                   |
| Stateless Design  | No queues or threads in Phase 0; state only exists in SQLite cache.                   |




## 🚧 Future Engineering Roadmap
	•	Phase 1:
	•	Agent-as-a-Service (gRPC-based microservices).
	•	Storage abstraction (PostgreSQL, Redis).
	•	Phase 2:
	•	Correlation engine with ML-based clustering.
	•	Real-time streaming support (Kafka/EventBus).
	•	Phase 3:
	•	Web dashboard for analysts.
	•	Zero-trust feed authentication.
	•	Full decoupled EventBus (inspired by InfraSpectre).



## 📎 Related Files
[`SCOPE_OF_WORK.md`](./SCOPE_OF_WORK.md) 
[`USE_CASES.md`](./USE_CASES.md) 

