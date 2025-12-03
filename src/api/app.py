"""
FastAPI application setup
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from src.core.config import settings
from src.api.routes import chatbot, invoices, contracts, businesses

def create_app() -> FastAPI:
    """Create and configure FastAPI application"""

    app = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        description="AI-Powered Business Automation Platform",
        docs_url="/docs",
        redoc_url="/redoc"
    )

    # CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Configure appropriately for production
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Include routers
    app.include_router(businesses.router, prefix="/api/v1/businesses", tags=["Businesses"])
    app.include_router(chatbot.router, prefix="/api/v1/chatbot", tags=["Gypsie Chatbot"])
    app.include_router(invoices.router, prefix="/api/v1/invoices", tags=["Invoice Automation"])
    app.include_router(contracts.router, prefix="/api/v1/contracts", tags=["Contract Negotiation"])

    @app.get("/")
    async def root():
        """Root endpoint"""
        return {
            "name": settings.APP_NAME,
            "version": settings.APP_VERSION,
            "status": "operational",
            "docs": "/docs"
        }

    @app.get("/health")
    async def health_check():
        """Health check endpoint"""
        return {"status": "healthy"}

    return app
