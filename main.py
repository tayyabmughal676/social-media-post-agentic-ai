from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import router
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create FastAPI app
app = FastAPI(
    title="LinkedIn Post Writer API",
    description="AI-powered LinkedIn post creation using CrewAI",
    version="1.0.0"
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(router)


@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "message": "LinkedIn Post Writer API",
        "version": "1.0.0",
        "status": "running",
        "endpoints": {
            "create_post": "/api/v1/create-post",
            "workflow_status": "/api/v1/workflow/{workflow_id}",
            "approve_workflow": "/api/v1/workflow/{workflow_id}/approve",
            "list_workflows": "/api/v1/workflows"
        }
    }


@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "timestamp": "2025-12-11T11:34:00Z",
        "version": "1.0.0"
    }


# if __name__ == "__main__":
#     uvicorn.run(
#         "main:app",
#         host="0.0.0.0",
#         port=8000,
#         reload=True
#     )
