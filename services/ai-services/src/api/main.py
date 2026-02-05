from fastapi import FastAPI
from pydantic import BaseModel

from src.nlp.parser import parser

app = FastAPI(title="QATALYZER AI Services", version="0.1.0")


class ParseRequest(BaseModel):
    text: str
    language: str = "id"


@app.get("/health")
def health() -> dict:
    return {"success": True, "data": {"service": "ai-services", "status": "ok"}}


@app.post("/api/v1/nlp/parse")
def parse_commands(request: ParseRequest) -> dict:
    commands = parser.parse(request.text, request.language)
    return {"success": True, "data": commands}
