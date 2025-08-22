# Kubernetes Setup Instructions

## Prerequisites
- Kubernetes cluster with GPU nodes
- kubectl configured
- Helm 3.x installed
- NVIDIA GPU Operator (for GPU support)

## Quick Setup

### 1. Install Knative Serving
```bash
make knative-install
```

### 2. Install KEDA
```bash
make keda-install
```

### 3. Deploy Inferless Platform
```bash
make k8s-install
```

## Manual Installation

### Install Knative Serving
```bash
kubectl apply -f https://github.com/knative/serving/releases/download/knative-v1.11.0/serving-crds.yaml
kubectl apply -f https://github.com/knative/serving/releases/download/knative-v1.11.0/serving-core.yaml
```

### Install KEDA
```bash
kubectl apply -f https://github.com/kedacore/keda/releases/download/v2.11.0/keda-2.11.0.yaml
```

### Deploy Infrastructure
```bash
kubectl apply -f k8s/redis.yaml
kubectl apply -f k8s/prometheus.yaml
kubectl apply -f k8s/gpu-nodepool.yaml
kubectl apply -f k8s/network-policy.yaml
```

### Deploy Knative Services
```bash
kubectl apply -f k8s/knative/gpu-service.yaml
```

### Deploy KEDA Autoscaling
```bash
kubectl apply -f k8s/keda/scaledobject.yaml
```

## Architecture Components

- **Knative Serving**: Serverless container management
- **KEDA**: Event-driven autoscaling
- **Redis**: Queue management for inference requests
- **Prometheus**: Metrics collection and monitoring
- **GPU Nodes**: NVIDIA GPU-enabled worker nodes

## Scaling Triggers

- Redis queue length (scale on pending requests)
- GPU utilization metrics (scale on resource usage)
- Custom metrics via Prometheus

## Network Security

- Network policies restrict pod-to-pod communication
- Only necessary ports are exposed
- Secure communication between components
