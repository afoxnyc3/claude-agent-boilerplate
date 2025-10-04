"""
FastAPI Deployment - REST API for the agent
Perfect for production deployments and integrations
"""

import sys
from pathlib import Path
from typing import Optional

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent.parent))

from agent import send_query

# Initialize FastAPI app
app = FastAPI(
    title="AI Agent API",
    description="REST API for Claude Code SDK agent",
    version="1.0.0",
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure appropriately for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request/Response models
class QueryRequest(BaseModel):
    prompt: str
    output_style: Optional[str] = None
    continue_conversation: bool = False


class QueryResponse(BaseModel):
    result: str
    num_messages: int


class HealthResponse(BaseModel):
    status: str
    version: str


# Session storage (use Redis in production)
sessions = {}


@app.get("/", response_model=HealthResponse)
async def health_check():
    """Health check endpoint"""
    return HealthResponse(status="healthy", version="1.0.0")


@app.post("/query", response_model=QueryResponse)
async def query_agent(request: QueryRequest):
    """
    Send a query to the agent

    - **prompt**: The query text
    - **output_style**: Optional output style (concise, detailed)
    - **continue_conversation**: Whether to continue previous conversation
    """
    try:
        result, messages = await send_query(
            prompt=request.prompt,
            output_style=request.output_style,
            continue_conversation=request.continue_conversation,
        )

        if result is None:
            raise HTTPException(status_code=500, detail="Agent returned no result")

        return QueryResponse(
            result=result,
            num_messages=len(messages)
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.post("/query/simple")
async def query_simple(request: QueryRequest):
    """Simplified query endpoint that returns just the text result"""
    try:
        result, _ = await send_query(
            prompt=request.prompt,
            output_style=request.output_style,
            continue_conversation=request.continue_conversation,
        )

        if result is None:
            raise HTTPException(status_code=500, detail="Agent returned no result")

        return {"result": result}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@app.get("/styles")
async def list_output_styles():
    """List available output styles"""
    return {
        "styles": [
            {"name": "default", "description": "Standard agent output"},
            {"name": "concise", "description": "Brief, bullet-point style"},
            {"name": "detailed", "description": "Comprehensive, in-depth output"},
        ]
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="0.0.0.0", port=8000)
