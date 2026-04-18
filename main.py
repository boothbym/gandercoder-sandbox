from fastapi import FastAPI

app = FastAPI(title="Gandercoder API", version="0.1.0")

@app.get("/")
async def root():
    return {"message": "Gandercoder API is running!"}

@app.get("/hello")
async def hello():
    return {"message": "Hello from Gandercoder!"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)