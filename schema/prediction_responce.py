from pydantic import BaseModel , Field
from typing import Dict


class PredictResponce(BaseModel):
    predicted_category : str = Field(
        ...,
        description= 'The predicted insurance premeim category ',
        example = "Hight"
    )
    
    confidence : float = Field(
        ...,
        description="model' s confidence scorre for the prediction class (range:0-1)",
        example='0.39'
    )
    
    class_probablities: Dict[str , float]= Field(
        ...,
        description="probablity distribution across all possibel classes",
        example={'low':0.01, 'medium' : 0.15,'High':0.88}
        
    )