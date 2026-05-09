from fastapi import FastAPI
import uvicorn
import os

app = FastAPI(
    title="GCP FastAPI APP",
    description = "GCP API Agent",
    summary= "Service to get a code as per the prompt for quick protoyping usecases",
    docs_url="/gcp/api/v1/docs",
    openapi_url="/gcp/api/v1/openapi.json",
    openapi_version= "3.1.0",  
    version="0.0.1"
)

@app.get("/")
def home():
    return {"message": "Welcome to the GCP FastAPI APP Home Page !"}

@app.get("/health")
def health_check():
    return {"status": "Ok", "message": "GCP FastAPI APP is healthy and running!"}

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)