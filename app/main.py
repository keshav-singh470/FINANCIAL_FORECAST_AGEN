from fastapi import FastAPI, Body
from app.agents.forecast_agent import generate_forecast
# from app.database import log_request
from pydantic import BaseModel

app = FastAPI()

class TaskRequest(BaseModel):
    task: str

@app.post("/generate_forecast")
def generate_forecast_endpoint(request: TaskRequest = Body(...)):
    output = generate_forecast(request.task)
    # log_request(request.task, str(output))
    return output