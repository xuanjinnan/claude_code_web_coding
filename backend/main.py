from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import StreamingResponse
from pydantic import BaseModel
from typing import List, Optional
import openai
import os
import json

app = FastAPI(title="Chatbot API")

# CORS configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# OpenAI configuration
openai.api_key = os.getenv("OPENAI_API_KEY")


class Message(BaseModel):
    role: str
    content: str


class ChatRequest(BaseModel):
    messages: List[Message]
    model: Optional[str] = "gpt-3.5-turbo"
    temperature: Optional[float] = 0.7
    stream: Optional[bool] = True


@app.get("/")
async def root():
    return {"message": "Chatbot API is running"}


@app.get("/health")
async def health():
    return {"status": "healthy"}


async def generate_chat_stream(messages: List[dict], model: str, temperature: float):
    """Generate streaming chat responses from OpenAI"""
    try:
        response = openai.ChatCompletion.create(
            model=model,
            messages=messages,
            temperature=temperature,
            stream=True
        )

        for chunk in response:
            if chunk.choices[0].delta.get("content"):
                content = chunk.choices[0].delta.content
                yield f"data: {json.dumps({'content': content})}\n\n"

        yield "data: [DONE]\n\n"

    except Exception as e:
        yield f"data: {json.dumps({'error': str(e)})}\n\n"


@app.post("/chat")
async def chat(request: ChatRequest):
    """Chat endpoint with streaming support"""
    if not openai.api_key:
        raise HTTPException(
            status_code=500,
            detail="OpenAI API key is not configured"
        )

    messages = [msg.dict() for msg in request.messages]

    if request.stream:
        return StreamingResponse(
            generate_chat_stream(messages, request.model, request.temperature),
            media_type="text/event-stream"
        )
    else:
        # Non-streaming response
        try:
            response = openai.ChatCompletion.create(
                model=request.model,
                messages=messages,
                temperature=request.temperature
            )
            return {
                "message": response.choices[0].message.content,
                "usage": response.usage
            }
        except Exception as e:
            raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
