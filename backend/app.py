"""Local-only MEOW API with an optional OpenRouter intent classifier."""
from __future__ import annotations
import json
import os
from pathlib import Path
from typing import Literal
import httpx
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / ".env")
ALLOWED = {"greeting", "come", "food", "play", "affection", "space", "unknown"}
app = FastAPI(title="MEOW Local API", version="0.1.0")

class IntentRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)

def parse_intent_response(content: str) -> dict:
    payload = json.loads(content.strip())
    if not isinstance(payload, dict):
        raise ValueError("OpenRouter response must be a JSON object.")
    intent = payload.get("intent", "unknown")
    if intent not in ALLOWED:
        intent = "unknown"
    try:
        confidence = min(1.0, max(0.0, float(payload.get("confidence", 0.0))))
    except (TypeError, ValueError):
        confidence = 0.0
    explanation = str(payload.get("explanation", "No explanation supplied."))[:500]
    return {"intent": intent, "confidence": confidence, "explanation": explanation}

@app.get("/")
async def home():
    return FileResponse(ROOT / "index.html")

@app.get("/api/health")
async def health():
    return {"status": "ok", "app": "MEOW", "provider": "openrouter",
            "configured": bool(os.getenv("OPENROUTER_API_KEY")),
            "model": os.getenv("OPENROUTER_MODEL", "openrouter/free")}

@app.post("/api/intent")
async def estimate_intent(request: IntentRequest):
    api_key = os.getenv("OPENROUTER_API_KEY", "").strip()
    if not api_key:
        raise HTTPException(status_code=503, detail="OpenRouter is not configured. Add OPENROUTER_API_KEY to your local .env file and restart MEOW.")
    model = os.getenv("OPENROUTER_MODEL", "openrouter/free").strip()
    system_prompt = (
        "Classify the likely broad intention of a human message addressed to a cat. "
        "Understand multilingual text including Tamil and Tanglish. Do not claim to know what a cat understands. "
        "Choose exactly one: greeting, come, food, play, affection, space, unknown. "
        "Use unknown if ambiguous. Do not infer medical or emotional states. "
        "Return only JSON with keys intent, confidence (0 to 1), explanation (short, preferably same language)."
    )
    try:
        async with httpx.AsyncClient(timeout=35.0) as client:
            response = await client.post(
                "https://openrouter.ai/api/v1/chat/completions",
                headers={"Authorization": f"Bearer {api_key}", "Content-Type": "application/json",
                         "X-OpenRouter-Title": "MEOW Local", "X-OpenRouter-App-Visibility": "hidden"},
                json={"model": model, "temperature": 0.1, "max_tokens": 220,
                      "messages": [{"role": "system", "content": system_prompt},
                                   {"role": "user", "content": request.text}]})
            response.raise_for_status()
            body = response.json()
        result = parse_intent_response(body["choices"][0]["message"]["content"])
        result["model"] = body.get("model", model)
        return result
    except httpx.TimeoutException:
        raise HTTPException(status_code=504, detail="OpenRouter request timed out. Try again.")
    except httpx.HTTPStatusError as exc:
        status = exc.response.status_code
        if status == 401:
            detail = "OpenRouter rejected the API key. Check your local .env file."
        elif status == 402:
            detail = "OpenRouter reports insufficient credits or a key limit. Check your account limits."
        elif status == 429:
            detail = "OpenRouter rate limit reached. Wait and try again."
        else:
            detail = f"OpenRouter returned HTTP {status}. Check the selected model and account."
        raise HTTPException(status_code=502, detail=detail)
    except (KeyError, IndexError, TypeError, ValueError):
        raise HTTPException(status_code=502, detail="OpenRouter returned an unexpected response. Try another model.")
    except httpx.HTTPError:
        raise HTTPException(status_code=502, detail="Could not connect to OpenRouter. Check your internet connection.")
