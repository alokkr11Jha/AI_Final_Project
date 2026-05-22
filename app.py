from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from orchestrator.orchestrator import Orchestrator
from fastapi.responses import StreamingResponse
from orchestrator.dependency_container import DependencyContainer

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