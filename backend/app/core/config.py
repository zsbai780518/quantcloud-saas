"""
Application Configuration
"""
from pydantic_settings import BaseSettings
from typing import List
import os

class Settings(BaseSettings):
    # Application
    APP_NAME: str = "QuantCloud SaaS"
    DEBUG: bool = True
    API_V1_PREFIX: str = "/api"
    
    # Database
    DATABASE_URL: str = os.getenv("DATABASE_URL", "postgresql://quantcloud:quantcloud123@localhost:5432/quantcloud")
    
    # Redis
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379")
    
    # InfluxDB
    INFLUXDB_URL: str = os.getenv("INFLUXDB_URL", "http://localhost:8086")
    INFLUXDB_TOKEN: str = os.getenv("INFLUXDB_TOKEN", "quantcloud123")
    INFLUXDB_ORG: str = "quantcloud"
    INFLUXDB_BUCKET: str = "market_data"
    
    # Security
    SECRET_KEY: str = os.getenv("SECRET_KEY", "your-secret-key-change-in-production")
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    
    # CORS
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://localhost:5173", "*"]
    
    # Trading
    DEFAULT_INITIAL_CAPITAL: float = 1000000.0  # 默认初始资金 100 万
    COMMISSION_RATE: float = 0.0003  # 手续费率万分之三
    STAMP_TAX_RATE: float = 0.001  # 印花税千分之一（卖出收取）
    
    class Config:
        env_file = ".env"
        case_sensitive = True

settings = Settings()
