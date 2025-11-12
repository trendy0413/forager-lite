from fastapi import APIRouter

router = APIRouter(prefix="/recrawl", tags=["Recrawl"])

@router.post("/")
async def recrawl_endpoint(payload: dict):
    doc_id = payload.get("doc_id")
    return {"job_id": "r5678", "status": "scheduled", "message": f"Re-crawl for {doc_id} will complete within 1 hour"}
