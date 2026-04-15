from pydantic import BaseModel
from typing import List

class TrainRequest(BaseModel):
    x:List[float]
    y:List[float]

class PredictRequest(BaseModel):
    x:List[float]