from fastapi import FastAPI

app = FastAPI(
    title="Lebotsa Property Management API",
    description="Backend API for Lebotsa Property Management System",
    version="1.0.0"
)

@app.get("/")
async def root():
    return {"message": "LPM API",
            "status" : "running"}

@app.get("/healthcheck")
async def healthcheck():
    return {"status": "OK"}

