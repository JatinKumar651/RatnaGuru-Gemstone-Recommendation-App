"""Gemstone Recommendation App — FastAPI entry point."""

from __future__ import annotations

import logging

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routers.astro_router import router as astro_router

# ── Logging ───────────────────────────────────────────────────────────
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s │ %(levelname)-7s │ %(name)s │ %(message)s",
)

# ── App ───────────────────────────────────────────────────────────────
app = FastAPI(
    title="💎 Gemstone Recommendation API",
    description=(
        "Vedic astrology-powered gemstone recommendation engine. "
        "Collects birth data, analyses planetary positions via FreeAstroAPI, "
        "and provides personalised gemstone guidance with AI insights from Groq."
    ),
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc",
)

# ── CORS (allow frontend) ────────────────────────────────────────────
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Tighten in production
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ── Routers ───────────────────────────────────────────────────────────
app.include_router(astro_router)


# ── Health check ──────────────────────────────────────────────────────
@app.get("/", tags=["Health"])
async def health_check():
    """Root health-check endpoint."""
    return {
        "status": "✨ Gemstone Recommendation API is running",
        "version": "1.0.0",
        "docs": "/docs",
        "endpoints": {
            "birth_data": "POST /api/birth-data",
            "planets": "POST /api/planets",
            "gemstones": "POST /api/gemstones",
            "full_report": "POST /api/report",
            "chat": "POST /api/chat",
        },
    }


# ── Run directly ──────────────────────────────────────────────────────
if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
