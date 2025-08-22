# 🚀 Inferless Platform - Deploy ML Models in Minutes

A complete **Serverless GPU Inference Platform** inspired by Inferless, enabling companies to run custom models built on open-source frameworks quickly and affordably. No need to set up, manage, or scale GPU clusters. Deploy models instantly without worrying about provisioning or maintenance.

## ✨ Features

- **🔥 Serverless GPU Inference** - Scale to zero when idle, pay only for usage
- **⚡ Fast Model Deployment** - Deploy models in minutes, not hours
- **🎯 Multi-Framework Support** - PyTorch, TensorFlow, Hugging Face, ONNX
- **📊 Real-time Monitoring** - GPU utilization, latency, cost tracking
- **🔄 Auto-scaling** - KEDA-powered scaling based on queue and metrics
- **💰 Cost Optimization** - Intelligent scaling and resource management
- **🌐 Production Ready** - Kubernetes, Helm, monitoring included

## 🏗️ Architecture

```
Client → API Gateway → Orchestrator → GPU Pods (Knative) → Storage & Infrastructure
                                         ↕
                                    Auto-scaler (KEDA)
                                         ↕
                                   Monitoring (Prometheus)
```

## 🚀 Quick Start

### Prerequisites
- Docker & Docker Compose
- Node.js 18+ (for React UI)
- Python 3.11+ (for backend)
- Kubernetes cluster (optional, for production)

### Local Development

1. **Clone and Setup**
```bash
git clone <your-repo>
cd Aryaxai
```

2. **Start Backend API**
```bash
cd backend
pip install -r requirements.txt
uvicorn main:app --reload
# API available at http://localhost:8000
```

3. **Start React Admin UI**
```bash
cd react-admin-ui
npm install
npm start
# UI available at http://localhost:3000
```

4. **Using Make Commands**
```bash
# Build and run locally
make run-local

# Build Docker images
make build

# Deploy to Kubernetes
make k8s-install
```

## 🎯 Core Components

### **Backend API** (`/backend`)
- **FastAPI** control plane with async endpoints
- **Model Registration** - Support for multiple ML frameworks
- **Deployment Management** - Create, scale, monitor deployments
- **Inference Engine** - High-performance inference with batching
- **Monitoring & Metrics** - Real-time performance tracking

### **React Admin UI** (`/react-admin-ui`)
- **Model Registration** - Easy model upload and configuration
- **Deployment Dashboard** - Visual deployment management
- **Inference Testing** - Real-time inference testing
- **Monitoring** - GPU utilization, costs, performance metrics

### **Kubernetes Infrastructure** (`/k8s`)
- **Knative Serving** - Serverless container management
- **KEDA Autoscaling** - Event-driven autoscaling
- **Prometheus Monitoring** - Metrics collection
- **Redis Queue** - Request queue management

### **Runtime Adapters** (`/runtime_adapters`)
- **vLLM Adapter** - High-performance LLM inference
- **TGI Adapter** - Text Generation Inference
- **Custom Adapters** - Support for any ML framework

## 📋 API Endpoints

### Models
- `POST /api/v1/models` - Register new model
- `GET /api/v1/models` - List all models
- `GET /api/v1/models/{id}` - Get model details
- `DELETE /api/v1/models/{id}` - Delete model

### Deployments
- `POST /api/v1/deployments` - Create deployment
- `GET /api/v1/deployments` - List deployments
- `POST /api/v1/deployments/{id}/scale` - Scale deployment
- `POST /api/v1/deployments/{id}/stop` - Stop deployment

### Inference
- `POST /api/v1/inference/{deployment_id}` - Run inference
- `POST /api/v1/inference/{deployment_id}/batch` - Batch inference
- `GET /api/v1/inference/{deployment_id}/status` - Get status

### Monitoring
- `GET /api/v1/monitoring/deployments/{id}/metrics` - Get metrics
- `GET /api/v1/monitoring/overview` - Platform overview
- `GET /api/v1/monitoring/gpu-utilization` - GPU utilization

## 🛠️ Deployment Options

### 1. **Local Development**
```bash
# Backend
cd backend && uvicorn main:app --reload

# Frontend
cd react-admin-ui && npm start
```

### 2. **Docker Compose**
```bash
docker-compose up -d
```

### 3. **Kubernetes + Helm**
```bash
# Install dependencies
make knative-install
make keda-install

# Deploy platform
make helm-install
```

### 4. **Production Kubernetes**
```bash
# Full production setup
make k8s-install
```

## 🔧 Configuration

### Environment Variables
```bash
# Backend (.env)
DATABASE_URL=sqlite:///./inferless.db
REDIS_URL=redis://localhost:6379
KUBERNETES_NAMESPACE=inferless
MODEL_STORAGE_PATH=/data/models
CONTAINER_REGISTRY=gcr.io/inferless
```

### GPU Types Supported
- NVIDIA Tesla T4
- NVIDIA Tesla V100  
- NVIDIA A100
- NVIDIA A10G
- NVIDIA RTX 4090

## 📊 Monitoring & Observability

- **Prometheus** - Metrics collection
- **Grafana** - Visualization dashboards
- **Real-time metrics** - GPU utilization, latency, throughput
- **Cost tracking** - Per-deployment cost analysis
- **Alerts** - Automated alerting for issues

## 🔄 Auto-scaling

**KEDA Triggers:**
- Redis queue length (scale on pending requests)
- GPU utilization metrics (scale on resource usage)  
- Custom metrics via Prometheus
- HTTP request rate

**Scale-to-Zero:**
- Pods automatically scale to 0 when idle
- Cold start optimization for fast startup
- Cost savings during low-usage periods

## 💰 Cost Optimization

- **Intelligent Scaling** - Scale based on actual demand
- **GPU Sharing** - Multiple models per GPU when possible
- **Spot Instances** - Use cheaper spot/preemptible instances
- **Usage Analytics** - Detailed cost breakdown and optimization suggestions

## 🔐 Security

- **Network Policies** - Restrict pod-to-pod communication
- **RBAC** - Role-based access control
- **Secrets Management** - Kubernetes secrets for sensitive data
- **Container Security** - Non-root containers, security contexts

## 📝 Examples

### Register a Model
```python
import requests

response = requests.post("http://localhost:8000/api/v1/models", json={
    "name": "llama-7b-chat",
    "framework": "huggingface",
    "model_path": "meta-llama/Llama-2-7b-chat-hf",
    "requirements": ["transformers", "torch"]
})
```

### Create Deployment
```python
response = requests.post("http://localhost:8000/api/v1/deployments", json={
    "name": "chat-production",
    "model_id": "model-123",
    "gpu_type": "nvidia-a100",
    "min_replicas": 0,
    "max_replicas": 10
})
```

### Run Inference
```python
response = requests.post("http://localhost:8000/api/v1/inference/deploy-456", json={
    "inputs": {"prompt": "What is the capital of France?"},
    "parameters": {"max_tokens": 100}
})
```

## 🤝 Contributing

1. Fork the repository
2. Create feature branch (`git checkout -b feature/amazing-feature`)
3. Commit changes (`git commit -m 'Add amazing feature'`)
4. Push to branch (`git push origin feature/amazing-feature`)
5. Open Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

- **Documentation**: See `/docs` folder
- **Issues**: GitHub Issues
- **Discord**: [Join our community]
- **Email**: support@inferless.com

---

**Built with ❤️ for the ML community**

Deploy your models in minutes, not hours. Focus on building great AI, not managing infrastructure.
