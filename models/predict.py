import pickle 
import pandas as pd
from schema.user_input import UserInput


with open('models/model.pkl' ,'rb') as f:
    model = pickle.load(f)
model_version="1.0.0"

class_lables = model.classes_.tolist()


def predict_output(user_input : UserInput):
    
    input_data=pd.DataFrame([user_input])
    
    predicted_class = model.predict(input_data)[0]
    
    probs= model.predict_proba(input_data)[0]
    confidence=max(probs)
    
    class_probs=dict(zip(class_lables,map(lambda p:round(p,4),probs)))
   
    return{
        'predicted_category': predicted_class,
        'confidence': round(confidence,4),
        'class_probs': class_probs
    } 