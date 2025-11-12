from fastapi import FastAPI
from app.routes import crawl, search, recrawl

app = FastAPI(title="Forager Lite API")

app.include_router(crawl.router)
app.include_router(search.router)
app.include_router(recrawl.router)

@app.get("/")
def root():
    return {"message": "Welcome to Forager Lite - Scalable Web Prospect Discovery System"}
