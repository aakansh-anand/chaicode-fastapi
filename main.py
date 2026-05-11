# for building the API
from fastapi import FastAPI
# This is used for validation purposes. It allows us to define data models that can be used to define and validate the input data for our API endpoints.
from pydantic import BaseModel
from typing import List


app = FastAPI()

class Tea(BaseModel):
    name: str
    id: int
    origin: str
    
teas: List[Tea] = []