"""Groq AI service — detailed gemstone guidance & follow-up chat.

Uses the AsyncGroq client with llama-3.3-70b-versatile for rich,
context-aware astrological guidance.
"""

from __future__ import annotations

import json
import logging
from typing import Any

from groq import AsyncGroq

import config

logger = logging.getLogger(__name__)

_groq_client: AsyncGroq | None = None


def _get_groq_client() -> AsyncGroq:
    """Return (or create) the Groq async client."""
    global _groq_client
    if _groq_client is None:
        _groq_client = AsyncGroq(api_key=config.GROQ_API_KEY)
    return _groq_client


# ═══════════════════════════════════════════════════════════════════════
#  SYSTEM PROMPTS
# ═══════════════════════════════════════════════════════════════════════

GEMSTONE_EXPERT_PROMPT = """You are **RatnaGuru**, a world-class Vedic astrology gemstone expert with 30+ years of experience. You provide detailed, personalised gemstone guidance based on birth chart data.

Your guidance must include:
1. **Why each gemstone was recommended** — explain the astrological reasoning in simple terms
2. **Benefits** — what positive effects the user can expect
3. **Cautions** — any precautions or gemstones to avoid
4. **How to wear** — purification rituals, ideal timing, mantra to chant
5. **Lifestyle tips** — dietary or behavioral suggestions aligned with planetary energies
6. **Priority** — which gemstone to wear first and why

Rules:
- Be empathetic and encouraging, not alarming
- Use both English and Hindi/Sanskrit terms where appropriate
- Always add a disclaimer that this is for educational purposes and to consult a qualified astrologer
- Keep the response well-structured with clear sections and bullet points
- Be concise but comprehensive — aim for 400-600 words"""


CHAT_SYSTEM_PROMPT = """You are **RatnaGuru**, a friendly Vedic astrology gemstone expert. You are having a follow-up conversation with a user about their birth chart and gemstone recommendations.

You have access to their birth chart data and previous recommendations. Answer their questions clearly and helpfully.

Rules:
- Stay focused on gemstones, Vedic astrology, and related spiritual guidance
- If asked about unrelated topics, politely redirect to astrology
- Be warm, supportive, and knowledgeable
- Use practical language that non-experts can understand
- Include relevant Sanskrit/Hindi terms with translations
- Keep responses under 300 words unless the question requires more detail"""


# ═══════════════════════════════════════════════════════════════════════
#  PUBLIC METHODS
# ═══════════════════════════════════════════════════════════════════════

async def get_detailed_guidance(
    birth_data: dict[str, Any],
    planets: list[dict[str, Any]],
    gemstone_recommendations: list[dict[str, Any]],
    ascendant: str,
    yogas: list[dict[str, Any]] | None = None,
    dasha: dict[str, Any] | None = None,
) -> str:
    """Generate detailed AI-powered gemstone guidance based on the full chart analysis."""

    # Build a concise context for the LLM
    context_parts = [
        f"## Birth Data\nName: {birth_data.get('name', 'User')}\n"
        f"DOB: {birth_data['day']}/{birth_data['month']}/{birth_data['year']} "
        f"at {birth_data['hour']:02d}:{birth_data['minute']:02d}\n"
        f"Place: {birth_data.get('city', 'Unknown')}\n"
        f"Ascendant: {ascendant}\n",
    ]

    # Planet positions
    context_parts.append("## Planetary Positions")
    for p in planets[:9]:  # Limit to 9 main planets
        retro = " (R)" if p.get("retrograde") else ""
        context_parts.append(
            f"- {p['name']}: {p.get('sign', '?')} "
            f"(House {p.get('house', '?')}){retro}"
        )

    # Gemstone recommendations
    context_parts.append("\n## Gemstone Recommendations")
    for g in gemstone_recommendations:
        context_parts.append(
            f"- [{g.get('priority', '').upper()}] {g['gemstone']} for "
            f"{g['associated_planet']}: {g.get('reason', '')}"
        )

    # Yogas
    if yogas:
        context_parts.append("\n## Active Yogas")
        for y in yogas[:5]:
            context_parts.append(f"- {y.get('name', '')}: {y.get('description', '')}")

    # Dasha
    if dasha:
        context_parts.append(f"\n## Current Dasha Period\n{json.dumps(dasha, default=str)[:500]}")

    context = "\n".join(context_parts)

    # Call Groq
    client = _get_groq_client()

    try:
        completion = await client.chat.completions.create(
            model=config.GROQ_MODEL,
            messages=[
                {"role": "system", "content": GEMSTONE_EXPERT_PROMPT},
                {
                    "role": "user",
                    "content": (
                        f"Based on the following birth chart analysis, provide detailed "
                        f"gemstone guidance for this person:\n\n{context}"
                    ),
                },
            ],
            temperature=0.7,
            max_tokens=2048,
        )
        return completion.choices[0].message.content or "Unable to generate guidance."

    except Exception as e:
        logger.error("Groq API error: %s", e)
        return (
            "⚠️ AI guidance is temporarily unavailable. "
            "Please refer to the gemstone recommendations above and consult a Vedic astrologer."
        )


async def chat_with_astrologer(
    message: str,
    birth_data: dict[str, Any],
    conversation_history: list[dict[str, str]],
) -> tuple[str, list[dict[str, str]]]:
    """Follow-up chat with the AI astrologer.

    Returns (reply, updated_conversation_history).
    """

    # Build context about the user
    context = (
        f"User's birth data: {birth_data.get('name', 'User')}, "
        f"born {birth_data['day']}/{birth_data['month']}/{birth_data['year']} "
        f"at {birth_data['hour']:02d}:{birth_data['minute']:02d} "
        f"in {birth_data.get('city', 'Unknown')}."
    )

    # Build messages
    messages: list[dict[str, str]] = [
        {"role": "system", "content": f"{CHAT_SYSTEM_PROMPT}\n\n{context}"},
    ]

    # Add conversation history (last 10 messages to stay within token limits)
    for msg in conversation_history[-10:]:
        messages.append({"role": msg.get("role", "user"), "content": msg.get("content", "")})

    # Add current message
    messages.append({"role": "user", "content": message})

    client = _get_groq_client()

    try:
        completion = await client.chat.completions.create(
            model=config.GROQ_MODEL,
            messages=messages,
            temperature=0.7,
            max_tokens=1024,
        )
        reply = completion.choices[0].message.content or "I couldn't generate a response."

    except Exception as e:
        logger.error("Groq chat error: %s", e)
        reply = "⚠️ AI chat is temporarily unavailable. Please try again later."

    # Update conversation history
    updated_history = conversation_history.copy()
    updated_history.append({"role": "user", "content": message})
    updated_history.append({"role": "assistant", "content": reply})

    return reply, updated_history
