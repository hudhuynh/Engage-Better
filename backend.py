import os
from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from groq import Groq
import json
import re

load_dotenv()
client = Groq(api_key=os.getenv("GROQ_API_KEY"))

with open(os.path.join(os.path.dirname(__file__), "src/clubs.json"), "r") as f:
    clubs = json.load(f)

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:3001", "http://localhost:3002"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

KEYWORD_EXPANSIONS = {
    "robotics": ["robot", "robotic", "autonomous", "mechatron", "robo", "robojackets"],
    "hardware": ["circuit", "embedded", "fpga", "electronics", "pcb", "microcontroller", "electrical", "soldering", "ieee"],
    "cs": ["computer science", "software", "programming", "coding", "developer", "hack", "computing"],
    "ai": ["machine learning", "deep learning", "data science", "neural", "artificial intelligence"],
    "business": ["entrepreneur", "consulting", "finance", "startup", "venture", "marketing"],
    "art": ["design", "creative", "music", "film", "photography", "media"],
    "community": ["volunteer", "service", "outreach", "philanthropy", "nonprofit"],
    "gaming": ["game", "esport", "videogame", "chess", "tabletop"],
    "sports": ["athletic", "fitness", "outdoor", "climbing", "cycling", "running"],
    "research": ["lab", "research", "academic", "science", "engineering"],
    "social": ["culture", "diversity", "international", "identity", "community"],
}

def search_clubs(query: str, top_k: int = 10) -> list:
    query_lower = query.lower()
    query_words = set(re.sub(r'[^\w\s]', '', query_lower).split())

    expanded = set(query_words)
    for key, synonyms in KEYWORD_EXPANSIONS.items():
        if key in query_lower:
            expanded.update(synonyms)
        for syn in synonyms:
            if syn in query_lower:
                expanded.add(key)
                expanded.update(synonyms)

    scored = []
    for club in clubs:
        name = club['name'].lower()
        text = f"{club['name']} {club['shortName']} {club['summary']} {club['description']} {' '.join(club['categories'])}".lower()
        text = re.sub(r'<[^>]+>', '', text)
        score = sum(3 if word in name else 1 for word in expanded if word in text)
        if score > 0:
            scored.append((score, club))
    scored.sort(key=lambda x: x[0], reverse=True)
    return [club for _, club in scored[:top_k]]

def format_clubs_for_context(matched_clubs: list) -> str:
    lines = []
    for club in matched_clubs:
        desc = re.sub(r'<[^>]+>', '', club.get('description') or club.get('summary', ''))
        link = f"https://gatech.campuslabs.com/engage/organization/{club.get('websiteKey', '')}"
        lines.append(
            f"- **{club['name']}** ({', '.join(club['categories'])}): {desc[:400]} [Engage Page]({link})"
        )
    return "\n".join(lines)

@app.post("/chat")
async def chat(req: ChatRequest):
    matched = search_clubs(req.message)

    if matched:
        context = format_clubs_for_context(matched)
        system = (
            "You are Engage Aid, a helpful assistant for Georgia Tech students looking for clubs on GT Engage. "
            "ONLY recommend clubs that are DIRECTLY relevant to the student's query. "
            "Do NOT stretch or force irrelevant clubs to fit the query. "
            "Do NOT explain how an unrelated club 'might' be relevant. "
            "If a club is not clearly related to what the student asked for, do not include it. "
            "If fewer than 3 clubs are a good match, only list those few and say there aren't many options. "
            "For each recommended club include: name, what they do, how to get involved, and their Engage page link. "
            "Use markdown with bold club names and bullet points."
        )
        user = f"""Here are relevant clubs based on the student's query:

{context}

Student's question: {req.message}

Recommend the best matching clubs from the list above including their Engage page links. If none are a great fit, say so honestly and suggest browsing https://gatech.campuslabs.com/engage/organizations."""
    else:
        system = "You are Engage Aid, a helpful assistant for Georgia Tech students looking for clubs on GT Engage."
        user = f"""The student asked: {req.message}

No clubs matched their query. Help them think about what they're looking for and suggest browsing https://gatech.campuslabs.com/engage/organizations."""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {"role": "system", "content": system},
            {"role": "user", "content": user},
        ],
        max_tokens=1024,
    )
    return {"reply": response.choices[0].message.content}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)