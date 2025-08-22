from fastapi import APIRouter, HTTPException, BackgroundTasks
from typing import List
import uuid
from datetime import datetime

from models.schemas import ModelCreate, ModelResponse, ModelFramework
from services.model_service import ModelService

router = APIRouter()
model_service = ModelService()

@router.post("/", response_model=ModelResponse)
async def register_model(model: ModelCreate, background_tasks: BackgroundTasks):
    """Register a new ML model"""
    try:
        # Validate model
        if not model.name or not model.model_path:
            raise HTTPException(status_code=400, detail="Model name and path are required")
        
        # Create model entry
        model_id = str(uuid.uuid4())
        model_data = {
            "id": model_id,
            "name": model.name,
            "framework": model.framework,
            "model_path": model.model_path,
            "requirements": model.requirements,
            "environment_variables": model.environment_variables,
            "description": model.description,
            "status": "pending",
            "created_at": datetime.utcnow(),
            "updated_at": datetime.utcnow()
        }
        
        # Process model in background
        background_tasks.add_task(model_service.process_model, model_data)
        
        return ModelResponse(**model_data)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to register model: {str(e)}")

@router.get("/", response_model=List[ModelResponse])
async def list_models():
    """List all registered models"""
    try:
        models = await model_service.list_models()
        return models
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to list models: {str(e)}")

@router.get("/{model_id}", response_model=ModelResponse)
async def get_model(model_id: str):
    """Get model details"""
    try:
        model = await model_service.get_model(model_id)
        if not model:
            raise HTTPException(status_code=404, detail="Model not found")
        return model
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to get model: {str(e)}")

@router.delete("/{model_id}")
async def delete_model(model_id: str):
    """Delete a model"""
    try:
        success = await model_service.delete_model(model_id)
        if not success:
            raise HTTPException(status_code=404, detail="Model not found")
        return {"message": "Model deleted successfully"}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Failed to delete model: {str(e)}")

@router.get("/frameworks/supported")
async def get_supported_frameworks():
    """Get list of supported ML frameworks"""
    return {
        "frameworks": [framework.value for framework in ModelFramework],
        "descriptions": {
            "pytorch": "PyTorch models with .pt/.pth files",
            "tensorflow": "TensorFlow SavedModel format",
            "huggingface": "Hugging Face transformers models",
            "onnx": "ONNX format models",
            "custom": "Custom model with inference script"
        }
    }
