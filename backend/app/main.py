from fastapi import FastAPI

from app.database import engine
from app.models.base import Base
from app.models import Competition, Season, Team, Match

app = FastAPI(title="DataFucho API")

Base.metadata.create_all(bind=engine)

@app.get("/health")
def health():
  return {"status": "ok"}
