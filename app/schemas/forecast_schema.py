from pydantic import BaseModel
from typing import List, Dict

class Forecast(BaseModel):
    key_trends: List[str]
    management_outlook: str
    risks: List[str]
    opportunities: List[str]
    financial_metrics: Dict[str, Dict[str, float]]  # e.g., {"Q2 FY26": {"revenue": 7466, ...}}
    market_context: Dict[str, float]  # Optional market data