from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class CalculationRequest(BaseModel):
    a: int
    b: int

@app.post("/add")
def add_numbers(request: CalculationRequest):
    return {"result": request.a + request.b}

@app.post("/subtract")
def subtract_numbers(request: CalculationRequest):
    return {"result": request.a - request.b}