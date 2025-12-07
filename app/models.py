from pydantic import BaseModel, HttpUrl
from typing import Optional
from datetime import datetime


class ShortenCreate(BaseModel):
    url:HttpUrl

class ShortenResponse(BaseModel):
    id:int
    url:str
    shortCode:str
    createdAt:datetime
    updatedAt:datetime

class ShortenStatsResponse(ShortenResponse):
    accessCount: int

