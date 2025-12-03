"""
Gyposiitory - AI-Powered Business Automation Platform
Main application entry point
"""

import uvicorn
from src.api.app import create_app
from src.core.config import settings
from src.core.logging import setup_logging

def main():
    """Main application entry point"""
    # Setup logging
    setup_logging()

    # Create FastAPI application
    app = create_app()

    # Run the server
    uvicorn.run(
        app,
        host=settings.API_HOST,
        port=settings.API_PORT,
        reload=settings.DEBUG,
        log_level=settings.LOG_LEVEL.lower()
    )

if __name__ == "__main__":
    main()
