import os
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv

# 加载 .env 中的环境变量（可选）
load_dotenv()

# 默认使用 SQLite，本地开发简单
DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///./blog.db")

# SQLite 需要这个参数，其它数据库不用
connect_args = {"check_same_thread": False} if DATABASE_URL.startswith("sqlite") else {}

engine = create_engine(DATABASE_URL, connect_args=connect_args)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

