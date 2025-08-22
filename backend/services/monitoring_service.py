import random
from typing import Dict, Any, List
from datetime import datetime, timedelta

class MonitoringService:
    def __init__(self):
        pass
    
    async def get_deployment_metrics(self, deployment_id: str) -> Dict[str, Any]:
        """Get real-time metrics for a deployment"""
        # Mock metrics data
        return {
            "deployment_id": deployment_id,
            "requests_per_minute": round(random.uniform(10, 100), 2),
            "average_latency_ms": round(random.uniform(50, 500), 2),
            "error_rate": round(random.uniform(0, 5), 2),
            "gpu_utilization": round(random.uniform(20, 95), 2),
            "active_replicas": random.randint(0, 5),
            "timestamp": datetime.utcnow()
        }
    
    async def get_metrics_history(self, deployment_id: str, start_time: datetime, end_time: datetime) -> List[Dict[str, Any]]:
        """Get historical metrics"""
        history = []
        current_time = start_time
        
        while current_time < end_time:
            history.append({
                "timestamp": current_time.isoformat(),
                "requests_per_minute": round(random.uniform(5, 80), 2),
                "average_latency_ms": round(random.uniform(40, 300), 2),
                "error_rate": round(random.uniform(0, 3), 2),
                "gpu_utilization": round(random.uniform(15, 90), 2),
                "active_replicas": random.randint(0, 3)
            })
            current_time += timedelta(minutes=15)
        
        return history
    
    async def get_platform_overview(self) -> Dict[str, Any]:
        """Get platform-wide overview"""
        return {
            "total_deployments": random.randint(15, 50),
            "active_deployments": random.randint(5, 25),
            "total_models": random.randint(20, 60),
            "total_requests_today": random.randint(1000, 10000),
            "average_response_time_ms": round(random.uniform(100, 300), 2),
            "gpu_clusters": {
                "total_gpus": random.randint(50, 200),
                "active_gpus": random.randint(20, 100),
                "gpu_utilization": round(random.uniform(40, 85), 2)
            },
            "cost_today": round(random.uniform(100, 500), 2),
            "cost_this_month": round(random.uniform(3000, 15000), 2)
        }
    
    async def get_gpu_utilization(self) -> Dict[str, Any]:
        """Get cluster-wide GPU utilization"""
        gpu_types = ["nvidia-a100", "nvidia-v100", "nvidia-t4", "nvidia-a10g"]
        
        return {
            gpu_type: {
                "total_gpus": random.randint(10, 50),
                "active_gpus": random.randint(5, 30),
                "average_utilization": round(random.uniform(30, 90), 2),
                "memory_utilization": round(random.uniform(40, 85), 2)
            }
            for gpu_type in gpu_types
        }
    
    async def get_cost_analysis(self) -> Dict[str, Any]:
        """Get cost analysis and optimization suggestions"""
        return {
            "current_month": {
                "total_cost": round(random.uniform(5000, 20000), 2),
                "compute_cost": round(random.uniform(4000, 16000), 2),
                "storage_cost": round(random.uniform(500, 2000), 2),
                "network_cost": round(random.uniform(200, 1000), 2)
            },
            "optimization_suggestions": [
                {
                    "type": "idle_deployments",
                    "description": "3 deployments have been idle for >24h",
                    "potential_savings": "$150/day"
                },
                {
                    "type": "oversized_instances",
                    "description": "2 deployments using A100s with <30% utilization",
                    "potential_savings": "$300/day"
                },
                {
                    "type": "scale_to_zero",
                    "description": "Enable scale-to-zero for development deployments",
                    "potential_savings": "$200/day"
                }
            ],
            "cost_breakdown_by_deployment": [
                {
                    "deployment_id": "dep-123",
                    "name": "llama-7b-chat",
                    "daily_cost": round(random.uniform(50, 200), 2),
                    "gpu_hours": round(random.uniform(10, 24), 1)
                }
                for _ in range(5)
            ]
        }
    
    async def get_active_alerts(self) -> List[Dict[str, Any]]:
        """Get active alerts"""
        return [
            {
                "id": "alert-1",
                "type": "high_latency",
                "severity": "warning",
                "message": "Deployment 'bert-sentiment' has high latency (>2s)",
                "timestamp": datetime.utcnow().isoformat(),
                "deployment_id": "dep-456"
            },
            {
                "id": "alert-2",
                "type": "gpu_utilization",
                "severity": "info",
                "message": "GPU cluster utilization is high (>85%)",
                "timestamp": (datetime.utcnow() - timedelta(minutes=15)).isoformat()
            }
        ]
