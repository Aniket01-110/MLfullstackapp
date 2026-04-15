from fastapi import APIRouter
from api.schemas.request_models import TrainRequest
from src.train import train_model

router = APIRouter()

@router.post("/train")
def train(data:TrainRequest):
    model = train_model(data.x, data.y)
    
    return{
        "slope": float(model.coef_[0]), "intercept":float(model.intercept_)
    }