#visualization of the results 

import pandas as pd
import matplotlib.pyplot as plt
import pickle 

#load data
data  = pd.read_csv('../data/data.csv')
X = data[['hours']]
y = data[['marks']]

#load model
with open('../model/model.pkl','rb') as f:
    model = pickle.load(f)
    
#predicitons
y_pred = model.predict(X)

#plot
plt.scatter(X,y)
plt.plot(X, y_pred)

plt.xlabel("hours studied")
plt.ylabel("Marks")

plt.title("Linear regression Model")
plt.show()
