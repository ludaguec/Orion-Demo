from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
from dotenv import load_dotenv
from reasoning.engine import ReasoningEngine
from integrations.data_loader import DataLoader

# Load environment variables
load_dotenv()

# Initialize FastAPI app
app = FastAPI(
    title="Orion - Enterprise Reasoning Layer",
    description="Ask questions across your enterprise systems",
    version="0.1.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize reasoning engine and data loader
reasoning_engine = ReasoningEngine()
data_loader = DataLoader()

# Request/Response models
class QueryRequest(BaseModel):
    query: str

class QueryResponse(BaseModel):
    answer: str
    reasoning: str
    sources: list[str] = []

@app.on_event("startup")
async def startup():
    """Initialize data on startup"""
    await data_loader.initialize()
    print("Orion initialized successfully")

@app.on_event("shutdown")
async def shutdown():
    """Cleanup on shutdown"""
    print("Orion shutting down")

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "service": "Orion Enterprise Reasoning Layer",
        "version": "0.1.0"
    }

@app.post("/api/query", response_model=QueryResponse)
async def query_endpoint(request: QueryRequest):
    """
    Process a natural language query across enterprise systems

    Example: "Why is revenue down this month?"
    """
    try:
        if not request.query.strip():
            raise HTTPException(status_code=400, detail="Query cannot be empty")

        # Fetch data from integrations
        context_data = await data_loader.fetch_context_data(request.query)

        # Run reasoning engine
        result = await reasoning_engine.reason(request.query, context_data)

        return QueryResponse(
            answer=result["answer"],
            reasoning=result["reasoning"],
            sources=result.get("sources", [])
        )

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/sources")
async def get_sources():
    """Get list of connected data sources"""
    return {
        "sources": [
            {"name": "HubSpot", "type": "CRM", "status": "connected"},
            {"name": "NetSuite", "type": "ERP", "status": "connected"}
        ]
    }

@app.get("/api/semantic-model")
async def get_semantic_model():
    """Get the semantic model linking entities"""
    return {
        "entities": [
            {"name": "Customer", "sources": ["HubSpot", "NetSuite"]},
            {"name": "Region", "sources": ["HubSpot", "NetSuite"]},
            {"name": "Revenue", "sources": ["NetSuite", "Analytics"]},
            {"name": "Pipeline", "sources": ["HubSpot"]},
            {"name": "OrderStatus", "sources": ["NetSuite"]}
        ],
        "relationships": [
            {"source": "Customer", "target": "Revenue", "relation": "generates"},
            {"source": "Region", "target": "Customer", "relation": "contains"},
            {"source": "Customer", "target": "Pipeline", "relation": "has"}
        ]
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
