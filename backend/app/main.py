from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from .database import Base, engine
from . import models
from .routers import auth as auth_router

# 创建表（开发阶段简单用，生产推荐 Alembic 迁移）
Base.metadata.create_all(bind=engine)

app = FastAPI(title="Blog API")

# Vue 前端一般跑在 5173 端口（Vite 默认）
origins = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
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

