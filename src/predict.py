#predicting here

import pickle 
with open('../model/model.pkl', 'rb') as f:
    model = pickle.load(f)
    
#use input
x = float(input("Enter hours studied:"))

prediction = model.predict([[x]])

print(f"Precicted marks:{prediction[0]}")
