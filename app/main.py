from fastapi import FastAPI
import uvicorn

from app.api.draft.router import router as draft_router

app = FastAPI()

app.include_router(draft_router, prefix="/api")


@app.get("/")
def read_root():
    return {"message": "Hello, World!"}


if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
