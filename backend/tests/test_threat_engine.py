"""
Tests for StyleGuard Threat Engine
Run: python -m pytest tests/ -v
"""

import pytest
from src.threat_engine import ThreatEngine, levenshtein


class TestLevenshtein:
    def test_identical(self):
        assert levenshtein("gucci", "gucci") == 0

    def test_one_char_off(self):
        assert levenshtein("gucc1", "gucci") == 1

    def test_completely_different(self):
        assert levenshtein("abc", "xyz") == 3

    def test_empty(self):
        assert levenshtein("", "gucci") == 5


class TestDomainScoring:
    def setup_method(self):
        self.engine = ThreatEngine()

    def test_typosquat_flagged(self):
        score, reasons = self.engine.score_domain("gucc1.shop", "gucci")
        assert score > 40
        assert len(reasons) > 0

    def test_brand_embedded(self):
        score, reasons = self.engine.score_domain("gucci-outlet.xyz", "gucci")
        assert score > 50

    def test_suspicious_tld(self):
        score, reasons = self.engine.score_domain("nikestore.ru", "nike")
        assert any("TLD" in r for r in reasons)

    def test_score_capped_at_100(self):
        score, _ = self.engine.score_domain("gucci-real-outlet-cheap.xyz", "gucci")
        assert score <= 100


class TestListingScoring:
    def setup_method(self):
        self.engine = ThreatEngine()

    def test_replica_keyword(self):
        score, reasons = self.engine.score_listing("Gucci Bag Replica", 50, "gucci", 100)
        assert score > 20
        assert any("replica" in r.lower() for r in reasons)

    def test_price_anomaly(self):
        score, reasons = self.engine.score_listing("Chanel Classic Flap", 30.00, "chanel", 50)
        assert score > 30
        assert any("low" in r.lower() for r in reasons)

    def test_high_stock(self):
        score, reasons = self.engine.score_listing("Nike Air Max", 95, "nike", 800)
        assert any("stock" in r.lower() for r in reasons)

    def test_normal_listing_low_score(self):
        score, reasons = self.engine.score_listing("Nike Air Force 1 Authentic", 110, "nike", 5)
        assert score < 30


class TestRiskScoring:
    def setup_method(self):
        self.engine = ThreatEngine()

    def test_severity_critical(self):
        ts = self.engine.compute_risk("Gucci", 90, 90, 90, ["test"])
        assert ts.severity == "CRITICAL"
        assert ts.score >= 80

    def test_severity_low(self):
        ts = self.engine.compute_risk("Nike", 10, 10, 10, [])
        assert ts.severity == "LOW"

    def test_weighted_formula(self):
        ts = self.engine.compute_risk("Prada", 100, 100, 100, [])
        assert ts.score == 100.0
