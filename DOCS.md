# 🚀 Inferless Platform - Quick Reference

## **What It Does**
Serverless GPU inference platform that lets you deploy ML models in minutes, not hours. Pay only for what you use, scale to zero when idle.

## **Core Functionality**

### 📱 **React Admin UI**
- **Model Registration** - Upload & configure ML models (PyTorch, HuggingFace, etc.)
- **One-Click Deploy** - Deploy models to serverless GPU clusters
- **Live Testing** - Test inference with real prompts/inputs
- **Monitoring** - View GPU usage, costs, performance metrics

### 🔧 **FastAPI Backend** 
- **REST API** - Model management, deployments, inference endpoints
- **Multi-Framework** - Supports PyTorch, TensorFlow, HuggingFace, ONNX
- **Auto-scaling** - KEDA-powered scaling based on demand
- **Monitoring** - Real-time metrics, alerting, cost tracking

### ☸️ **Kubernetes Infrastructure**
- **Knative Serving** - Serverless containers that scale to zero
- **KEDA Autoscaling** - Scale based on queue length & GPU utilization  
- **Prometheus** - Metrics collection and monitoring
- **Redis** - Request queuing and load balancing

## **Key Features**

| Feature | Description |
|---------|-------------|
| **Scale-to-Zero** | Pods automatically shut down when idle = $0 cost |
| **Multi-GPU Support** | T4, V100, A100, A10G - choose optimal GPU |
| **Queue-based Scaling** | Auto-scale based on pending inference requests |
| **Cost Optimization** | Real-time cost tracking & optimization suggestions |
| **Production Ready** | Helm charts, monitoring, security policies included |

## **Quick Start Commands**

```bash
# Start locally
make run-local

# Deploy to Kubernetes  
make k8s-install

# Build Docker images
make build

# Install dependencies
make knative-install && make keda-install
```

## **API Endpoints**

```bash
# Register model
POST /api/v1/models

# Deploy model  
POST /api/v1/deployments

# Run inference
POST /api/v1/inference/{deployment_id}

# Get metrics
GET /api/v1/monitoring/overview
```

## **Architecture Flow**

```
User → React UI → FastAPI → Kubernetes → GPU Pods → Model Inference
                      ↓
                 Monitoring & Scaling (KEDA + Prometheus)
```

## **Use Cases**
- **LLM Inference** - Chat models, text generation
- **Image Processing** - Classification, object detection  
- **Custom Models** - Any PyTorch/TensorFlow model
- **Batch Processing** - Large-scale inference jobs
- **Development** - Model testing and prototyping

## **Benefits**
- ✅ **No Infrastructure Management** - Just deploy and use
- ✅ **Cost Effective** - Pay only for GPU time used  
- ✅ **Fast Deployment** - Models live in minutes
- ✅ **Auto-scaling** - Handle traffic spikes automatically
- ✅ **Production Ready** - Monitoring, security, reliability included
