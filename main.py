"""
A small FastAPI app.
Run with: uvicorn main:app --reload --port 8000
Docs at:  http://localhost:8000/docs
"""

from fastapi import FastAPI
from datetime import datetime
import random

app = FastAPI(title="My Little App", version="1.0.0")


# ── Routes ────────────────────────────────────────────────────────────────────

@app.get("/", tags=["General"])
def root():
    """Welcome endpoint."""
    return {"message": "Hello! My Little App is running 🚀", "docs": "/docs"}


@app.get("/time", tags=["Utilities"])
def get_time():
    """Return the current server date and time."""
    now = datetime.now()
    return {
        "time": now.strftime("%H:%M:%S"),
        "date": now.strftime("%A, %B %d, %Y"),
        "iso": now.isoformat(),
    }


@app.get("/dice", tags=["Fun"])
def roll_dice(sides: int = 6):
    """Roll a dice with the given number of sides (default: 6)."""
    if sides < 2:
        return {"error": "A die must have at least 2 sides."}
    result = random.randint(1, sides)
    return {"sides": sides, "result": result}


@app.get("/quote", tags=["Fun"])
def quote_of_the_day():
    """Return a random inspirational quote."""
    quotes = [
        {"text": "The only way to do great work is to love what you do.", "author": "Steve Jobs"},
        {"text": "In the middle of difficulty lies opportunity.", "author": "Albert Einstein"},
        {"text": "It does not matter how slowly you go as long as you do not stop.", "author": "Confucius"},
        {"text": "Life is what happens when you're busy making other plans.", "author": "John Lennon"},
        {"text": "The future belongs to those who believe in the beauty of their dreams.", "author": "Eleanor Roosevelt"},
    ]
    return random.choice(quotes)


@app.get("/health", tags=["General"])
def health_check():
    """Simple health check endpoint."""
    return {"status": "ok"}
