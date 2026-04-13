"""
StyleGuard Threat Engine
Core detection and risk scoring logic for fashion brand protection.
"""

import re
from dataclasses import dataclass, field
from typing import Optional


KNOWN_BRANDS = {
    "gucci": "gucci.com",
    "nike": "nike.com",
    "tarte": "tartecosmetics.com",
    "glossier": "glossier.com",
    "elf": "elfcosmetics.com",
    "zara": "zara.com",
    "prada": "prada.com",
    "louisvuitton": "louisvuitton.com",
    "chanel": "chanel.com",
    "dior": "dior.com",
    "supreme": "supremenewyork.com",
    "offwhite": "off---white.com",
    "balenciaga": "balenciaga.com",
}

SUSPICIOUS_KEYWORDS = [
    "replica", "dupe", "aaa+", "1:1", "mirror", "wholesale",
    "factory", "outlet", "authentic copy", "super fake", "high quality copy",
    "inspired by", "budget", "cheap", "discount designer", "knockoff",
]

SUSPICIOUS_TLD = [".xyz", ".top", ".shop", ".online", ".store", ".cc", ".ru", ".cn"]

PRICE_THRESHOLDS = {
    "gucci": 300,
    "prada": 400,
    "louisvuitton": 350,
    "chanel": 500,
    "dior": 400,
    "balenciaga": 250,
    "nike": 50,
    "supreme": 60,
    "offwhite": 150,
    "tarte": 15,
    "glossier": 12,
    "elf": 8,
    "zara": 20,
}


def levenshtein(s1: str, s2: str) -> int:
    """Compute edit distance between two strings."""
    if len(s1) < len(s2):
        return levenshtein(s2, s1)
    if len(s2) == 0:
        return len(s1)
    prev = list(range(len(s2) + 1))
    for i, c1 in enumerate(s1):
        curr = [i + 1]
        for j, c2 in enumerate(s2):
            curr.append(min(prev[j + 1] + 1, curr[j] + 1, prev[j] + (c1 != c2)))
        prev = curr
    return prev[len(s2)]


@dataclass
class ThreatScore:
    brand: str
    score: float          # 0–100
    severity: str         # LOW / MEDIUM / HIGH / CRITICAL
    domain_score: float
    listing_score: float
    volume_score: float
    explanation: list[str] = field(default_factory=list)

    @classmethod
    def from_components(cls, brand, domain_score, listing_score, volume_score, explanation):
        score = round((domain_score * 0.40) + (listing_score * 0.35) + (volume_score * 0.25), 1)
        if score >= 80:
            severity = "CRITICAL"
        elif score >= 60:
            severity = "HIGH"
        elif score >= 35:
            severity = "MEDIUM"
        else:
            severity = "LOW"
        return cls(brand, score, severity, domain_score, listing_score, volume_score, explanation)


class ThreatEngine:
    """
    Central engine that coordinates domain analysis, listing scanning,
    and risk scoring for fashion brand protection.
    """

    def score_domain(self, domain: str, brand: str) -> tuple[float, list[str]]:
        """Score a domain for lookalike/typosquatting risk against a brand."""
        reasons = []
        score = 0.0

        domain_clean = domain.lower().replace("www.", "").split(".")[0]
        brand_clean = brand.lower().replace(" ", "")

        # Exact brand name in suspicious domain
        if brand_clean in domain_clean and domain_clean != brand_clean:
            score += 40
            reasons.append(f"Brand name '{brand}' embedded in domain")

        # Edit distance check
        dist = levenshtein(domain_clean, brand_clean)
        if dist == 0:
            pass  # legitimate
        elif dist <= 2:
            score += 35
            reasons.append(f"Very close typosquat (edit distance: {dist})")
        elif dist <= 4:
            score += 20
            reasons.append(f"Possible typosquat (edit distance: {dist})")

        # Suspicious TLD
        for tld in SUSPICIOUS_TLD:
            if domain.endswith(tld):
                score += 20
                reasons.append(f"Suspicious TLD: {tld}")
                break

        # Suspicious pattern words
        for word in ["sale", "outlet", "cheap", "real", "official", "store", "shop", "buy"]:
            if word in domain_clean:
                score += 5
                reasons.append(f"Suspicious keyword in domain: '{word}'")

        return min(score, 100), reasons

    def score_listing(self, title: str, price: float, brand: str, stock: int) -> tuple[float, list[str]]:
        """Score a product listing for counterfeit signals."""
        reasons = []
        score = 0.0
        title_lower = title.lower()

        # Suspicious keyword check
        for kw in SUSPICIOUS_KEYWORDS:
            if kw in title_lower:
                score += 25
                reasons.append(f"Suspicious keyword: '{kw}'")
                break

        # Price anomaly
        threshold = PRICE_THRESHOLDS.get(brand.lower().replace(" ", ""), 50)
        if price < threshold * 0.15:
            score += 40
            reasons.append(f"Price ${price:.2f} is suspiciously low for {brand} (threshold: ${threshold})")
        elif price < threshold * 0.35:
            score += 20
            reasons.append(f"Price ${price:.2f} is well below typical {brand} pricing")

        # Unusually high stock
        if stock > 500:
            score += 20
            reasons.append(f"Unrealistic stock quantity: {stock} units")
        elif stock > 200:
            score += 10
            reasons.append(f"High stock quantity: {stock} units")

        # Missing brand authentication language
        auth_terms = ["authentic", "official", "authorized", "genuine"]
        if not any(t in title_lower for t in auth_terms):
            score += 5
            reasons.append("No authenticity language in listing")

        return min(score, 100), reasons

    def compute_risk(self, brand, domain_score, listing_score, volume_score, explanation) -> ThreatScore:
        return ThreatScore.from_components(brand, domain_score, listing_score, volume_score, explanation)
