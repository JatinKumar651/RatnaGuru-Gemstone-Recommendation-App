"""FreeAstroAPI service — async wrapper for the Vedic astrology endpoints."""

from __future__ import annotations

import logging
from typing import Any

import httpx

import config

logger = logging.getLogger(__name__)

# Reusable async client (connection-pooled)
_client: httpx.AsyncClient | None = None

# Simple memory cache to avoid rate limits
import json
_cache: dict[str, Any] = {}

def _get_cache_key(endpoint: str, payload: dict[str, Any]) -> str:
    return f"{endpoint}:{json.dumps(payload, sort_keys=True)}"


async def _get_client() -> httpx.AsyncClient:
    """Return (or create) a long-lived async HTTP client."""
    global _client
    if _client is None or _client.is_closed:
        _client = httpx.AsyncClient(
            timeout=httpx.Timeout(30.0, connect=10.0),
            headers={
                "Content-Type": "application/json",
                "x-api-key": config.ASTRO_API_KEY,
            },
        )
    return _client


def _build_birth_payload(
    birth_data: dict[str, Any],
    *,
    include_yogas: bool = False,
    include_panchang: bool = False,
    include_shadbala: bool = False,
    include_ashtakavarga: bool = False,
    dasha_levels: int = 0,
    vargas: list[int] | None = None,
) -> dict[str, Any]:
    """Build the JSON payload expected by FreeAstroAPI from our BirthDataRequest dict."""

    payload: dict[str, Any] = {
        "year": birth_data["year"],
        "month": birth_data["month"],
        "day": birth_data["day"],
        "hour": birth_data["hour"],
        "minute": birth_data["minute"],
        "city": birth_data.get("city", ""),
        "ayanamsha": config.DEFAULT_AYANAMSHA,
        "house_system": config.DEFAULT_HOUSE_SYSTEM,
        "node_type": config.DEFAULT_NODE_TYPE,
    }

    # Prefer lat/lng when available
    if birth_data.get("lat") is not None and birth_data.get("lng") is not None:
        payload["lat"] = birth_data["lat"]
        payload["lng"] = birth_data["lng"]

    if birth_data.get("tz_str"):
        payload["tz_str"] = birth_data["tz_str"]

    # Optional component flags
    if include_yogas:
        payload["include_yogas"] = True
    if include_panchang:
        payload["include_panchang"] = True
    if include_shadbala:
        payload["include_shadbala"] = True
    if include_ashtakavarga:
        payload["include_ashtakavarga"] = True
    if dasha_levels > 0:
        payload["dasha_levels"] = dasha_levels
    if vargas:
        payload["vargas"] = vargas

    return payload


# ═══════════════════════════════════════════════════════════════════════
#  PUBLIC API METHODS
# ═══════════════════════════════════════════════════════════════════════

import asyncio

async def get_vedic_chart(birth_data: dict[str, Any]) -> dict[str, Any]:
    """Fetch the basic Vedic birth chart (D1 Rasi chart with planets)."""

    client = await _get_client()
    payload = _build_birth_payload(birth_data)

    cache_key = _get_cache_key("vedic_chart", payload)
    if cache_key in _cache:
        logger.info("Using cached FreeAstroAPI vedic/calculate (basic chart)…")
        return _cache[cache_key]

    logger.info("Calling FreeAstroAPI vedic/calculate (basic chart)…")
    
    for attempt in range(5):
        resp = await client.post(config.VEDIC_CALCULATE_URL, json=payload)
        if resp.status_code == 429:
            logger.warning("Rate limited! Sleeping for 2.0s...")
            await asyncio.sleep(2.0)
            continue
        resp.raise_for_status()
        _cache[cache_key] = resp.json()
        return _cache[cache_key]
        
    resp.raise_for_status()
    return resp.json()


async def get_full_calculate(birth_data: dict[str, Any]) -> dict[str, Any]:
    """Fetch the full V2 Vedic calculation — chart + yogas + dasha + panchang + shadbala + ashtakavarga."""

    client = await _get_client()
    payload = _build_birth_payload(
        birth_data,
        include_yogas=True,
        include_panchang=True,
        include_shadbala=True,
        include_ashtakavarga=True,
        dasha_levels=2,
        vargas=[1, 9],  # D1 (Rasi) + D9 (Navamsa)
    )

    cache_key = _get_cache_key("full_calculate", payload)
    if cache_key in _cache:
        logger.info("Using cached FreeAstroAPI vedic/calculate (full)…")
        return _cache[cache_key]

    logger.info("Calling FreeAstroAPI vedic/calculate (full)…")
    
    for attempt in range(5):
        resp = await client.post(config.VEDIC_CALCULATE_URL, json=payload)
        if resp.status_code == 429:
            logger.warning("Rate limited! Sleeping for 2.0s...")
            await asyncio.sleep(2.0)
            continue
        resp.raise_for_status()
        _cache[cache_key] = resp.json()
        return _cache[cache_key]
        
    resp.raise_for_status()
    return resp.json()


async def get_planetary_strength(birth_data: dict[str, Any]) -> dict[str, Any]:
    """Fetch calibrated Shadbala & Ashtakavarga strength data."""

    client = await _get_client()
    payload = _build_birth_payload(birth_data)

    cache_key = _get_cache_key("planetary_strength", payload)
    if cache_key in _cache:
        logger.info("Using cached FreeAstroAPI vedic/strength…")
        return _cache[cache_key]

    logger.info("Calling FreeAstroAPI vedic/strength…")
    
    for attempt in range(5):
        resp = await client.post(config.VEDIC_STRENGTH_URL, json=payload)
        if resp.status_code == 429:
            logger.warning("Rate limited! Sleeping for 2.0s...")
            await asyncio.sleep(2.0)
            continue
        resp.raise_for_status()
        _cache[cache_key] = resp.json()
        return _cache[cache_key]
        
    resp.raise_for_status()
    return resp.json()


async def search_city(query: str) -> dict[str, Any]:
    """Search for a city to get lat/lng/timezone."""

    client = await _get_client()
    logger.info("Calling FreeAstroAPI geo/search for '%s'…", query)
    resp = await client.post(
        config.GEO_SEARCH_URL,
        json={"query": query},
    )
    resp.raise_for_status()
    return resp.json()


# ═══════════════════════════════════════════════════════════════════════
#  DATA EXTRACTION HELPERS
# ═══════════════════════════════════════════════════════════════════════

def extract_planets(api_response: dict[str, Any]) -> list[dict[str, Any]]:
    """Extract a normalised list of planet dicts from the FreeAstroAPI response."""

    planets_raw = []

    # The response shape has chart.planets as an array
    chart = api_response.get("chart", api_response.get("data", {}).get("chart", {}))
    if isinstance(chart, dict):
        planets_raw = chart.get("planets", [])

    if not planets_raw:
        # Try alternate paths
        planets_raw = api_response.get("planets", [])

    result = []
    for p in planets_raw:
        try:
            result.append({
                "name": str(p.get("name", p.get("planet", ""))),
                "sign": str(p.get("sign", "")),
                "sign_lord": str(p.get("sign_lord", p.get("signLord", ""))),
                "nakshatra": str(p.get("nakshatra", p.get("star", ""))),
                "nakshatra_lord": str(p.get("nakshatra_lord", p.get("starLord", ""))),
                "house": int(p.get("house", 0) or 0),
                "degree": float(p.get("longitude", p.get("degree", 0.0)) or 0.0),
                "retrograde": bool(p.get("retrograde", p.get("isRetrograde", False))),
                "dignity": str(p.get("dignity", p.get("status", ""))),
            })
        except Exception:
            pass
    return result


def extract_ascendant(api_response: dict[str, Any]) -> str:
    """Get the ascendant (Lagna) sign from the API response."""

    chart = api_response.get("chart", api_response.get("data", {}).get("chart", {}))
    if isinstance(chart, dict):
        asc = chart.get("ascendant", {})
        if isinstance(asc, dict):
            return asc.get("sign", "")
        return str(asc) if asc else ""
    return ""


def extract_yogas(api_response: dict[str, Any]) -> list[dict[str, Any]]:
    """Extract detected yogas from the full calculate response."""

    yogas_raw = api_response.get("yogas", api_response.get("data", {}).get("yogas", []))
    if not isinstance(yogas_raw, list):
        return []

    result = []
    for y in yogas_raw:
        try:
            planets = y.get("planets", y.get("involved_planets", []))
            if isinstance(planets, str):
                planets = [p.strip() for p in planets.split(",")]
            
            result.append({
                "name": str(y.get("name", "")),
                "description": str(y.get("description", y.get("meaning", ""))),
                "planets_involved": planets if isinstance(planets, list) else [],
                "strength": str(y.get("strength", "")),
            })
        except Exception:
            pass
    return result


def extract_dasha(api_response: dict[str, Any]) -> dict[str, Any]:
    """Extract current dasha information."""

    dasha = api_response.get("dasha", api_response.get("data", {}).get("dasha", {}))
    if isinstance(dasha, dict):
        return dasha
    return {}


def extract_panchang(api_response: dict[str, Any]) -> dict[str, Any]:
    """Extract panchang (tithi, nakshatra, yoga, karana, vara)."""

    try:
        panchang = api_response.get("panchang", api_response.get("data", {}).get("panchang", {}))
        if isinstance(panchang, dict) and panchang:
            return {
                "tithi": panchang.get("tithi", {}).get("name", str(panchang.get("tithi", ""))) if isinstance(panchang.get("tithi"), dict) else str(panchang.get("tithi", "")),
                "nakshatra": panchang.get("nakshatra", {}).get("name", str(panchang.get("nakshatra", ""))) if isinstance(panchang.get("nakshatra"), dict) else str(panchang.get("nakshatra", "")),
                "yoga": panchang.get("yoga", {}).get("name", str(panchang.get("yoga", ""))) if isinstance(panchang.get("yoga"), dict) else str(panchang.get("yoga", "")),
                "karana": panchang.get("karana", {}).get("name", str(panchang.get("karana", ""))) if isinstance(panchang.get("karana"), dict) else str(panchang.get("karana", "")),
                "vara": str(panchang.get("vara", panchang.get("weekday", ""))),
            }
    except Exception:
        pass
    return {}


def extract_strength(api_response: dict[str, Any]) -> dict[str, Any]:
    """Extract shadbala strength data."""

    shadbala = api_response.get("shadbala", api_response.get("data", {}).get("shadbala", {}))
    return shadbala if isinstance(shadbala, dict) else {}
