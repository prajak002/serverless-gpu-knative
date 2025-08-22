from fastapi import APIRouter, HTTPException, Request
from typing import Dict, Any
import uuid
import time
import asyncio

from models.schemas import InferenceRequest, InferenceResponse
from services.inference_service import InferenceService

router = APIRouter()
inference_service = InferenceService()

@router.post("/{deployment_id}", response_model=InferenceResponse)
async def run_inference(deployment_id: str, request: InferenceRequest):
    """Run inference on a deployed model"""
    try:
        start_time = time.time()
        request_id = str(uuid.uuid4())
        
        # Validate deployment exists and is running
        deployment = await inference_service.get_deployment_status(deployment_id)
        if not deployment:
            raise HTTPException(status_code=404, detail="Deployment not found")
        
        if deployment["status"] != "running":
            raise HTTPException(status_code=503, detail=f"Deployment is {deployment['status']}")
        
        # Run inference
        outputs = await inference_service.run_inference(
            deployment_id=deployment_id,
            inputs=request.inputs,
            parameters=request.parameters
        )
        
        latency_ms = (time.time() - start_time) * 1000
        
        return InferenceResponse(
            outputs=outputs,
            latency_ms=latency_ms,
            model_version="1.0",
            request_id=request_id
        )
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Inference failed: {str(e)}")

@router.post("/{deployment_id}/batch", response_model=list[InferenceResponse])
async def run_batch_inference(deployment_id: str, requests: list[InferenceRequest]):
    """Run batch inference on multiple inputs"""
    try:
        if len(requests) > 100:  # Limit batch size
            raise HTTPException(status_code=400, detail="Batch size limited to 100 requests")
        
        # Validate deployment
        deployment = await inference_service.get_deployment_status(deployment_id)
        if not deployment:
            raise HTTPException(status_code=404, detail="Deployment not found")
        
        if deployment["status"] != "running":
            raise HTTPException(status_code=503, detail=f"Deployment is {deployment['status']}")
        
        # Run batch inference
        results = []
        for req in requests:
            start_time = time.time()
            request_id = str(uuid.uuid4())
            
            outputs = await inference_service.run_inference(
                deployment_id=deployment_id,
                inputs=req.inputs,
                parameters=req.parameters
            )
            
            latency_ms = (time.time() - start_time) * 1000
            
            results.append(InferenceResponse(
                outputs=outputs,
                latency_ms=latency_ms,
                model_version="1.0",
                request_id=request_id
            ))
        
        return results
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Batch inference failed: {str(e)}")

@router.get("/{deployment_id}/status")
async def get_inference_status(deployment_id: str):
    """Get inference endpoint status"""
    try:
        status = await inference_service.get_deployment_status(deployment_id)
        if not status:
            raise HTTPException(status_code=404, detail="Deployment not found")
        
        return {
            "deployment_id": deployment_id,
            "status": status["status"],
            "replicas": status.get("replicas", 0),
            "endpoint_url": status.get("endpoint_url"),
            "last_request": status.get("last_request"),
            "health": "healthy" if status["status"] == "running" else "unhealthy"
        }
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get status: {str(e)}")

@router.get("/{deployment_id}/logs")
async def get_inference_logs(deployment_id: str, lines: int = 100):
    """Get recent inference logs"""
    try:
        logs = await inference_service.get_logs(deployment_id, lines)
        return {"logs": logs}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get logs: {str(e)}")
