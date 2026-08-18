from fastapi import FastAPI
from fastapi.responses import JSONResponse
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from app import models
import os

DATABASE_URL = os.getenv('DATABASE_URL', 'sqlite:///./dev.db')

engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# create tables for dev (in production use alembic)
models.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Creative Analyst - Backend")

@app.get('/health')
def health():
    return JSONResponse({'status': 'ok'})

@app.get('/creatives')
def list_creatives(limit: int = 20):
    db = SessionLocal()
    items = db.query(models.Creative).order_by(models.Creative.captured_at.desc()).limit(limit).all()
    results = []
    for c in items:
        results.append({
            'id': c.id,
            'source': c.source,
            'media_type': c.media_type,
            'media_path': c.media_path,
            'captured_at': c.captured_at.isoformat() if c.captured_at else None
        })
    return results
