from fastapi import APIRouter
from app.services.crawler import crawl_url

router = APIRouter(prefix="/crawl", tags=["Crawl"])

@router.post("/")
async def crawl_endpoint(payload: dict):
    url = payload.get("url")
    result = crawl_url(url)
    return {"job_id": "c1234", "status": "queued", "message": f"Crawl initiated for {url}"}
