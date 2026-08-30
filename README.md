# SIH26001 — AI-Based Early Warning & Landslide Risk Monitoring System (NER)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

> **Smart India Hackathon 2026** | Problem Statement: SIH26001 | Sponsor: MDoNER  
> Theme: Disaster Management | Category: Software

---

## The Problem

The Northeast Region (NER) of India is one of the world's most landslide-prone areas. The July–August 2026 Assam floods — which killed **85+ people** and affected **2 lakh+** across 8 districts — were directly triggered by an upstream slope failure in Nagaland's Mon district that dammed the Dikhow river.

**The root cause:** no system was monitoring upstream slope deformation in real-time, and no transboundary early warning pipeline existed to translate that Nagaland slope failure into a downstream flood alert for Assam.

---

## Our Solution

An AI-enabled, cascading hazard early warning platform that:

1. **Monitors slope deformation** using NISAR & Sentinel-1 InSAR data (sub-centimetre accuracy)
2. **Fuses multi-source signals** — rainfall (IMD), soil moisture (SMAP/Bhuvan), terrain + historical landslide records (GSI Bhukosh)
3. **Predicts cascading flood risk** when a predicted landslide intersects a river channel (Cascading Hazard Module)
4. **Dispatches CAP-based multilingual alerts** via SMS/IVR + app, with offline-first citizen reporting

---

## System Architecture

```
Data Sources                  AI Core                    Outputs
─────────────                 ───────                    ───────
NISAR / Sentinel-1  ──┐       ┌──────────────────┐       GIS Risk Dashboard
IMD Rainfall        ──┼──────▶│  XGBoost / LSTM  │──────▶ CAP Alert Dispatch
Bhuvan Soil Moisture──┘       │  Fusion Model    │       Cascading Flood Flag
GSI Bhukosh         ──┐       └──────────────────┘       Citizen Upload (PWA)
Citizen Reports     ──┘              │
                              PostGIS Spatial DB
```

---

## Tech Stack

| Layer | Technology |
|---|---|
| Backend API | Python · FastAPI · Uvicorn |
| Spatial Database | PostgreSQL · PostGIS |
| Geo-Processing & ML | GeoPandas · Rasterio · Scikit-learn · Shapely |
| Frontend Dashboard | React.js · React-Leaflet |
| Citizen App | Progressive Web App (PWA) — offline-first |
| Alerting | CAP (Common Alerting Protocol) · SMS/IVR |

---

## Project Structure

```
sih26001_backend/
├── main.py              # FastAPI app entry point
├── requirements.txt     # Python dependencies
├── .gitignore
├── README.md
├── db/                  # Database models & spatial schema (Phase 2)
├── ml/                  # ML pipeline & model training (Phase 2)
├── spatial/             # InSAR & river intersection logic (Phase 2)
└── data/
    └── sample/          # Sample GeoJSON for demo (Mon district AOI)
```

---

## Getting Started

### Prerequisites
- Python 3.10+
- Docker Desktop (for PostGIS)

### 1. Clone the repo
```bash
git clone https://github.com/YOUR_USERNAME/sih26001-landslide-ews.git
cd sih26001-landslide-ews
```

### 2. Set up environment
```bash
python -m venv venv
# Windows:
.\venv\Scripts\activate
pip install -r requirements.txt
```

### 3. Start the PostGIS database
```bash
docker run --name sih-postgis \
  -e POSTGRES_PASSWORD=admin \
  -e POSTGRES_DB=sih_landslide_db \
  -p 5432:5432 -d postgis/postgis
```

### 4. Run the API
```bash
uvicorn main:app --reload
```

API docs available at: http://127.0.0.1:8000/docs

---

## Data Sources

| Dataset | Provider | Access |
|---|---|---|
| NISAR L+S Band SAR | NASA-ISRO / NRSC Bhoonidhi | Free (since July 2026) |
| Sentinel-1 C-Band SAR | ESA Copernicus / Bhoonidhi | Free |
| Historical Landslide Inventory (~91,000 events) | GSI Bhukosh | Free |
| Real-time Rainfall | IMD API | Free |
| Soil Moisture | SMAP / Bhuvan | Free |

---

## Team
Smart India Hackathon 2026 — Team Name TBD

---

## License
MIT License
