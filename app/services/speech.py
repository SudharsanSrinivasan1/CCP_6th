from openai import OpenAI
from app.config import OPENAI_API_KEY
import base64
import tempfile

client = OpenAI(api_key=OPENAI_API_KEY)

async def transcribe_chunk(audio_base64):

    audio_bytes = base64.b64decode(audio_base64)

    with tempfile.NamedTemporaryFile(delete=True, suffix=".wav") as tmp:
        tmp.write(audio_bytes)
        tmp.flush()

        transcript = client.audio.transcriptions.create(
            model="whisper-1",
            file=open(tmp.name, "rb")
        )

    return transcript.text
