#creating api for ML lab
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
import pickle






app = FastAPI()

class TrainRequest(BaseModel):
    x: List[float]
    y: List[float]
    
@app.post("/train")
def train_model(data: TrainRequest):
    x = data.x
    y = data.y
    
    
    
    #checking validation of the requested data for training
    if len(x) != len(y):
        raise HTTPException(status_code=400, detail="X and Y must have same length")
    
    if len(x)<2:
        raise HTTPException(status_code=400, detail ="Input must be atleast 2 data points")
    
    if len(x) == 0 :
        raise HTTPException(status_code=400, detail = "Empty input")
    
    
    
    #Convert  to numpy, we use numpy beacause it works faster than the python list, secondly training ML models require 2D array data for X  therefore we convert the data into numpy 
    #reshape here does is, earlier raw data without reshape would be flat e.g [1,3,4,5] and for numpy array it would be like this(4,) no definite rows/columns,  after reshape(-1,1), data would be in horizontal format with proper rows and columns, its shape becomes(4,1) meaning 4 number of samples(rows) and 1 number of features (columns) 
    
    X = np.array(x).reshape(-1,1)
    Y = np.array(y)
    
    #train model
    model = LinearRegression()
    model.fit(X,Y)
    
    #predictions
    y_pred = model.predict(X)
    
    #metrics
    mse = mean_squared_error(Y, y_pred)
    rmse = np.sqrt(mse)
    r2 = r2_score(Y,y_pred)
    mae = mean_absolute_error(Y, y_pred)
   
   
    with open("model.pkl", "wb") as f:
        pickle.dump(model, f)
    return{
        "slope": float(model.coef_[0]), #coef_ is for slope in LinearRegression
        "intercept": float(model.intercept_),
        "mse": mse,
        "rmse": rmse,
        "r2_score": r2,
        "mae" : mae
    }
    
class PredictRequest(BaseModel):
    x:List[float]
      
@app.post("/predict")
def predict(data: PredictRequest):
    import pickle
    
    try:
        with open("model.pkl", "rb") as f:
            model = pickle.load(f)
    except:
        raise HTTPException(status_code=400, detail="Model not trained")
    
    y = model.predict([[data.x]])
    return {"prediction": float(y[0])}
    
    
