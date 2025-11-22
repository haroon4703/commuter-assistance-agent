"""
Main FastAPI application for the Commuter Assistance Agent.
Implements the exact API format specified in the Agents Format Guide.
"""
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from models import AgentRequest, AgentResponse, HealthResponse, Status
from commuter_agent import CommuterAgentLogic
from config import Config
import uvicorn
import logging
import asyncio
from contextlib import asynccontextmanager

# Setup logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize agent logic
agent_logic = CommuterAgentLogic()


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Lifespan context manager for startup and shutdown events."""
    # Startup
    logger.info(f"Starting {Config.AGENT_DISPLAY_NAME}")
    logger.info(f"Agent name: {Config.AGENT_NAME}")
    logger.info(f"Intents: {', '.join(Config.INTENTS)}")
    yield
    # Shutdown
    logger.info(f"Shutting down {Config.AGENT_DISPLAY_NAME}")


# Initialize FastAPI app
app = FastAPI(
    title=Config.AGENT_DISPLAY_NAME,
    description="Provides route recommendations, traffic updates, and travel mode suggestions",
    version="2.0.0",
    lifespan=lifespan
)


@app.post(f"/{Config.AGENT_NAME}", response_model=AgentResponse)
async def agent_endpoint(request: AgentRequest):
    """
    Main agent endpoint as specified in the format guide.
    
    Accepts POST requests with messages in the standard format.
    Returns responses in the standard format.
    
    Args:
        request: AgentRequest with messages list
        
    Returns:
        AgentResponse with agent_name, status, data, and error_message
    """
    try:
        # Validate request
        if not request.messages:
            return AgentResponse(
                agent_name=Config.AGENT_NAME,
                status=Status.ERROR,
                data=None,
                error_message="No messages provided in request"
            )
        
        # Get the last user message
        last_message = None
        for msg in reversed(request.messages):
            if msg.role.value == "user":
                last_message = msg.content
                break
        
        if not last_message:
            return AgentResponse(
                agent_name=Config.AGENT_NAME,
                status=Status.ERROR,
                data=None,
                error_message="No user message found in request"
            )
        
        logger.info(f"Processing query: {last_message[:100]}...")
        
        # Process query with timeout
        try:
            result = await asyncio.wait_for(
                asyncio.to_thread(agent_logic.process_query, last_message),
                timeout=Config.REQUEST_TIMEOUT
            )
            
            # Return success response
            return AgentResponse(
                agent_name=Config.AGENT_NAME,
                status=Status.SUCCESS,
                data={"message": result},
                error_message=None
            )
            
        except asyncio.TimeoutError:
            logger.error(f"Request timeout after {Config.REQUEST_TIMEOUT} seconds")
            return AgentResponse(
                agent_name=Config.AGENT_NAME,
                status=Status.ERROR,
                data=None,
                error_message=f"Request timeout after {Config.REQUEST_TIMEOUT} seconds"
            )
    
    except Exception as e:
        # Never crash - always return error response as per format guide
        logger.error(f"Error processing request: {str(e)}", exc_info=True)
        return AgentResponse(
            agent_name=Config.AGENT_NAME,
            status=Status.ERROR,
            data=None,
            error_message=f"Internal error: {str(e)}"
        )


@app.get(f"/{Config.AGENT_NAME}/health", response_model=HealthResponse)
async def health_check():
    """
    Health check endpoint as specified in the format guide.
    
    Returns simple status to verify agent is alive and ready.
    Must be fast, simple, and reliable.
    
    Returns:
        HealthResponse with status, agent_name, and ready flag
    """
    return HealthResponse(
        status="ok",
        agent_name=Config.AGENT_NAME,
        ready=True
    )


@app.get("/")
async def root():
    """Root endpoint with agent information."""
    return {
        "agent": Config.AGENT_DISPLAY_NAME,
        "name": Config.AGENT_NAME,
        "version": "2.0.0",
        "status": "operational",
        "endpoints": {
            "agent": f"/{Config.AGENT_NAME}",
            "health": f"/{Config.AGENT_NAME}/health"
        },
        "intents": Config.INTENTS,
        "description": "Provides route recommendations, traffic updates, and travel mode suggestions"
    }


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """
    Global exception handler to prevent crashes.
    Always returns JSON, never HTML errors.
    """
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    return JSONResponse(
        status_code=500,
        content={
            "agent_name": Config.AGENT_NAME,
            "status": "error",
            "data": None,
            "error_message": f"Unexpected error: {str(exc)}"
        }
    )


if __name__ == "__main__":
    logger.info(f"Starting {Config.AGENT_DISPLAY_NAME} on {Config.API_HOST}:{Config.API_PORT}")
    uvicorn.run(
        "main:app",
        host=Config.API_HOST,
        port=Config.API_PORT,
        reload=False,  # Disable reload for production
        log_level="info"
    )
