"""
StyleGuard — Fashion Brand Protection Intelligence Platform
Flask API Server
"""

import json
import time
import random
from datetime import datetime
from flask import Flask, jsonify, Response, stream_with_context
from flask_cors import CORS
from src.simulator import ThreatSimulator

app = Flask(__name__)
CORS(app)

sim = ThreatSimulator()


@app.route("/api/health")
def health():
    return jsonify({"status": "online", "version": "1.0.0", "timestamp": datetime.utcnow().isoformat()})


@app.route("/api/stats")
def stats():
    return jsonify(sim.get_summary_stats())


@app.route("/api/threats")
def threats():
    return jsonify(sim.get_recent_threats(50))


@app.route("/api/traffic")
def traffic():
    return jsonify(sim.get_traffic_history())


@app.route("/api/geo")
def geo():
    return jsonify(sim.get_geo_data())


@app.route("/api/attackers")
def attackers():
    return jsonify(sim.get_top_attackers())


@app.route("/api/brands/risk")
def brand_risk():
    return jsonify(sim.get_brand_risk_scores())


@app.route("/api/stream")
def stream():
    """Server-Sent Events — real-time threat alert stream."""
    def generate():
        while True:
            event = sim.stream_event()
            yield f"data: {json.dumps(event)}\n\n"
            time.sleep(random.uniform(1.5, 4.0))

    return Response(
        stream_with_context(generate()),
        mimetype="text/event-stream",
        headers={"Cache-Control": "no-cache", "X-Accel-Buffering": "no"},
    )


@app.route("/api/report/export")
def export():
    report = {
        "generated_at": datetime.utcnow().isoformat(),
        "generated_by": "StyleGuard v1.0",
        "summary": sim.get_summary_stats(),
        "threats": sim.get_recent_threats(100),
        "brand_risk": sim.get_brand_risk_scores(),
        "geo_distribution": sim.get_geo_data(),
    }
    return Response(
        json.dumps(report, indent=2),
        mimetype="application/json",
        headers={"Content-Disposition": "attachment; filename=styleguard_report.json"},
    )


if __name__ == "__main__":
    print("👜 StyleGuard API → http://localhost:5000")
    app.run(debug=True, host="0.0.0.0", port=5000, threaded=True)
