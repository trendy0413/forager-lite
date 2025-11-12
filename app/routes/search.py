from fastapi import APIRouter, Query

router = APIRouter(prefix="/search", tags=["Search"])

@router.get("/")
async def search_endpoint(q: str = Query(...), limit: int = 5):
    # Simulated search
    results = [{"company_name": "AI Growth Labs", "url": "https://aigrowthlabs.com", "score": 0.92}]
    return {"results": results[:limit], "count": len(results)}
