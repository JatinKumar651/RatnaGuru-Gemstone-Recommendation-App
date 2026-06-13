"""API router — all gemstone recommendation endpoints."""

from __future__ import annotations

import logging
from typing import Any

from fastapi import APIRouter, HTTPException

from models.schemas import (
    BirthChartResponse,
    BirthDataRequest,
    ChatRequest,
    ChatResponse,
    FullReportResponse,
    GemstoneRecommendation,
    GemstoneResponse,
    PanchangInfo,
    PlanetInfo,
    PlanetsResponse,
    YogaInfo,
)
from services import astro_service, gemstone_service, groq_service

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/api", tags=["Astrology & Gemstones"])


# ═══════════════════════════════════════════════════════════════════════
#  1. BIRTH DATA — validate & echo back with basic zodiac info
# ═══════════════════════════════════════════════════════════════════════

@router.post("/birth-data", response_model=BirthChartResponse)
async def submit_birth_data(data: BirthDataRequest):
    """Submit birth data and get validated birth info with ascendant & moon sign."""

    try:
        birth_dict = data.model_dump()
        api_resp = await astro_service.get_vedic_chart(birth_dict)

        ascendant = astro_service.extract_ascendant(api_resp)
        planets = astro_service.extract_planets(api_resp)

        # Find moon sign and sun sign
        moon_sign = ""
        sun_sign = ""
        nakshatra = ""
        for p in planets:
            if p.get("name", "").lower() == "moon":
                moon_sign = p.get("sign", "")
                nakshatra = p.get("nakshatra", "")
            elif p.get("name", "").lower() == "sun":
                sun_sign = p.get("sign", "")

        return BirthChartResponse(
            name=data.name,
            birth_details=birth_dict,
            ascendant=ascendant,
            moon_sign=moon_sign,
            sun_sign=sun_sign,
            nakshatra=nakshatra,
        )

    except Exception as e:
        logger.exception("Error in /birth-data")
        raise HTTPException(status_code=500, detail=f"Failed to process birth data: {e}")


# ═══════════════════════════════════════════════════════════════════════
#  2. PLANETS — all planetary positions
# ═══════════════════════════════════════════════════════════════════════

@router.post("/planets", response_model=PlanetsResponse)
async def get_planets(data: BirthDataRequest):
    """Get all planetary positions for the birth chart."""

    try:
        birth_dict = data.model_dump()
        api_resp = await astro_service.get_vedic_chart(birth_dict)

        planets_raw = astro_service.extract_planets(api_resp)
        ascendant = astro_service.extract_ascendant(api_resp)

        planets = [PlanetInfo(**p) for p in planets_raw]

        return PlanetsResponse(
            planets=planets,
            ascendant=ascendant,
            raw_data=api_resp,
        )

    except Exception as e:
        logger.exception("Error in /planets")
        raise HTTPException(status_code=500, detail=f"Failed to fetch planets: {e}")


# ═══════════════════════════════════════════════════════════════════════
#  3. GEMSTONES — personalised gemstone recommendations
# ═══════════════════════════════════════════════════════════════════════

@router.post("/gemstones", response_model=GemstoneResponse)
async def get_gemstones(data: BirthDataRequest):
    """Get personalised gemstone recommendations based on birth chart analysis."""

    try:
        birth_dict = data.model_dump()

        # Fetch chart + strength in parallel-ish calls
        chart_resp = await astro_service.get_vedic_chart(birth_dict)
        strength_resp: dict[str, Any] = {}
        try:
            strength_resp = await astro_service.get_planetary_strength(birth_dict)
        except Exception:
            logger.warning("Strength endpoint failed — proceeding without shadbala data")

        planets = astro_service.extract_planets(chart_resp)
        ascendant = astro_service.extract_ascendant(chart_resp)
        strength_data = astro_service.extract_strength(strength_resp)

        # Determine ascendant lord
        asc_lord = gemstone_service.SIGN_LORD_MAP.get(ascendant.strip().title(), "")

        # Generate recommendations
        recs = gemstone_service.generate_recommendations(planets, ascendant, strength_data)
        summary = gemstone_service.generate_summary(recs, ascendant)

        return GemstoneResponse(
            recommendations=[GemstoneRecommendation(**r) for r in recs],
            ascendant=ascendant,
            ascendant_lord=asc_lord,
            summary=summary,
        )

    except Exception as e:
        logger.exception("Error in /gemstones")
        raise HTTPException(status_code=500, detail=f"Failed to generate gemstone recommendations: {e}")


# ═══════════════════════════════════════════════════════════════════════
#  4. FULL REPORT — comprehensive analysis + AI guidance
# ═══════════════════════════════════════════════════════════════════════

@router.post("/report", response_model=FullReportResponse)
async def get_full_report(data: BirthDataRequest):
    """Get a comprehensive report: planets + gemstones + yogas + dasha + AI guidance."""

    try:
        birth_dict = data.model_dump()

        # Fetch full calculation
        full_resp = await astro_service.get_full_calculate(birth_dict)

        # Fetch strength data
        strength_resp: dict[str, Any] = {}
        try:
            strength_resp = await astro_service.get_planetary_strength(birth_dict)
        except Exception:
            logger.warning("Strength endpoint failed — proceeding without shadbala data")

        # Extract all data
        planets = astro_service.extract_planets(full_resp)
        ascendant = astro_service.extract_ascendant(full_resp)
        yogas = astro_service.extract_yogas(full_resp)
        dasha = astro_service.extract_dasha(full_resp)
        panchang = astro_service.extract_panchang(full_resp)
        strength_data = astro_service.extract_strength(strength_resp)

        # Generate gemstone recommendations
        gem_recs = gemstone_service.generate_recommendations(planets, ascendant, strength_data)

        # Get AI guidance from Groq
        ai_guidance = await groq_service.get_detailed_guidance(
            birth_data=birth_dict,
            planets=planets,
            gemstone_recommendations=gem_recs,
            ascendant=ascendant,
            yogas=yogas,
            dasha=dasha,
        )

        # Find moon/sun signs
        moon_sign, sun_sign, nakshatra_name = "", "", ""
        for p in planets:
            if p.get("name", "").lower() == "moon":
                moon_sign = p.get("sign", "")
                nakshatra_name = p.get("nakshatra", "")
            elif p.get("name", "").lower() == "sun":
                sun_sign = p.get("sign", "")

        return FullReportResponse(
            birth_info=BirthChartResponse(
                name=data.name,
                birth_details=birth_dict,
                ascendant=ascendant,
                moon_sign=moon_sign,
                sun_sign=sun_sign,
                nakshatra=nakshatra_name,
            ),
            planets=[PlanetInfo(**p) for p in planets],
            gemstones=[GemstoneRecommendation(**r) for r in gem_recs],
            yogas=[YogaInfo(**y) for y in yogas],
            current_dasha=dasha,
            panchang=PanchangInfo(**panchang) if panchang else None,
            ai_guidance=ai_guidance,
            strength_data=strength_data,
        )

    except Exception as e:
        logger.exception("Error in /report")
        raise HTTPException(status_code=500, detail=f"Failed to generate report: {e}")


# ═══════════════════════════════════════════════════════════════════════
#  5. CHAT — follow-up Q&A with AI astrologer
# ═══════════════════════════════════════════════════════════════════════

@router.post("/chat", response_model=ChatResponse)
async def chat_with_astrologer(data: ChatRequest):
    """Ask follow-up questions to the AI Vedic astrology gemstone expert."""

    try:
        birth_dict = data.birth_data.model_dump()

        reply, updated_history = await groq_service.chat_with_astrologer(
            message=data.message,
            birth_data=birth_dict,
            conversation_history=data.conversation_history,
        )

        return ChatResponse(
            reply=reply,
            conversation_history=updated_history,
        )

    except Exception as e:
        logger.exception("Error in /chat")
        raise HTTPException(status_code=500, detail=f"Chat error: {e}")
