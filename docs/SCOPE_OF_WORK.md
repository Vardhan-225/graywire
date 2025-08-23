# 📜 Scope of Work — GrayWire Threat Intelligence Correlation Engine

**Project:** GrayWire  
**Owner:** Vardhan-225  
**Phase:** 0 (Inception & MVP)  
**Document Version:** 1.1  
**Last Updated:** August 23, 2025  

---

## 🔍 Objective

GrayWire is an intelligent, rate-aware, source-agnostic Threat Intelligence Correlation Engine.  
It ingests threat feeds from diverse sources, enforces responsible usage (rate limits & caching), and outputs prioritized, enriched, and contextual threat insights for security analysts and automation platforms.

This document defines the scope, architectural boundaries, responsibilities, and phased rollout of GrayWire, beginning with a lightweight CLI-based MVP.

---

## 🎯 Core Goals

1. **Unified Ingestion** of CTI data across APIs, static feeds, pastebins, and curated indicator lists.
2. **Rate-Limited Fetching** to comply with provider policies, prevent bans, and ensure stable operation.
3. **Correlation Engine** to link threat indicators (IP, Hash, Domain) across multiple sources.
4. **Structured Reporting** to summarize threats by confidence, industry relevance, and priority.
5. **Human & Machine Ready Output** for SOC analysts and security automation systems alike.

---

## 🧱 Key Functional Components

| Layer | Responsibility |
|-------|----------------|
| 🧠 Agent Layer | Modular fetchers for each CTI source (API, RSS, JSON, CSV, HTML) |
| 🧊 Rate Control Layer | Configurable limits, retry logic, token reuse, and ban protection |
| 📦 Normalization Layer | Convert all feeds into a unified schema with fields:  
→ `Indicator`, `Type`, `Industry`, `Source`, `Timestamp`, `Confidence`, `Tags`, `Geo`, `MalwareFamily`, `TLP` |
| 🔗 Correlation Layer | Identify IOCs repeated across sources, link with threat families, tag severity |
| 🛢 Data Layer | (Phase 1) Structured storage backend to support persistence, querying, versioning |
| ✍️ Summarization Layer | Output human-readable reports (Markdown, Email) and machine-readable formats (JSON) |
| 🔒 Security Layer | Source privacy options, signing outputs, future support for zero-trust feed processing |

---

## ⚙️ Technical Stack Overview

| Component | Tech |
|----------|------|
| Language | Python 3.11 |
| Agent Communication | Local modules (Phase 0), gRPC or REST APIs (Phase 1) |
| Config | Declarative YAML-based source profiles |
| Caching | SQLite (Phase 0), Redis or LMDB (Phase 1) |
| Data Storage | TBD (Phase 1) — Candidates: PostgreSQL, DuckDB, TimescaleDB |
| Delivery | Markdown reports, Email (SMTP), JSON via local file or webhook |
| Deployment | CLI binary (Phase 0), Docker-based microservices (Phase 2) |

---

## 📌 In-Scope (Phase 0)

✅ 2–3 CTI source agents (AbuseIPDB, OTX, URLHaus)  
✅ Rate-limited fetching with local cache fallback  
✅ IOC Normalization Schema (core metadata + industry enrichment)  
✅ Simple correlation on shared IOCs (IP/Domain/Hash)  
✅ Report generator (Markdown + optional JSON)  
✅ Command-line interface (CLI) for runs and configs

---

## 🚫 Out-of-Scope (Phase 0)

❌ Streaming ingestion or WebSocket feeds  
❌ Database-driven storage or dynamic querying  
❌ Multi-user dashboard / web UI  
❌ Alert prioritization engine  
❌ Advanced machine learning (heuristics only)

---

## ⚠️ Data Handling Considerations

- Incoming feeds may be:
  - Structured (JSON, CSV, STIX)
  - Semi-structured (HTML, RSS)
  - Unstructured (pastebin, blog indicators)

- **Initial Phase Strategy:**
  - Agents parse & normalize in-memory
  - Cache raw responses locally (for troubleshooting)
  - Retain deduplicated IOCs per run in JSON

- **Schema Evolution Ready:** Normalization logic designed for future expansion with:
  - `ThreatFamily`, `GeoLocation`, `Industry`, `SourceReliability`, `CampaignID`

---

## 🗺️ Milestone Phases

| Phase | Milestone | Description |
|-------|-----------|-------------|
| **Phase 0** | MVP CLI + Summarizer | Local system fetching, correlating, summarizing 2–3 sources |
| **Phase 1** | Database & Modular System | Persistent storage, modular agents with async support |
| **Phase 2** | External Integrations | SOAR/SIEM compatibility, export plugins |
| **Phase 3** | Dashboard + RBAC | Full-featured web UI, analyst roles, tuning & visual reports |

---

## 👥 Stakeholders

| Role | Description |
|------|-------------|
| Security Analyst | Consumes summarized reports for action |
| Detection Engineer | Uses linked IOCs to author detection rules |
| Threat Intel Teams | Expand GrayWire with custom agents |
| Automation Systems | Ingest JSON-formatted IOCs into broader workflows |

---

## 📘 Reference Use Cases

See [`USE_CASES.md`](./USE_CASES.md) for scenarios and real-world motivation behind GrayWire.

---