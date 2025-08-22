from pydantic import BaseModel, Field
from typing import Optional, Dict, List, Any
from datetime import datetime
from enum import Enum

class ModelFramework(str, Enum):
    PYTORCH = "pytorch"
    TENSORFLOW = "tensorflow"
    HUGGINGFACE = "huggingface"
    ONNX = "onnx"
    CUSTOM = "custom"

class DeploymentStatus(str, Enum):
    PENDING = "pending"
    BUILDING = "building"
    DEPLOYING = "deploying"
    RUNNING = "running"
    FAILED = "failed"
    STOPPED = "stopped"

class GPUType(str, Enum):
    T4 = "nvidia-tesla-t4"
    V100 = "nvidia-tesla-v100"
    A100 = "nvidia-a100"
    A10G = "nvidia-a10g"
    RTX4090 = "nvidia-rtx-4090"

# Model Registration
class ModelCreate(BaseModel):
    name: str = Field(..., description="Model name")
    framework: ModelFramework = Field(..., description="ML framework")
    model_path: str = Field(..., description="Path to model files")
    requirements: Optional[List[str]] = Field(default=[], description="Python dependencies")
    environment_variables: Optional[Dict[str, str]] = Field(default={})
    description: Optional[str] = None

class ModelResponse(BaseModel):
    id: str
    name: str
    framework: ModelFramework
    status: str
    created_at: datetime
    updated_at: datetime

# Deployment
class DeploymentCreate(BaseModel):
    model_id: str = Field(..., description="Model ID to deploy")
    name: str = Field(..., description="Deployment name")
    gpu_type: GPUType = Field(..., description="GPU type required")
    min_replicas: int = Field(default=0, description="Minimum replicas (0 for scale-to-zero)")
    max_replicas: int = Field(default=10, description="Maximum replicas")
    memory_limit: str = Field(default="8Gi", description="Memory limit")
    cpu_limit: str = Field(default="4", description="CPU limit")
    timeout: int = Field(default=300, description="Request timeout in seconds")

class DeploymentResponse(BaseModel):
    id: str
    name: str
    model_id: str
    status: DeploymentStatus
    endpoint_url: Optional[str]
    gpu_type: GPUType
    replicas: int
    created_at: datetime
    updated_at: datetime

# Inference
class InferenceRequest(BaseModel):
    inputs: Dict[str, Any] = Field(..., description="Input data for inference")
    parameters: Optional[Dict[str, Any]] = Field(default={}, description="Inference parameters")

class InferenceResponse(BaseModel):
    outputs: Dict[str, Any]
    latency_ms: float
    model_version: str
    request_id: str

# Monitoring
class MetricsResponse(BaseModel):
    deployment_id: str
    requests_per_minute: float
    average_latency_ms: float
    error_rate: float
    gpu_utilization: float
    active_replicas: int
    timestamp: datetime
