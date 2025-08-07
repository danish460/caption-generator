from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import openai
import os
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

# Allow CORS for frontend use
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

openai.api_key = os.getenv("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")

class CaptionRequest(BaseModel):
    prompt: str
    tone: str
    niche: str
    platform: str

@app.post("/generate-caption")
def generate_caption(data: CaptionRequest):
    try:
        system_prompt = (
            f"You are a social media caption expert. Generate a {data.tone} caption "
            f"for a post in the {data.niche} niche on {data.platform}. "
            f"The user gave the following idea: {data.prompt}. "
            "Make it engaging, include emojis and 3 hashtags."
        )

        response = openai.ChatCompletion.create(
            model="gpt-4",
            messages=[{"role": "user", "content": system_prompt}],
            max_tokens=150,
            temperature=0.9,
        )

        caption = response.choices[0].message.content.strip()
        return {"caption": caption}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
