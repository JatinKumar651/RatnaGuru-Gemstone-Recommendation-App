"""Application configuration — loads .env and exposes settings."""

import os
from dotenv import load_dotenv

load_dotenv()

# ── API Keys ──────────────────────────────────────────────────────────
ASTRO_API_KEY: str = os.getenv("ASTRO_API_KEY", "")
GROQ_API_KEY: str = os.getenv("GROQ_API_KEY", "")

# ── FreeAstroAPI ──────────────────────────────────────────────────────
ASTRO_BASE_URL: str = "https://api.freeastroapi.com"
VEDIC_CALCULATE_URL: str = f"{ASTRO_BASE_URL}/api/v2/vedic/calculate"
VEDIC_STRENGTH_URL: str = f"{ASTRO_BASE_URL}/api/v2/vedic/strength"
GEO_SEARCH_URL: str = f"{ASTRO_BASE_URL}/api/v2/geo/search"

# ── Groq ──────────────────────────────────────────────────────────────
GROQ_MODEL: str = "llama-3.3-70b-versatile"

# ── Defaults ──────────────────────────────────────────────────────────
DEFAULT_AYANAMSHA: str = "lahiri"
DEFAULT_HOUSE_SYSTEM: str = "whole_sign"
DEFAULT_NODE_TYPE: str = "mean"
