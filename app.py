from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from orchestrator.orchestrator import Orchestrator
from fastapi.responses import StreamingResponse
from orchestrator.dependency_container import DependencyContainer
from services.common.speech_service import SpeechService
import os
import uuid
from fastapi import (
    FastAPI,
    UploadFile,
    File,
    Form,
    BackgroundTasks
)

app = FastAPI()

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Dependency Container
container = DependencyContainer()

# Initialize orchestrator
orchestrator = Orchestrator(container)

speech_service = SpeechService()

class ChatRequest(BaseModel):
    session_id: str
    query: str


@app.post("/chat")
async def chat(request: ChatRequest):

    print("Received Session:", request.session_id)
    print("Received Query:", request.query)

    stream_response = orchestrator.execute(
        session_id=request.session_id,
        query=request.query
    )

    return StreamingResponse(
        content=stream_response,
        media_type="text/event-stream"
    )
    
from fastapi import UploadFile, File
from faster_whisper import WhisperModel

model = WhisperModel(
    "tiny",
    device="cpu",
    compute_type="int8"
)

@app.post("/speech-to-text")
async def speech_to_text(
        file: UploadFile = File(...)
):

    temp_file = "voice.webm"

    with open(temp_file, "wb") as f:
        f.write(await file.read())

    segments, _ = model.transcribe(temp_file)

    transcript = ""

    for segment in segments:
        transcript += segment.text + " "

    return {
        "transcript": transcript.strip()
    }
@app.post("/voice-stream")
async def voice_stream(
    session_id: str = Form(...),
    file: UploadFile = File(...)
):

    temp_file = (
        f"voice_{uuid.uuid4()}.webm"
    )

    try:

        with open(
            temp_file,
            "wb"
        ) as f:

            f.write(
                await file.read()
            )

        segments, _ = (
            model.transcribe(
                temp_file
            )
        )

        transcript = ""

        for segment in segments:

            transcript += (
                segment.text + " "
            )

        transcript = (
            transcript.strip()
        )

        print(
            "Transcript:",
            transcript
        )

        async def generate():

            stream_response = (
                orchestrator
                .execute_voice(
                    query=transcript,
                    session_id=session_id
                )
            )

            async for chunk in (
                stream_response
            ):

                yield chunk

        return StreamingResponse(
            generate(),
            media_type=
            "text/plain"
        )

    finally:

        if os.path.exists(
            temp_file
        ):

            os.remove(
                temp_file
            )