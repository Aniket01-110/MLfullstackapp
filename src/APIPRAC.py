from fastapi import FastAPI
from pydantic import BaseModel

carapp = FastAPI()

#creating a temporary memory

Cars = {}

#create a schema related to data
class Car(BaseModel):
    Name: str
    Model: str
    kms_cov: int
    

#writing APIs from here for CRUD operations
@carapp.post("Cars/{car_id}")
def create_carrs(car_id: int, car: Car):
    if car_id in Cars:
        return{"error: Car already created"}
    
    Cars[car_id] = car
    
    
#read all the data
@carapp.get("/Cars")
def getcarss():
    return Cars


@carapp.get("Cars/{car_id}")
def get_carsss(car_id: int):
    if car_id not in Cars:
        return{"error: car not found"}
    return Cars[car_id]


#update the car
@carapp.put("Cars/{car_id}")
def update_carss(car_id : int, car:Car):
    if car_id not in Cars:
        return{"error: Car not found"}
    
    Cars[car_id] = car


#delete  the car
@carapp.delete("Cars/{car_id}")
def delete_cars(car_id:int, car:Car):
    if car_id not in Cars:
        return {"ERROR: Car with this id doesnt exists"}
    
    del Cars[car_id]
    return{"Car deleted successfully"}



    
    
    
    