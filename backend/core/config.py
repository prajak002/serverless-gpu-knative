from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # API Settings
    APP_NAME: str = "Inferless Platform"
    VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # Database
    DATABASE_URL: str = "sqlite:///./inferless.db"
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379"
    
    # Kubernetes
    KUBECONFIG_PATH: Optional[str] = None
    KUBERNETES_NAMESPACE: str = "inferless"
    
    # Storage
    MODEL_STORAGE_PATH: str = "/data/models"
    CONTAINER_REGISTRY: str = "gcr.io/inferless"
    
    # Monitoring
    PROMETHEUS_URL: str = "http://prometheus:9090"
    GRAFANA_URL: str = "http://grafana:3000"
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # GPU Settings
    DEFAULT_GPU_TYPE: str = "nvidia-tesla-t4"
    MAX_GPU_MEMORY: str = "24Gi"
    
    class Config:
        env_file = ".env"

settings = Settings()
