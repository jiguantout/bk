from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse

from .database import Base, engine
from . import models
from .routers import auth as auth_router

# 创建表（开发阶段简单用，生产推荐 Alembic 迁移）
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Blog API")

origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
    # Docker 前端容器通过 8080 暴露到宿主机
    "http://localhost:8080",
    "http://127.0.0.1:8080",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth_router.router)


@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/", response_class=HTMLResponse)
def read_root():
    return "<h1>Backend is running</h1>"