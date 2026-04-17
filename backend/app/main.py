"""
QuantCloud SaaS - Main Application Entry Point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.core.config import settings
from app.api import auth, users, market, strategies, backtest, trading
from app.core.database import init_db

# Create FastAPI application
app = FastAPI(
    title="QuantCloud SaaS API",
    description="量化交易 SaaS 平台 API - 对标 Ptrade",
    version="1.0.0",
    docs_url="/docs",
    redoc_url="/redoc"
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["认证"])
app.include_router(users.router, prefix="/api/users", tags=["用户"])
app.include_router(market.router, prefix="/api/market", tags=["行情"])
app.include_router(strategies.router, prefix="/api/strategies", tags=["策略"])
app.include_router(backtest.router, prefix="/api/backtest", tags=["回测"])
app.include_router(trading.router, prefix="/api/trading", tags=["交易"])

@app.on_event("startup")
async def startup_event():
    """Initialize database on startup"""
    await init_db()

@app.get("/")
async def root():
    """Root endpoint"""
    return {
        "name": "QuantCloud SaaS",
        "version": "1.0.0",
        "description": "量化交易 SaaS 平台 API",
        "docs": "/docs"
    }

@app.get("/health")
async def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}

@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    """Global exception handler"""
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error", "message": str(exc)}
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
