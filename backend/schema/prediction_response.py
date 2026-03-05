from pydantic import BaseModel, Field
from typing import Annotated, Dict

class PredictionResponse(BaseModel):
    predicted_category : Annotated[str, Field(..., description="The predicted insurance premium category", examples=['High'])]
    confidence : Annotated[float, Field(..., description="Model's confidence score for the predicted category (raange: 0 to 1)", examples=[0.83, 0.27])]
    class_probabilities : Annotated[Dict[str,float], Field(..., description="Probability score across all possible classes", examples=[{
    "High": 0.24,
    "Low": 0.12,
    "Medium": 0.64
  }])]