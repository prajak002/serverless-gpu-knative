from fastapi import APIRouter, HTTPException, BackgroundTasks
from typing import List
import uuid
from datetime import datetime

from models.schemas import DeploymentCreate, DeploymentResponse, DeploymentStatus
from services.deployment_service import DeploymentService

router = APIRouter()
deployment_service = DeploymentService()

@router.post("/", response_model=DeploymentResponse)
async def create_deployment(deployment: DeploymentCreate, background_tasks: BackgroundTasks):
    """Create a new model deployment"""
    try:
        # Validate deployment request
        if deployment.min_replicas < 0 or deployment.max_replicas < deployment.min_replicas:
            raise HTTPException(status_code=400, detail="Invalid replica configuration")
        
        deployment_id = str(uuid.uuid4())
        deployment_data = {
            "id": deployment_id,
            "name": deployment.name,
            "model_id": deployment.model_id,
            "status": DeploymentStatus.PENDING,
            "endpoint_url": None,
            "gpu_type": deployment.gpu_type,
            "min_replicas": deployment.min_replicas,
            "max_replicas": deployment.max_replicas,
            "memory_limit": deployment.memory_limit,
            "cpu_limit": deployment.cpu_limit,
            "timeout": deployment.timeout,
            "replicas": 0,
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
        
        # Deploy in background
        background_tasks.add_task(deployment_service.deploy_model, deployment_data)
        
        return DeploymentResponse(**deployment_data)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to create deployment: {str(e)}")

@router.get("/", response_model=List[DeploymentResponse])
async def list_deployments():
    """List all deployments"""
    try:
        deployments = await deployment_service.list_deployments()
        return deployments
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list deployments: {str(e)}")

@router.get("/{deployment_id}", response_model=DeploymentResponse)
async def get_deployment(deployment_id: str):
    """Get deployment details"""
    try:
        deployment = await deployment_service.get_deployment(deployment_id)
        if not deployment:
            raise HTTPException(status_code=404, detail="Deployment not found")
        return deployment
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get deployment: {str(e)}")

@router.post("/{deployment_id}/scale")
async def scale_deployment(deployment_id: str, replicas: int):
    """Scale deployment replicas"""
    try:
        if replicas < 0:
            raise HTTPException(status_code=400, detail="Replicas must be non-negative")
        
        success = await deployment_service.scale_deployment(deployment_id, replicas)
        if not success:
            raise HTTPException(status_code=404, detail="Deployment not found")
        
        return {"message": f"Deployment scaled to {replicas} replicas"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to scale deployment: {str(e)}")

@router.post("/{deployment_id}/stop")
async def stop_deployment(deployment_id: str):
    """Stop a deployment"""
    try:
        success = await deployment_service.stop_deployment(deployment_id)
        if not success:
            raise HTTPException(status_code=404, detail="Deployment not found")
        
        return {"message": "Deployment stopped successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to stop deployment: {str(e)}")

@router.delete("/{deployment_id}")
async def delete_deployment(deployment_id: str):
    """Delete a deployment"""
    try:
        success = await deployment_service.delete_deployment(deployment_id)
        if not success:
            raise HTTPException(status_code=404, detail="Deployment not found")
        
        return {"message": "Deployment deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to delete deployment: {str(e)}")
