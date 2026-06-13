"""Pydantic request / response schemas for the Gemstone Recommendation API."""

from __future__ import annotations

from typing import Any, Optional
from pydantic import BaseModel, Field


# ═══════════════════════════════════════════════════════════════════════
#  REQUEST MODELS
# ═══════════════════════════════════════════════════════════════════════

class BirthDataRequest(BaseModel):
    """User-submitted birth information."""

    name: str = Field(..., min_length=1, max_length=100, description="User's name")
    year: int = Field(..., ge=1900, le=2100, description="Birth year")
    month: int = Field(..., ge=1, le=12, description="Birth month (1-12)")
    day: int = Field(..., ge=1, le=31, description="Birth day")
    hour: int = Field(..., ge=0, le=23, description="Birth hour (0-23, 24h format)")
    minute: int = Field(..., ge=0, le=59, description="Birth minute (0-59)")
    city: str = Field(..., min_length=1, description="Birth city name")
    lat: Optional[float] = Field(None, ge=-90, le=90, description="Birth latitude")
    lng: Optional[float] = Field(None, ge=-180, le=180, description="Birth longitude")
    tz_str: Optional[str] = Field(None, description="Timezone e.g. Asia/Kolkata. AUTO if omitted")

    model_config = {"json_schema_extra": {
        "examples": [{
            "name": "Jatin",
            "year": 2000,
            "month": 3,
            "day": 15,
            "hour": 10,
            "minute": 30,
            "city": "Delhi",
            "lat": 28.6139,
            "lng": 77.2090,
            "tz_str": "Asia/Kolkata",
        }]
    }}


class ChatRequest(BaseModel):
    """Follow-up question to the AI astrologer."""

    message: str = Field(..., min_length=1, max_length=2000, description="User question")
    birth_data: BirthDataRequest = Field(..., description="Original birth data for context")
    conversation_history: list[dict[str, str]] = Field(
        default_factory=list,
        description="Previous chat messages [{role, content}, ...]",
    )


# ═══════════════════════════════════════════════════════════════════════
#  RESPONSE MODELS
# ═══════════════════════════════════════════════════════════════════════

class PlanetInfo(BaseModel):
    """Planetary position details."""

    name: str
    sign: str = ""
    sign_lord: str = ""
    nakshatra: str = ""
    nakshatra_lord: str = ""
    house: int | str = 0
    degree: float = 0.0
    retrograde: bool = False
    dignity: str = ""  # exalted / debilitated / own / etc.


class GemstoneRecommendation(BaseModel):
    """A single gemstone recommendation with wearing instructions."""

    gemstone: str
    semi_gemstone: str
    associated_planet: str
    reason: str
    finger: str
    metal: str
    day_to_wear: str
    weight_carat: str
    mantra: str = ""
    deity: str = ""
    priority: str = "primary"  # primary / secondary / remedial


class YogaInfo(BaseModel):
    """Detected Vedic yoga."""

    name: str
    description: str = ""
    planets_involved: list[str] = Field(default_factory=list)
    strength: str = ""


class DashaPeriod(BaseModel):
    """Vimshottari Dasha period."""

    planet: str
    start_date: str
    end_date: str
    sub_periods: list[DashaPeriod] = Field(default_factory=list)


# Allow self-referencing for nested dasha
DashaPeriod.model_rebuild()


class PanchangInfo(BaseModel):
    """Panchang details for the birth date."""

    tithi: str = ""
    nakshatra: str = ""
    yoga: str = ""
    karana: str = ""
    vara: str = ""


class BirthChartResponse(BaseModel):
    """Validated birth info echoed back with computed zodiac details."""

    name: str
    birth_details: dict[str, Any]
    ascendant: str = ""
    moon_sign: str = ""
    sun_sign: str = ""
    nakshatra: str = ""


class PlanetsResponse(BaseModel):
    """All planetary positions."""

    planets: list[PlanetInfo]
    ascendant: str = ""
    raw_data: dict[str, Any] = Field(default_factory=dict)


class GemstoneResponse(BaseModel):
    """Gemstone recommendations with full wearing instructions."""

    recommendations: list[GemstoneRecommendation]
    ascendant: str = ""
    ascendant_lord: str = ""
    summary: str = ""


class FullReportResponse(BaseModel):
    """Comprehensive gemstone report — planets + gemstones + yogas + dasha + AI guidance."""

    birth_info: BirthChartResponse
    planets: list[PlanetInfo]
    gemstones: list[GemstoneRecommendation]
    yogas: list[YogaInfo] = Field(default_factory=list)
    current_dasha: dict[str, Any] = Field(default_factory=dict)
    panchang: PanchangInfo | None = None
    ai_guidance: str = ""
    strength_data: dict[str, Any] = Field(default_factory=dict)


class ChatResponse(BaseModel):
    """AI astrologer chat reply."""

    reply: str
    conversation_history: list[dict[str, str]]
