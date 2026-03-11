from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field
from tensorflow.keras.models import load_model
from typing import Annotated
import pandas as pd
import pickle

try:
    with open("../models/scaler_x.pkl","rb") as f:
     scaler_x=pickle.load(f)
     
    with open("../models/training_columns.pkl","rb") as f:
     training_columns=pickle.load(f)
     
    with open("../models/scaler_y.pkl","rb") as f:
     scaler_y=pickle.load(f)
    
    model=load_model("../models/Car_Price_ANN.keras")

except Exception as e:
    raise RuntimeError(f"Model loading Failed {e}")




class Car(BaseModel):
    
    name: Annotated[str,Field(default="Maruti",description="Enter the name of Car",example="BMW")]
    year: Annotated[int,Field(lt=2026,gt=1982,default=2013,description="Enter the Year of the Car",example="2010")]
    km_driven: Annotated[int,Field(default=10000,gt=0,lt=2000000,description="Tell how much km_driven you need",example="140000")]
    seller_type: Annotated[str,Field(default="Individual", description="Type of seller", examples=["Dealer", "Individual", "Trustmark Dealer"])]
    fuel: Annotated[str, Field(default="Petrol", description="Fuel type of car", examples=["Petrol", "Diesel", "CNG", "LPG"])]
    transmission: Annotated[str, Field(default="Manual", description="Transmission type of car", examples=["Manual", "Automatic"])]
    owner: Annotated[str, Field(default="First Owner", description="Ownership history of car", examples=["First Owner", "Second Owner", "Third Owner", "Fourth & Above Owner", "Test Drive Car"])]
    mileage: Annotated[float,Field(default=20.1,gt=0,lt=30.1,description="Enter the mileage of car you need",examples=[22.2,44.4])]
    engine: Annotated[float, Field(default=1200.0, description="Engine capacity in CC", gt=0, le=4000, examples=[1200.0, 1500.0, 2000.0])]
    max_power: Annotated[float, Field(default=74.0, description="Maximum power of car in bhp", gt=0, le=700, examples=[74.0, 100.0, 150.0])]
    seats: Annotated[int, Field(default=5, description="Number of seats in car", gt=0, le=10, examples=[2, 5, 7])]
    

app=FastAPI()

@app.get('/')
def home():
    return {"message":"Api for Car Price Prediction"}

@app.get('/about')
def about():
    return{"message":"About of the Api of Car Price Prediction"}


@app.post('/predict')
def car_price_prediction(car:Car):
    
    try:
        data=car.model_dump()
        df=pd.DataFrame([data])
        df["name"] = df["name"].str.split(" ").str[0]
        df=pd.get_dummies(df,columns=["name","seller_type","transmission","owner","fuel"],dtype=int)
        df=df.reindex(columns=training_columns,fill_value=0)
        df_scaled=scaler_x.transform(df)
        prediction=model.predict(df_scaled)
        transform_prediction=scaler_y.inverse_transform(prediction)
        predicted_price= float(transform_prediction[0][0])
        if predicted_price <0:
            return {"message":"Invalid prediction"}
        return {"status":"success","predicted_price": predicted_price}
    
    except Exception as e:
        
        raise HTTPException(status_code=500,detail=str(e))
        