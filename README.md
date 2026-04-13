# 👜 StyleGuard — Fashion Brand Protection Intelligence Platform

> Cybersecurity meets fashion tech. StyleGuard detects counterfeit listings, suspicious lookalike domains, and IP threats targeting fashion brands — in real time.

## Why This Exists

The global counterfeit fashion market exceeds **$450 billion annually**. Brands like Gucci, Nike, and Tarte lose millions to fake product listings, spoofed websites, and stolen brand assets. StyleGuard is a threat intelligence platform built specifically for the fashion industry.

---

## Features

- 🔍 **Counterfeit Listing Detector** — Scans for suspicious product listings using pattern-matching & scoring heuristics
- 🌐 **Lookalike Domain Monitor** — Flags domains typosquatting real brand URLs (e.g. `guccci.com`, `nikee-store.net`)
- 📊 **Brand Risk Dashboard** — Real-time risk scoring per brand with trend visualization
- 🗺️ **Threat Origin Map** — Geographic heatmap of where threats originate
- 🚨 **Live Alert Feed** — Streaming threat events via Server-Sent Events (SSE)
- 📄 **Incident Report Export** — JSON/CSV export of flagged threats for legal teams
- 🤖 **Risk Scoring Engine** — Custom algorithm scoring threats by severity, volume, and brand damage potential

---

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Backend | Python 3.11, Flask, Flask-CORS |
| Threat Engine | Custom Python heuristics + regex pattern matching |
| Frontend | React 18, Recharts, CSS Modules |
| Streaming | Server-Sent Events (SSE) |
| Data | Simulated realistic threat data (Faker) |

---

## Project Structure

```
styleguard/
├── backend/
│   ├── app.py                  # Flask API server
│   ├── src/
│   │   ├── threat_engine.py    # Core detection & scoring logic
│   │   ├── domain_analyzer.py  # Lookalike domain analysis
│   │   ├── listing_scanner.py  # Counterfeit listing detection
│   │   └── simulator.py        # Realistic threat data simulation
│   └── tests/
│       └── test_threat_engine.py
├── frontend/
│   ├── src/
│   │   ├── App.jsx
│   │   ├── components/
│   │   │   ├── Dashboard.jsx
│   │   │   ├── AlertFeed.jsx
│   │   │   ├── BrandRiskCard.jsx
│   │   │   ├── ThreatMap.jsx
│   │   │   ├── DomainTable.jsx
│   │   │   └── RiskChart.jsx
│   │   └── hooks/
│   │       └── useSSE.js
│   └── package.json
└── README.md
```

---

## Running Locally

### Backend
```bash
cd backend
pip install -r requirements.txt
python app.py
# API running at http://localhost:5000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
# UI running at http://localhost:5173
```

---

## How the Threat Engine Works

StyleGuard's detection pipeline runs three parallel analyzers:

1. **Domain Analyzer** — Computes edit distance (Levenshtein) between known brand domains and newly registered lookalike domains. Flags anything within distance ≤ 3.

2. **Listing Scanner** — Uses keyword heuristics and pricing anomaly detection to score product listings. A "Gucci bag" listed at $49.99 with 1000+ stock scores high risk.

3. **Risk Scorer** — Aggregates signals into a 0–100 risk score using a weighted formula:
   ```
   risk = (domain_score * 0.4) + (listing_score * 0.35) + (volume_score * 0.25)
   ```

---

## Resume Talking Points

- Built a full-stack threat intelligence platform combining cybersecurity detection techniques with fashion industry domain knowledge
- Implemented custom heuristic scoring engine using Levenshtein distance and anomaly detection for counterfeit identification
- Designed real-time streaming architecture using SSE (Server-Sent Events) to push live threat alerts to the frontend
- Applied OWASP threat modeling concepts to a novel non-traditional attack surface (brand impersonation)

---

*Built by Mosammed Saibin Uddin | Baruch College, CIS + Cybersecurity | 2026*
