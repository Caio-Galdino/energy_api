# energy_api

> A Python-based API designed for real-time power outage detection and grid status monitoring.

---

## About the Project

**energy_api** is a backend solution built in Python to monitor grid stability and diagnose power failures. The core objective of the API is to analyze incoming power status data and instantly determine whether an issue is a **localized fault** (e.g., a single building or sector issue) or a **widespread blackout** (complete power failure across the monitored area).

This tool is highly relevant for smart grid monitoring, infrastructure management, and automated incident reporting.

### Key Features
* **Outage Classification:** Automatically distinguishes between localized electrical faults and total grid blackouts.
* **Real-Time Status Monitoring:** Endpoints designed to receive and process power heartbeat signals from monitored nodes.
* **Diagnostic Reporting:** Returns clear, actionable status payloads indicating the scope and severity of the power failure.

### Tech Stack
* **Language:** Python 3.14
