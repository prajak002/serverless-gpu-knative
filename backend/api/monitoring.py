from fastapi import APIRouter, HTTPException
from typing import List, Dict, Any
from datetime import datetime, timedelta

from models.schemas import MetricsResponse
from services.monitoring_service import MonitoringService

router = APIRouter()
monitoring_service = MonitoringService()

@router.get("/deployments/{deployment_id}/metrics", response_model=MetricsResponse)
async def get_deployment_metrics(deployment_id: str):
    """Get real-time metrics for a deployment"""
    try:
        metrics = await monitoring_service.get_deployment_metrics(deployment_id)
        if not metrics:
            raise HTTPException(status_code=404, detail="Deployment not found")
        
        return MetricsResponse(**metrics)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get metrics: {str(e)}")

@router.get("/deployments/{deployment_id}/metrics/history")
async def get_metrics_history(deployment_id: str, hours: int = 24):
    """Get historical metrics for a deployment"""
    try:
        if hours > 168:  # Limit to 1 week
            hours = 168
        
        end_time = datetime.utcnow()
        start_time = end_time - timedelta(hours=hours)
        
        history = await monitoring_service.get_metrics_history(
            deployment_id, start_time, end_time
        )
        
        return {
            "deployment_id": deployment_id,
            "time_range": {
                "start": start_time.isoformat(),
                "end": end_time.isoformat()
            },
            "metrics": history
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get metrics history: {str(e)}")

@router.get("/overview")
async def get_platform_overview():
    """Get platform-wide overview metrics"""
    try:
        overview = await monitoring_service.get_platform_overview()
        return overview
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get overview: {str(e)}")

@router.get("/gpu-utilization")
async def get_gpu_utilization():
    """Get cluster-wide GPU utilization"""
    try:
        utilization = await monitoring_service.get_gpu_utilization()
        return {
            "cluster_gpu_utilization": utilization,
            "timestamp": datetime.utcnow().isoformat()
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get GPU utilization: {str(e)}")

@router.get("/costs")
async def get_cost_analysis():
    """Get cost analysis and optimization suggestions"""
    try:
        costs = await monitoring_service.get_cost_analysis()
        return costs
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get cost analysis: {str(e)}")

@router.get("/alerts")
async def get_active_alerts():
    """Get active alerts and notifications"""
    try:
        alerts = await monitoring_service.get_active_alerts()
        return {"alerts": alerts}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get alerts: {str(e)}")
