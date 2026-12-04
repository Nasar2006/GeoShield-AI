from fastapi import FastAPI

app = FastAPI(
    title="GeoShield AI",
    description="AI-powered Geospatial Intelligence System",
    version="1.0.0"
)

@app.get("/")
async def root():
    return {
        "message": "GeoShield AI Backend is Running Successfully!"
    }

@app.get("/health")
async def health():
    return {
        "status": "healthy"
    }