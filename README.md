# CaptionCraft API

An AI-powered FastAPI app to generate social media captions using GPT.

## Endpoint

**POST** `/generate-caption`

### Request Example:
```json
{
  "prompt": "a cozy cafe morning",
  "tone": "romantic",
  "niche": "coffee",
  "platform": "Instagram"
}
```

### Response Example:
```json
{
  "caption": "Sipping dreams one cup at a time ☕🌸 #CafeVibes #RomanticMorning #CoffeeLover"
}
```

## Setup

1. Clone this repo
2. Create `.env` from `.env.example`
3. Install dependencies:
```
pip install -r requirements.txt
```
4. Run the app:
```
uvicorn main:app --reload
```
