from fastapi import FastAPI,Path, Query
from fastapi.responses import JSONResponse
from schema.user_input import UserInput
import pandas as pd
from models.predict import predict_output, model_version,model
from schema.prediction_responce import PredictResponce

app = FastAPI()

@app.get("/")
def home():
    return {'message': "insurance premium api"}

@app.get("/health")
def message():
    return {
            'status': "OK",
            'version':model_version,
            'modelLoaded': model is not None,
            }

@app.post('/predict',response_model=PredictResponce)
def predict_premium(data:UserInput):
    
    user_input={
        'bmi':data.bmi,
        'age_group':data.age_group,
        'life_risk':data.life_risk,
        'city_tier':data.city_,
        'income_lpa':data.income_lpa,
        'occupation':data.occupation
    }
    
    
    try:
        prediction= predict_output(user_input)
        
        return JSONResponse (status_code=200,content={'output':prediction})
            
    except Exception as e:    
        
        return JSONResponse (status_code=500,content={'server error':str(e)})
    
