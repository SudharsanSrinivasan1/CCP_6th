import json
from app.services.speech import transcribe_chunk
from app.services.evaluator import evaluate_answer
from app.services.scoring import compute_overall

async def interview_session(websocket):

    transcript_buffer = ""
    question = ""

    while True:
        data = await websocket.receive_text()
        message = json.loads(data)

        if message["type"] == "start":
            question = message["question"]
            transcript_buffer = ""

        elif message["type"] == "audio_chunk":
            partial_text = await transcribe_chunk(message["data"])
            transcript_buffer += " " + partial_text

        elif message["type"] == "end_answer":

            scores = await evaluate_answer(question, transcript_buffer)
            overall = compute_overall(scores)

            await websocket.send_text(json.dumps({
                "type": "final_result",
                "transcript": transcript_buffer,
                "scores": scores,
                "overall_score": overall
            }))

            break
