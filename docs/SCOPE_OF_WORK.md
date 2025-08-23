# 📜 Scope of Work — GrayWire Threat Intelligence Correlation Engine

**Project:** GrayWire  
**Owner:** Vardhan-225  
**Phase:** 0 (Inception & MVP)  
**Document Version:** 1.0  
**Last Updated:** August 23, 2025  

---

## 🔍 Objective

GrayWire is an intelligent, rate-aware, source-agnostic Threat Intelligence Correlation Engine.  
It ingests threat feeds from multiple sources, enforces responsible usage (rate limits & caching), and outputs prioritized, enriched, and summarized threat insights for security analysts and automation systems.

This document outlines the precise scope of GrayWire's architecture, including core responsibilities, data handling pipelines, and MVP milestones.

---

## 🎯 Core Goals

1. **Unified Ingestion** of CTI data across APIs, static feeds, pastebins, and human-curated indicators.
2. **Rate-Limited Fetching** with caching and back-off strategies to prevent provider bans.
3. **Correlation Engine** to link threat indicators (IP, Hash, Domain) across sources.
4. **Summarization & Delivery** of high-confidence, contextual threat reports.
5. **Human & Machine Use**: output designed for both SOC analysts and SIEM/SOAR ingestion.

---

## 🧱 Key Functional Components

| Layer | Responsibility |
|-------|----------------|
| 🧠 Agent Layer | Modular fetchers for each threat feed source (API, HTML, RSS, CSV) |
| 🧊 Rate Control Layer | Per-source configuration of rate limits, retries, ban detection, token reuse |
| 📦 Normalization Layer | Convert all feeds to a structured schema: `Indicator`, `Type`, `Industry`, `Source`, `Timestamp`, `Confidence`, `Tags`|
| 🔗 Correlation Layer | Match IOCs across feeds, enrich with reputation scores, pivot on indicator types |
| ✍️ Summarization Layer | Generate daily/incident reports, markdown output, email or webhook delivery |
| 🔒 Security Layer | Key rotation, source anonymity, output signing (future scope) |

---

## ⚙️ Technical Stack Overview

| Component | Tech |
|----------|------|
| Language | Python 3.11 |
| Agent Communication | Local modules (Phase 0), gRPC/REST (Phase 1) |
| Config | YAML-based declarative source config |
| Caching | SQLite local storage (Phase 0), Redis (Phase 1) |
| Delivery | Markdown reports, Email (SMTP), JSON via REST hook |
| Deployment | CLI utility (Phase 0), Microservice containers (Phase 2) |

---

## 📌 In-Scope (Phase 0)

✅ Agent for 2-3 open CTI sources (e.g., AbuseIPDB, AlienVault OTX, URLHaus)  
✅ Rate-limiting wrapper with caching fallback  
✅ IOC Normalization schema  
✅ Basic correlation on shared indicators  
✅ Summarized Markdown report generator  
✅ CLI interface for scheduled runs

---

## 🚫 Out-of-Scope (Phase 0)

❌ Realtime streaming ingestion  
❌ Integration with SIEM/SOAR platforms  
❌ Full web dashboard UI  
❌ Multi-user access control  
❌ Signature-based IOC validation (future)

---

## 🗺️ Milestone Phases

| Phase | Milestone | Description |
|-------|-----------|-------------|
| Phase 0 | **MVP CLI + Summarizer** | Local system that fetches, normalizes, correlates and summarizes 2-3 sources |
| Phase 1 | **Modular Agent System** | Decouple agent logic with async fetching, gRPC or REST API serving |
| Phase 2 | **SIEM/SOAR Integration** | Output normalized JSON into Splunk, Sentinel, etc. Add enrichment APIs |
| Phase 3 | **Dashboard & Scheduling** | Web UI for control, user roles, report visualization, dynamic tuning |

---

## 👥 Stakeholders

| Role | Description |
|------|-------------|
| **Security Analyst** | Receives actionable summaries, enriched indicators |
| **Detection Engineer** | Uses IOC correlations to write detection rules |
| **Threat Intel Teams** | Extends agents, builds custom correlation logic |
| **Automation Platforms** | Integrate JSON output into detection pipelines |

---

## 📘 Reference Use Cases

See [`USE_CASES.md`](./USE_CASES.md) for detailed motivation, personas, and scenarios.

---