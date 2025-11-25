from fastapi import FastAPI
import uvicorn

from app.experiment.router import router as experiment_router

app = FastAPI()

app.include_router(experiment_router)


@app.get("/")
def read_root():
    return {"message": "Hello, World!"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
