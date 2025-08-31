import uvicorn
from fastapi import  FastAPI
from contextlib import asynccontextmanager
from app.db.database import init_db
from app.routes.book_routes import book_router

@asynccontextmanager
async  def lifespan(app:FastAPI):
    print("lifespan starting")
    await init_db()
    yield
    print("lifespan server shutting down")


app = FastAPI(
    title="Book Service",
    description="A FastAPI application",
    version="0.0.1",
    lifespan=lifespan,
)

@app.middleware("http")
async def log_requests(request, call_next):
    print(">>", request.method, request.url.path)
    resp = await call_next(request)
    print("<<", resp.status_code, request.url.path)
    return resp


app.include_router(book_router)


@app.get("/health")
async def health():
    return {"status": "ok"}


if __name__ == "__main__":
    uvicorn.run("app.server:app", host="0.0.0.0", port=8010, reload=True)
