"""
StyleGuard Simulator
Generates realistic counterfeit threat data for demo purposes.
"""

import random
import uuid
from datetime import datetime, timedelta
from faker import Faker

from src.threat_engine import ThreatEngine, KNOWN_BRANDS, SUSPICIOUS_TLD

fake = Faker()

BRANDS = ["Gucci", "Nike", "Tarte", "Glossier", "e.l.f.", "Zara", "Prada", "Louis Vuitton", "Chanel", "Supreme", "Off-White", "Balenciaga"]
BRAND_LOGO_COLORS = {
    "Gucci": "#C4973A", "Nike": "#111111", "Tarte": "#C75B7A", "Glossier": "#F3A0B5",
    "e.l.f.": "#2D2D2D", "Zara": "#1A1A1A", "Prada": "#000000", "Louis Vuitton": "#8B6914",
    "Chanel": "#222222", "Supreme": "#FF0000", "Off-White": "#000000", "Balenciaga": "#111827",
}

GEO_HOTSPOTS = [
    {"country": "China", "city": "Shenzhen", "lat": 22.5431, "lon": 114.0579, "weight": 35},
    {"country": "Vietnam", "city": "Ho Chi Minh City", "lat": 10.8231, "lon": 106.6297, "weight": 20},
    {"country": "Turkey", "city": "Istanbul", "lat": 41.0082, "lon": 28.9784, "weight": 15},
    {"country": "India", "city": "Mumbai", "lat": 19.0760, "lon": 72.8777, "weight": 10},
    {"country": "USA", "city": "Los Angeles", "lat": 34.0522, "lon": -118.2437, "weight": 8},
    {"country": "UAE", "city": "Dubai", "lat": 25.2048, "lon": 55.2708, "weight": 7},
    {"country": "Mexico", "city": "Mexico City", "lat": 19.4326, "lon": -99.1332, "weight": 5},
]

COUNTERFEIT_DOMAINS = [
    "gucc1.shop", "nikee-store.xyz", "tarte-cosmetics-sale.top", "glossier-outlet.cc",
    "elfcosmetics-cheap.ru", "zara-official-sale.online", "pradaa.store",
    "louis-vuitton-outlet.xyz", "chanell.shop", "supreme-factory.cn",
    "off-wh1te.store", "balenciaga-replica.top", "gucci-dupes.xyz",
    "nike-1to1.cc", "real-gucci.shop", "authentic-chanel.online",
]

COUNTERFEIT_LISTINGS = [
    ("Gucci GG Monogram Bag - 1:1 Mirror Quality", "Gucci", 49.99, 850),
    ("Nike Air Force 1 AAA+ Replica", "Nike", 19.99, 1200),
    ("Tarte Shape Tape DUPE - Same Formula", "Tarte", 4.99, 400),
    ("Glossier Boy Brow - Inspired by Original", "Glossier", 3.99, 300),
    ("Prada Re-Edition Replica Wholesale", "Prada", 35.00, 600),
    ("Louis Vuitton Neverfull MM Super Fake", "Louis Vuitton", 75.00, 200),
    ("Chanel Classic Flap - Factory Direct", "Chanel", 99.00, 150),
    ("Supreme Box Logo Hoodie - Budget Version", "Supreme", 18.00, 500),
    ("Off-White Arrow Tee Replica 1:1", "Off-White", 22.00, 350),
    ("Balenciaga Triple S Dupe - AAA Quality", "Balenciaga", 39.99, 700),
    ("Gucci Slides - High Quality Copy", "Gucci", 24.99, 900),
    ("Nike Dunk Low - Replica Factory Outlet", "Nike", 15.00, 1100),
]

THREAT_TYPES = ["COUNTERFEIT_LISTING", "LOOKALIKE_DOMAIN", "SOCIAL_IMPERSONATION", "STOLEN_ASSETS"]
PLATFORMS = ["DHgate", "Aliexpress", "Instagram", "Facebook Marketplace", "Telegram", "TikTok Shop", "Wish"]


class ThreatSimulator:
    def __init__(self):
        self.engine = ThreatEngine()
        self._history = self._generate_history()
        self._threats = self._generate_initial_threats()
        self._geo = self._generate_geo()

    def _generate_history(self):
        """24-hour traffic data by brand."""
        result = {}
        for brand in BRANDS:
            points = []
            for h in range(24):
                ts = (datetime.utcnow() - timedelta(hours=23 - h)).strftime("%H:00")
                points.append({"hour": ts, "threats": random.randint(2, 40), "resolved": random.randint(0, 15)})
            result[brand] = points
        return result

    def _generate_initial_threats(self):
        threats = []
        for listing_title, brand, price, stock in COUNTERFEIT_LISTINGS:
            l_score, l_reasons = self.engine.score_listing(listing_title, price, brand, stock)
            d_score = random.uniform(20, 80)
            v_score = random.uniform(30, 90)
            ts = self.engine.compute_risk(brand, d_score, l_score, v_score, l_reasons)
            threats.append({
                "id": str(uuid.uuid4())[:8],
                "type": "COUNTERFEIT_LISTING",
                "brand": brand,
                "brand_color": BRAND_LOGO_COLORS.get(brand, "#888"),
                "title": listing_title,
                "price": price,
                "platform": random.choice(PLATFORMS),
                "score": ts.score,
                "severity": ts.severity,
                "reasons": l_reasons[:2],
                "timestamp": (datetime.utcnow() - timedelta(minutes=random.randint(1, 1440))).isoformat(),
                "status": random.choice(["ACTIVE", "ACTIVE", "ACTIVE", "RESOLVED", "INVESTIGATING"]),
            })

        for domain in COUNTERFEIT_DOMAINS:
            brand = random.choice(BRANDS)
            d_score, d_reasons = self.engine.score_domain(domain, brand.lower().replace(" ", "").replace(".", ""))
            ts = self.engine.compute_risk(brand, d_score, random.uniform(10, 60), random.uniform(20, 70), d_reasons)
            threats.append({
                "id": str(uuid.uuid4())[:8],
                "type": "LOOKALIKE_DOMAIN",
                "brand": brand,
                "brand_color": BRAND_LOGO_COLORS.get(brand, "#888"),
                "title": f"Suspicious domain: {domain}",
                "domain": domain,
                "platform": "Web",
                "score": ts.score,
                "severity": ts.severity,
                "reasons": d_reasons[:2],
                "timestamp": (datetime.utcnow() - timedelta(minutes=random.randint(1, 2880))).isoformat(),
                "status": random.choice(["ACTIVE", "ACTIVE", "INVESTIGATING", "RESOLVED"]),
            })

        threats.sort(key=lambda x: x["score"], reverse=True)
        return threats

    def _generate_geo(self):
        points = []
        for spot in GEO_HOTSPOTS:
            count = random.randint(10, 80)
            points.append({
                "country": spot["country"],
                "city": spot["city"],
                "lat": spot["lat"] + random.uniform(-0.5, 0.5),
                "lon": spot["lon"] + random.uniform(-0.5, 0.5),
                "threat_count": count,
                "weight": spot["weight"],
            })
        return points

    def get_summary_stats(self):
        active = [t for t in self._threats if t["status"] == "ACTIVE"]
        critical = [t for t in active if t["severity"] == "CRITICAL"]
        high = [t for t in active if t["severity"] == "HIGH"]
        domains = [t for t in self._threats if t["type"] == "LOOKALIKE_DOMAIN"]
        listings = [t for t in self._threats if t["type"] == "COUNTERFEIT_LISTING"]
        brands_at_risk = list({t["brand"] for t in active})

        return {
            "total_threats": len(self._threats),
            "active_threats": len(active),
            "critical_alerts": len(critical),
            "high_alerts": len(high),
            "domains_flagged": len(domains),
            "listings_flagged": len(listings),
            "brands_at_risk": brands_at_risk,
            "brands_at_risk_count": len(brands_at_risk),
            "avg_risk_score": round(sum(t["score"] for t in active) / max(len(active), 1), 1),
            "resolved_today": random.randint(8, 25),
        }

    def get_recent_threats(self, limit=50):
        return self._threats[:limit]

    def get_traffic_history(self):
        totals = []
        for h in range(24):
            ts = (datetime.utcnow() - timedelta(hours=23 - h)).strftime("%H:00")
            total = sum(self._history[b][h]["threats"] for b in BRANDS)
            resolved = sum(self._history[b][h]["resolved"] for b in BRANDS)
            totals.append({"hour": ts, "threats": total, "resolved": resolved})
        return totals

    def get_geo_data(self):
        return self._geo

    def get_top_attackers(self):
        brand_counts = {}
        for t in self._threats:
            if t["status"] == "ACTIVE":
                b = t["brand"]
                brand_counts[b] = brand_counts.get(b, 0) + 1
        return [
            {"brand": b, "count": c, "color": BRAND_LOGO_COLORS.get(b, "#888")}
            for b, c in sorted(brand_counts.items(), key=lambda x: -x[1])
        ]

    def get_brand_risk_scores(self):
        scores = {}
        for t in self._threats:
            b = t["brand"]
            if b not in scores:
                scores[b] = []
            scores[b].append(t["score"])
        return [
            {
                "brand": b,
                "avg_score": round(sum(v) / len(v), 1),
                "threat_count": len(v),
                "color": BRAND_LOGO_COLORS.get(b, "#888"),
            }
            for b, v in sorted(scores.items(), key=lambda x: -sum(x[1]) / len(x[1]))
        ]

    def stream_event(self):
        """Generate a single realistic streaming threat event."""
        event_type = random.choices(
            ["COUNTERFEIT_LISTING", "LOOKALIKE_DOMAIN", "SOCIAL_IMPERSONATION"],
            weights=[50, 30, 20]
        )[0]
        brand = random.choice(BRANDS)

        if event_type == "COUNTERFEIT_LISTING":
            listing = random.choice(COUNTERFEIT_LISTINGS)
            title, listing_brand, price, stock = listing
            brand = listing_brand
            score = random.uniform(40, 98)
        elif event_type == "LOOKALIKE_DOMAIN":
            domain = random.choice(COUNTERFEIT_DOMAINS)
            title = f"New domain: {domain}"
            score = random.uniform(35, 90)
        else:
            title = f"Fake @{brand.lower().replace(' ', '')} account detected on Instagram"
            score = random.uniform(30, 75)

        severity = "CRITICAL" if score >= 80 else "HIGH" if score >= 60 else "MEDIUM" if score >= 35 else "LOW"

        return {
            "id": str(uuid.uuid4())[:8],
            "type": event_type,
            "brand": brand,
            "brand_color": BRAND_LOGO_COLORS.get(brand, "#888"),
            "title": title,
            "score": round(score, 1),
            "severity": severity,
            "platform": random.choice(PLATFORMS),
            "timestamp": datetime.utcnow().isoformat(),
            "status": "ACTIVE",
        }
