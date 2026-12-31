from pydantic import BaseModel,Field,computed_field
from typing import Annotated,Literal

from config.city_tier import tier_1_cities,tier_2_cities

class UserInput(BaseModel):
    age: Annotated[int, ..., Field(gt=0,lt=120 , description='age of user')]
    weight:  Annotated[float, ..., Field(gt=0,lt=120 , description='weight of user')]
    height: Annotated[float, ..., Field(gt=0,lt=120 , description='height of user')]
    income_lpa: Annotated[float, ..., Field(gt=0,lt=120 , description='income of user in lpa')]
    smoker: Annotated[bool, ..., Field( description='smoker or non smoker')]
    city: Annotated[str, ..., Field( description='income of user in lpa')]
    occupation: Annotated[Literal['retired', 'freelancer', 'student', 'government_job',
       'business_owner', 'unemployed', 'private_job'], ..., Field(description='income of user in lpa')]
    
    
    @computed_field
    @property
    def bmi (self)->float:
        bmi= round(self.weight/(self.height**2),2)
        return bmi
    
    @computed_field
    @property
    def life_risk(self) ->str:
        if self.smoker and self.bmi >30:
            return "high"
        if self.smoker or self.bmi >27:
            return "medium"
        else:
            return "low"
    
    @computed_field
    @property
    
    def age_group(self)-> str:
        if self.age <25:
            return "young"
        elif self.age <45:
            return "adult"
        elif self.age <60:
            return "middle aged"
        return "senior"
    
    @computed_field
    @property 
    
    
    def city_(self)->int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else :return 3