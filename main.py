from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn

app = FastAPI(
    title="SIH26001: Landslide & Cascading Flood API",
    description="Backend engine for real-time InSAR/Rainfall fusion and downstream flood risk alerts.",
    version="1.0.0"
)

# Health Check Route
@app.get("/")
def read_root():
    return {"status": "operational", "message": "SIH26001 Backend Core Online"}

# Dummy schema for our future ML ingestion
class RiskPayload(BaseModel):
    lat: float
    lon: float
    rainfall_mm: float
    soil_moisture_index: float
    insar_deformation_velocity: float

# Placeholder for our ML prediction route
@app.post("/predict-risk")
def predict_landslide_risk(payload: RiskPayload):
    # TODO: Connect to ML Model and PostGIS here
    
    # Mock logic: If high rainfall AND deformation is high -> flag risk
    risk_score = 0
    cascading_flood_risk = False
    
    if payload.rainfall_mm > 150 and payload.insar_deformation_velocity > 2.5:
        risk_score = 85
        cascading_flood_risk = True # Assume it hits a river for now
        
    return {
        "landslide_probability": risk_score,
        "cascading_flood_alert": cascading_flood_risk,
        "status": "Warning Issued" if risk_score > 80 else "Normal"
    }

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
