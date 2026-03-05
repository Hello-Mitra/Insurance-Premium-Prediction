from pydantic import BaseModel, Field, computed_field, field_validator
from typing import Literal, Annotated
from backend.config.city_tier import tier_1_cities, tier_2_cities

# Pydantic Model to validate incoming data 
class UserInput(BaseModel):

    age : Annotated[int, Field(..., gt=0, lt=120, description="Age of User")]
    weight : Annotated[float, Field(..., gt=0, description="Weight of user in kgs")]
    height : Annotated[float, Field(..., gt=0, lt=2.5, description="Height of useer in meters")]
    income_lpa : Annotated[float, Field(..., gt=0, description="Income of user in LPA")]
    smoker : Annotated[bool, Field(..., description="Is the user smoker?")]
    city : Annotated[str, Field(..., description="City of user")]
    occupation : Annotated[Literal['retired','freelancer','student','government_job','business_owner','unemployed','private_job'], Field(..., description="Occuptaion of user")]

    @field_validator('city')
    @classmethod
    def normalize_city(cls, value: str) -> str:
        value = value.strip().title()
        return value

    @computed_field
    @property
    def bmi(self) -> float:
        return self.weight / (self.height ** 2)
    
    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 25:
            return "young"
        elif self.age < 45:
            return "adult"
        elif self.age < 60:
            return "middle_aged"
        return "senior"
        
    @computed_field
    @property
    def lifestyle_risk(self) -> str:
        if self.smoker and self.bmi > 30:
            return "high"
        elif self.smoker or self.bmi > 27:
            return "medium"
        else:
            return "low"
        
    @computed_field
    @property
    def city_tier(self) -> int:
        if self.city in tier_1_cities:
            return 1
        elif self.city in tier_2_cities:
            return 2
        else:
            return 3