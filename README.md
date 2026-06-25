# Real-Time Data Observability & Active Governance Framework

An enterprise data control plane for a mission-critical financial threat detection pipeline. This framework pairs an active live streaming architecture with runtime data quality contract assertions and closed-loop incident management, shifting data governance from a passive documentation catalog to real-time automated operations.

---

## 🚀 System Architecture Overview

This framework coordinates real-time event streaming, statistical anomaly tracking, MLOps registry syncing, and active metadata lineage mapping across an isolated containerized Docker network.

* **Ingestion Tier:** Continuous simulated transaction sessions streaming over TCP network sockets.
* **Processing & Analytics Tier:** Distributed micro-batch processing evaluating statistical anomaly bounds.
* **MLOps Lifecycle Tier:** Hyperparameter logging, metrics snapshotting, and artifact versioning via MLflow.
* **Active Governance Control Plane:** Automated programmatic lineage weaving, metadata cataloging, and native SDK data quality monitoring via OpenMetadata.

---

## 🛠️ Technology Stack

* **Languages:** Python 3.10, Bash / Shell
* **Streaming Engine:** Apache Spark / PySpark
* **MLOps Platform:** MLflow Model Registry
* **Governance & Observability Platform:** OpenMetadata v1.12.0
* **Search & Indexing Engine:** OpenSearch / Elasticsearch
* **Infrastructure Platform:** Docker Ecosystem

---

## 📂 Project File Manifest

| File Name | Component Layer | Operational Responsibility |
| :--- | :--- | :--- |
| **`socket_feeder.py`** | Ingestion Engine | Opens a live TCP network socket server (Port 9999) to stream mock JSON transaction records. |
| **`train.py`** | Data Science Core | Fits historical logs against a statistical 3-Sigma Z-Score baseline to calculate threat thresholds. |
| **`mlflow.py`** | MLOps Registry Bridge | Commits trained model binary weights, tracking metrics, and state stages to local storage. |
| **`govern.py`** | Governance Fabricator | Utilizes session connection pools to cleanly fetch platform UUIDs and link interactive directional lineage paths using OpenMetadata REST contracts (`fromEntity`/`toEntity`) with built-in search index cooldown pacing. |
| **`test_quality.py`** | Observability Injector | Leverages the native OpenMetadata Python SDK to transmit real-time data contract metrics. |

---

## 💻 Operational Runbook & Execution Flow

To spin up this data platform, register the assets, and evaluate the active incident alerting loops, open your container terminal workspace (`root@3e19b5950f60:~#`) and execute the following sequence:

### Phase 1: Initialize the Live Ingestion Socket
Open **Terminal 1** to start the mock network broadcast engine:

```bash
python3 /root/socket_feeder.py

```
### Phase 2: Compute Statistical Boundaries & Register Model
Open Terminal 2 to calculate baseline threat metrics, build standard deviation boundaries, and commit artifacts to your MLOps tracking registry:

```bash
python3 /root/train.py
python3 /root/mlflow.py

```
### Phase 3: Weave the Visual Lineage Canvas
Open Terminal 3 to link your active structural processing entities together on the data catalog canvas:

```bash
python3 /root/govern.py

```
Phase 4: Evaluate Data Quality Anomaly Alerts

In Terminal 3, execute the native SDK observability injector tool to test real-time asset failure and recovery lifecycles:

```bash
python3 /root/test_quality.py

