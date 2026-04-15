from fastapi import APIRouter, HTTPException
from api.schemas.request_models import PredictRequest
from src.predict import prediction 



router = APIRouter()

@router.post("/predict")
def predict(data: PredictRequest):
    try:
        predictions = prediction(data.x)
        return {"predictions": predictions}
    except:
        raise HTTPException(status_code=400, detail = "Model not trained")