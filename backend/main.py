from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from scraper import scrape_all_sites
 
app = FastAPI()
 
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)
 
class SearchRequest(BaseModel):
    product_name: str
 
@app.get("/")
def home():
    return {"message": "Price Pulse backend is running!"}
 
@app.post("/compare")
async def compare_prices(request: SearchRequest):
    print(f"Searching for: {request.product_name}")
    results = await scrape_all_sites(request.product_name)
    return {"product": request.product_name, "results": results}