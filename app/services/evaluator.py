from openai import OpenAI
from app.config import OPENAI_API_KEY
import json

client = OpenAI(api_key=OPENAI_API_KEY)

async def evaluate_answer(question, transcript):

    prompt = f"""
    Evaluate this interview answer.

    Question: {question}
    Answer: {transcript}

    Score from 0-10 strictly.

    Return JSON:
    {{
        "technical_score": number,
        "communication_score": number,
        "relevance_score": number,
        "confidence_score": number
    }}
    """

    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[{"role": "user", "content": prompt}],
        temperature=0
    )

    content = response.choices[0].message.content

    return json.loads(content)
