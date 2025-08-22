# Inferless-style Makefile

.PHONY: build push helm-install helm-uninstall k8s-install k8s-uninstall knative-install keda-install run-local

build:
	@echo "Building backend Docker image..."
	docker build -t inferless-backend ./backend

push:
	@echo "Pushing backend Docker image..."
	docker push inferless-backend

helm-install:
	@echo "Installing Helm chart..."
	helm install inferless ./helm

helm-uninstall:
	@echo "Uninstalling Helm chart..."
	helm uninstall inferless

k8s-install:
	@echo "Installing Kubernetes manifests..."
	kubectl apply -f k8s/
	kubectl apply -f k8s/knative/
	kubectl apply -f k8s/keda/

k8s-uninstall:
	@echo "Uninstalling Kubernetes manifests..."
	kubectl delete -f k8s/keda/ --ignore-not-found
	kubectl delete -f k8s/knative/ --ignore-not-found
	kubectl delete -f k8s/ --ignore-not-found

knative-install:
	@echo "Installing Knative Serving..."
	kubectl apply -f https://github.com/knative/serving/releases/download/knative-v1.11.0/serving-crds.yaml
	kubectl apply -f https://github.com/knative/serving/releases/download/knative-v1.11.0/serving-core.yaml

keda-install:
	@echo "Installing KEDA..."
	kubectl apply -f https://github.com/kedacore/keda/releases/download/v2.11.0/keda-2.11.0.yaml

run-local:
	@echo "Running FastAPI backend locally..."
	cd backend && uvicorn main:app --reload
