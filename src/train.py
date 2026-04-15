#train.py
import pandas as pd
from sklearn.linear_model import LinearRegression

import pickle

#load data
data = pd.read_csv('../data/data.csv')
data.columns = data.columns.str.strip().str.lower()
print(data.columns)



X = data[['hours']] #model needs 2D data thats why [['hours']] and not ['hours']
y = data['marks']

#train model 
model = LinearRegression()
model.fit(X,y)

#save model
with open('../model/model.pkl','wb') as f:
    pickle.dump(model,f)
print("Model trained and saved")


