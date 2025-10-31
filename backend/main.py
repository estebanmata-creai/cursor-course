from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import uvicorn

# Import the new clean architecture router
from src.products.interfaces.http.router import router as products_router
from src.products.infrastructure.database import init_database, close_database


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager for startup and shutdown events"""
    # Startup
    print("🔧 Initializing database...")
    await init_database()
    print("✅ Database initialized")
    yield
    # Shutdown
    print("🔄 Closing database connections...")
    await close_database()
    print("✅ Database connections closed")


app = FastAPI(
    title="E-commerce Clean Architecture API",
    description="E-commerce API with Clean Architecture implementation",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware - more restrictive for production
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000", "http://localhost:5173"],  # Frontend URLs
    allow_credentials=True,
    allow_methods=["GET", "POST", "PUT", "DELETE"],
    allow_headers=["*"],
)

# Include routers
app.include_router(products_router)

@app.get("/", tags=["General"])
async def root():
    """Root endpoint - API information"""
    return {
        "message": "E-commerce Clean Architecture API",
        "version": "1.0.0",
        "architecture": "Clean Architecture (Hexagonal)",
        "status": "running"
    }

@app.get("/health", tags=["General"])
async def health_check():
    """Health check endpoint"""
    return {
        "status": "healthy",
        "architecture": "clean",
        "message": "API is running with Clean Architecture"
    }

if __name__ == "__main__":
    print("🚀 Starting E-commerce Clean Architecture API...")
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )


