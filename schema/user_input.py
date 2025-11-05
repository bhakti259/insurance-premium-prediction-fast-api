from pydantic import BaseModel, Field, computed_field, field_validator
from typing import Annotated, Literal
from config.city_tier import tier_1_cities, tier_2_cities

class UserInput(BaseModel):
    age: Annotated[int, Field(..., ge=0, le=120, description="Age of the patient")]
    weight: Annotated[float, Field(..., ge=0, le=500, description="Weight of the patient in kg")]
    height: Annotated[float, Field(..., ge=0, le=300, description="Height of the patient in cm")]
    smoker: Annotated[bool, Field(..., description="Whether the patient is a smoker")]
    income_lpa: Annotated[float, Field(..., ge=0, description="Income level of the patient in LPA")]
    occupation: Annotated[Literal['retired', 'employed', 'unemployed', 'freelancer', 'student', 'business_owner'], Field(..., description="Occupation of the patient")]
    city: Annotated[str, Field(..., description="City of residence of the patient")]
    
    @computed_field
    @property
    def bmi(self) -> float:
        if self.height > 0:
            return self.weight / ((self.height / 100) ** 2)
        return 0.0
    
    @computed_field
    @property
    def lifestyle_risk(self) -> str:
       if self.smoker and self.bmi > 30:
            return 'high'
       elif self.smoker or self.bmi > 30:
           return 'medium'
       return 'low'
   
    @computed_field
    @property
    def age_group(self) -> str:
        if self.age < 18:
            return 'child'
        elif 18 <= self.age < 65:
            return 'adult'
        return 'senior'
    
    @computed_field
    @property
    def city_tier(self) -> str:
        if self.city in tier_1_cities:
            return 'tier_1'
        elif self.city in tier_2_cities:
            return 'tier_2'
        return 'tier_3'  
   
    @field_validator('city')
    def validate_city(cls, v):
        if not all(c.isalpha() or c.isspace() for c in v):
            raise ValueError('City name must contain only alphabetic characters and spaces')
        # Convert to title case (Camel Case)
        return v.title()  