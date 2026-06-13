"""Gemstone recommendation engine — pure Vedic astrology logic.

Maps planetary data from FreeAstroAPI to personalised gemstone
recommendations following classical Vedic Jyotish principles.
"""

from __future__ import annotations

from typing import Any


# ═══════════════════════════════════════════════════════════════════════
#  VEDIC GEMSTONE KNOWLEDGE BASE
# ═══════════════════════════════════════════════════════════════════════

PLANET_GEMSTONE_MAP: dict[str, dict[str, Any]] = {
    "Sun": {
        "gemstone": "Ruby (Manik)",
        "semi_gemstone": "Red Garnet / Red Spinel",
        "metal": "Gold",
        "finger": "Ring Finger",
        "day": "Sunday",
        "weight": "3-6 carats",
        "mantra": "Om Suryaya Namah",
        "deity": "Lord Surya",
    },
    "Moon": {
        "gemstone": "Pearl (Moti)",
        "semi_gemstone": "Moonstone",
        "metal": "Silver",
        "finger": "Little Finger",
        "day": "Monday",
        "weight": "4-6 carats",
        "mantra": "Om Chandraya Namah",
        "deity": "Lord Chandra",
    },
    "Mars": {
        "gemstone": "Red Coral (Moonga)",
        "semi_gemstone": "Carnelian",
        "metal": "Gold / Copper",
        "finger": "Ring Finger",
        "day": "Tuesday",
        "weight": "5-7 carats",
        "mantra": "Om Mangalaya Namah",
        "deity": "Lord Hanuman",
    },
    "Mercury": {
        "gemstone": "Emerald (Panna)",
        "semi_gemstone": "Peridot / Green Tourmaline",
        "metal": "Gold",
        "finger": "Little Finger",
        "day": "Wednesday",
        "weight": "3-5 carats",
        "mantra": "Om Budhaya Namah",
        "deity": "Lord Vishnu",
    },
    "Jupiter": {
        "gemstone": "Yellow Sapphire (Pukhraj)",
        "semi_gemstone": "Citrine / Yellow Topaz",
        "metal": "Gold",
        "finger": "Index Finger",
        "day": "Thursday",
        "weight": "3-5 carats",
        "mantra": "Om Gurave Namah",
        "deity": "Lord Brihaspati",
    },
    "Venus": {
        "gemstone": "Diamond (Heera)",
        "semi_gemstone": "White Sapphire / Zircon",
        "metal": "Platinum / Silver",
        "finger": "Middle Finger",
        "day": "Friday",
        "weight": "0.5-1 carat",
        "mantra": "Om Shukraya Namah",
        "deity": "Goddess Lakshmi",
    },
    "Saturn": {
        "gemstone": "Blue Sapphire (Neelam)",
        "semi_gemstone": "Amethyst / Tanzanite",
        "metal": "Silver / Iron",
        "finger": "Middle Finger",
        "day": "Saturday",
        "weight": "3-5 carats",
        "mantra": "Om Shanicharaya Namah",
        "deity": "Lord Shani",
    },
    "Rahu": {
        "gemstone": "Hessonite (Gomed)",
        "semi_gemstone": "Orange Zircon",
        "metal": "Silver / Panchdhatu",
        "finger": "Middle Finger",
        "day": "Saturday",
        "weight": "5-7 carats",
        "mantra": "Om Rahave Namah",
        "deity": "Goddess Durga",
    },
    "Ketu": {
        "gemstone": "Cat's Eye (Lehsunia)",
        "semi_gemstone": "Tiger's Eye",
        "metal": "Silver / Panchdhatu",
        "finger": "Little Finger",
        "day": "Tuesday",
        "weight": "3-5 carats",
        "mantra": "Om Ketave Namah",
        "deity": "Lord Ganesha",
    },
}


# Sign → Ruling planet mapping
SIGN_LORD_MAP: dict[str, str] = {
    "Aries": "Mars",
    "Taurus": "Venus",
    "Gemini": "Mercury",
    "Cancer": "Moon",
    "Leo": "Sun",
    "Virgo": "Mercury",
    "Libra": "Venus",
    "Scorpio": "Mars",
    "Sagittarius": "Jupiter",
    "Capricorn": "Saturn",
    "Aquarius": "Saturn",
    "Pisces": "Jupiter",
    # Handle potential alternate/lowercase keys
    "aries": "Mars", "taurus": "Venus", "gemini": "Mercury",
    "cancer": "Moon", "leo": "Sun", "virgo": "Mercury",
    "libra": "Venus", "scorpio": "Mars", "sagittarius": "Jupiter",
    "capricorn": "Saturn", "aquarius": "Saturn", "pisces": "Jupiter",
}


# Natural benefics & malefics in Vedic astrology
NATURAL_BENEFICS = {"Jupiter", "Venus", "Mercury", "Moon"}
NATURAL_MALEFICS = {"Sun", "Mars", "Saturn", "Rahu", "Ketu"}

# Exaltation signs
EXALTED_IN: dict[str, str] = {
    "Sun": "Aries", "Moon": "Taurus", "Mars": "Capricorn",
    "Mercury": "Virgo", "Jupiter": "Cancer", "Venus": "Pisces",
    "Saturn": "Libra", "Rahu": "Taurus", "Ketu": "Scorpio",
}

# Debilitation signs
DEBILITATED_IN: dict[str, str] = {
    "Sun": "Libra", "Moon": "Scorpio", "Mars": "Cancer",
    "Mercury": "Pisces", "Jupiter": "Capricorn", "Venus": "Virgo",
    "Saturn": "Aries", "Rahu": "Scorpio", "Ketu": "Taurus",
}


# ═══════════════════════════════════════════════════════════════════════
#  RECOMMENDATION ENGINE
# ═══════════════════════════════════════════════════════════════════════

def _get_planet_dignity(planet_name: str, sign: str) -> str:
    """Determine the dignity of a planet based on its sign placement."""

    sign_title = sign.strip().title()
    if EXALTED_IN.get(planet_name) == sign_title:
        return "exalted"
    if DEBILITATED_IN.get(planet_name) == sign_title:
        return "debilitated"

    # Own sign check
    lord = SIGN_LORD_MAP.get(sign_title, "")
    if lord == planet_name:
        return "own_sign"

    return "neutral"


def _make_recommendation(
    planet: str,
    reason: str,
    priority: str = "primary",
) -> dict[str, Any]:
    """Build a gemstone recommendation dict for a planet."""

    info = PLANET_GEMSTONE_MAP.get(planet, {})
    return {
        "gemstone": info.get("gemstone", "Unknown"),
        "semi_gemstone": info.get("semi_gemstone", "Unknown"),
        "associated_planet": planet,
        "reason": reason,
        "finger": info.get("finger", ""),
        "metal": info.get("metal", ""),
        "day_to_wear": info.get("day", ""),
        "weight_carat": info.get("weight", ""),
        "mantra": info.get("mantra", ""),
        "deity": info.get("deity", ""),
        "priority": priority,
    }


def generate_recommendations(
    planets: list[dict[str, Any]],
    ascendant_sign: str,
    strength_data: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """
    Generate gemstone recommendations based on planetary positions.

    Strategy:
    1. ALWAYS recommend gemstone for Ascendant Lord (Lagna Lord)
    2. Recommend for strong benefic planets (well-placed, exalted, own sign)
    3. Suggest remedial gemstones for weak / debilitated planets
    4. Consider current dasha lord
    """

    recommendations: list[dict[str, Any]] = []
    seen_planets: set[str] = set()

    # ── 1. Ascendant Lord gemstone (highest priority) ─────────────
    asc_lord = SIGN_LORD_MAP.get(ascendant_sign.strip().title(), "")

    if asc_lord and asc_lord in PLANET_GEMSTONE_MAP:
        recommendations.append(_make_recommendation(
            asc_lord,
            f"Ascendant Lord ({ascendant_sign}) — strengthens overall health, personality, and vitality. "
            f"This is your most important gemstone.",
            priority="primary",
        ))
        seen_planets.add(asc_lord)

    # ── 2. Analyse each planet ────────────────────────────────────
    planet_lookup = {p.get("name", ""): p for p in planets}

    for planet_data in planets:
        p_name = planet_data.get("name", "")
        p_sign = planet_data.get("sign", "")
        p_retro = planet_data.get("retrograde", False)

        if not p_name or p_name in seen_planets or p_name not in PLANET_GEMSTONE_MAP:
            continue

        dignity = planet_data.get("dignity", "") or _get_planet_dignity(p_name, p_sign)

        # Debilitated planets → remedial gemstone
        if dignity.lower() in ("debilitated", "fall", "enemy"):
            recommendations.append(_make_recommendation(
                p_name,
                f"{p_name} is debilitated in {p_sign} — wearing its gemstone can strengthen "
                f"this weak planet and reduce negative effects.",
                priority="remedial",
            ))
            seen_planets.add(p_name)
            continue

        # Exalted / own sign benefics → highly recommended
        if dignity.lower() in ("exalted", "own_sign", "own", "moolatrikona"):
            if p_name in NATURAL_BENEFICS:
                recommendations.append(_make_recommendation(
                    p_name,
                    f"{p_name} is strongly placed ({dignity}) in {p_sign} — "
                    f"wearing its gemstone amplifies its already beneficial influence.",
                    priority="primary",
                ))
                seen_planets.add(p_name)
                continue

        # Retrograde planets — may need strengthening
        if p_retro and p_name in NATURAL_BENEFICS:
            recommendations.append(_make_recommendation(
                p_name,
                f"{p_name} is retrograde in {p_sign} — its gemstone can stabilise "
                f"its energy and harness internalized potential.",
                priority="secondary",
            ))
            seen_planets.add(p_name)

    # ── 3. Benefic planets in Kendras/Trikonas ────────────────────
    for planet_data in planets:
        p_name = planet_data.get("name", "")
        p_house = planet_data.get("house", 0)

        if p_name in seen_planets or p_name not in PLANET_GEMSTONE_MAP:
            continue

        try:
            house_num = int(p_house)
        except (ValueError, TypeError):
            continue

        # Kendra houses (1, 4, 7, 10) and Trikona houses (1, 5, 9)
        if house_num in (1, 4, 5, 7, 9, 10) and p_name in NATURAL_BENEFICS:
            recommendations.append(_make_recommendation(
                p_name,
                f"{p_name} is well-placed in House {house_num} — a benefic in "
                f"an auspicious house. Its gemstone brings prosperity and good fortune.",
                priority="secondary",
            ))
            seen_planets.add(p_name)

    # ── 4. Incorporate strength data if available ─────────────────
    if strength_data:
        _enrich_with_strength(recommendations, strength_data)

    # Sort: primary → secondary → remedial
    priority_order = {"primary": 0, "secondary": 1, "remedial": 2}
    recommendations.sort(key=lambda r: priority_order.get(r.get("priority", ""), 3))

    return recommendations


def _enrich_with_strength(
    recommendations: list[dict[str, Any]],
    strength_data: dict[str, Any],
) -> None:
    """Add strength insights to existing recommendations if shadbala data is available."""

    # Try to find total strength values
    totals = strength_data.get("totals", strength_data.get("total", {}))
    if not isinstance(totals, dict):
        return

    for rec in recommendations:
        planet = rec.get("associated_planet", "")
        strength_val = totals.get(planet, totals.get(planet.lower(), None))
        if strength_val is not None:
            rec["reason"] += f" (Shadbala strength: {strength_val})"


def generate_summary(
    recommendations: list[dict[str, Any]],
    ascendant: str,
) -> str:
    """Create a human-readable summary of the gemstone recommendations."""

    if not recommendations:
        return "No specific gemstone recommendations could be generated. Please consult a Vedic astrologer."

    primary = [r for r in recommendations if r.get("priority") == "primary"]
    remedial = [r for r in recommendations if r.get("priority") == "remedial"]

    lines = [f"Based on your {ascendant} ascendant birth chart:\n"]

    if primary:
        lines.append(f"✨ PRIMARY GEMSTONES ({len(primary)}):")
        for r in primary:
            lines.append(f"  • {r['gemstone']} for {r['associated_planet']}")

    if remedial:
        lines.append(f"\n🔮 REMEDIAL GEMSTONES ({len(remedial)}):")
        for r in remedial:
            lines.append(f"  • {r['gemstone']} for {r['associated_planet']}")

    lines.append(
        "\n⚠️ Always consult a qualified Vedic astrologer before wearing "
        "gemstones, especially Blue Sapphire (Neelam) and Hessonite (Gomed)."
    )

    return "\n".join(lines)
