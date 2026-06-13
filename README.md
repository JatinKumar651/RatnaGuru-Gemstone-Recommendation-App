# RatnaGuru-Gemstone-Recommendation-App

A full-stack Vedic Astrology and Gemstone Recommendation platform built with React, Vite, Tailwind CSS, Three.js, and FastAPI.

## Features
- **3D Interactive UI**: Minimalistic design with rotating 3D gemstone built using `@react-three/fiber`.
- **Vedic Chart Calculation**: Integrates with FreeAstroAPI to fetch exact planetary positions, Ascendant, Moon Sign, Sun Sign, Yogas, and Dasha.
- **Personalized Gemstones**: Recommends primary, secondary, and remedial gemstones tailored to the user's specific birth chart and planetary dignities.
- **AI Astrologer Chat**: "RatnaGuru" AI powered by Groq (LLaMA 3) provides personalized guidance and answers follow-up astrology questions interactively.

## Tech Stack
- **Frontend**: React, Vite, Tailwind CSS v4, Three.js, Axios, React Router.
- **Backend**: Python, FastAPI, Uvicorn, HTTPX.
- **APIs**: FreeAstroAPI (Astrology calculations), Groq API (AI Guidance).

## Running Locally

### Backend Setup
```bash
cd backend
python -m venv venv
.\venv\Scripts\activate  # Windows
# source venv/bin/activate # Mac/Linux
pip install -r requirements.txt
```
Create a `.env` file in the `backend` folder:
```
ASTRO_API_KEY=your_freeastroapi_key
GROQ_API_KEY=your_groq_api_key
```
Run the server:
```bash
python -m uvicorn main:app --reload --port 8000
```

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```
