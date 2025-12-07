from fastapi import APIRouter, HTTPException, status
from pydantic import HttpUrl
from typing import Optional
from ..models import ShortenCreate, ShortenResponse, ShortenStatsResponse
from ..storage import URLStorage

router = APIRouter(prefix="/shorten", tags=["urls"])
storage = URLStorage()

@router.post("/", response_model=ShortenResponse, status_code=status.HTTP_201_CREATED)
async def create_short_url(url_data: ShortenCreate):
    record = storage.create(str(url_data.url))
    return record

@router.get("/{short_code}", response_model=ShortenResponse)
async def get_short_url(short_code: str):
    record = storage.get(short_code)
    if not record:
        raise HTTPException(status_code=404, detail="Short URL not found")
    return record

@router.put("/{short_code}", response_model=ShortenResponse)
async def update_short_url(short_code: str, url_data: ShortenCreate):
    record = storage.update(short_code, str(url_data.url))
    if not record:
        raise HTTPException(status_code=404, detail="Short URL not found")
    return record

@router.delete("/{short_code}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_short_url(short_code: str):
    if not storage.delete(short_code):
        raise HTTPException(status_code=404, detail="Short URL not found")

@router.get("/{short_code}/stats", response_model=ShortenStatsResponse)
async def get_short_url_stats(short_code: str):
    record = storage.get_stats(short_code)
    if not record:
        raise HTTPException(status_code=404, detail="Short URL not found")
    return record
