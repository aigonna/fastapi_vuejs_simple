from contextlib import asynccontextmanager
from typing import Annotated
from fastapi import FastAPI, APIRouter, Depends, HTTPException, Query
from fastapi.middleware.cors import CORSMiddleware
from sqlmodel import Session

import crud
import schemas
from database import create_db_and_tables, get_session


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Load: ensure DB tables exist
    create_db_and_tables()
    yield
    # Clean up
    print("Shutting down")


app = FastAPI(lifespan=lifespan)

# CORS (same as before)
origins = ["*"]
app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Router (inlined from routers/hero.py)
router = APIRouter(prefix="/heroes", tags=["Heroes"])
SessionDep = Annotated[Session, Depends(get_session)]

@router.post("/", response_model=schemas.HeroRead)
def create(hero: schemas.HeroCreate, session: SessionDep):
    return crud.create_hero(session, hero)

@router.get("/", response_model=list[schemas.HeroRead])
def read_all(
    session: SessionDep,
    offset: int = 0,
    limit: Annotated[int, Query(le=100)] = 100,
):
    return crud.get_heroes(session, offset, limit)

@router.get("/{hero_id}", response_model=schemas.HeroRead)
def read(hero_id: int, session: SessionDep):
    hero = crud.get_hero(session, hero_id)
    if not hero:
        raise HTTPException(status_code=404, detail="Hero not found")
    return hero

@router.delete("/{hero_id}")
def delete(hero_id: int, session: SessionDep):
    success = crud.delete_hero(session, hero_id)
    if not success:
        raise HTTPException(status_code=404, detail="Hero not found")
    return {"ok": True}

@router.put("/{hero_id}", response_model=schemas.HeroRead)
def update(hero_id: int, hero_update: schemas.HeroUpdate, session: SessionDep):
    updated = crud.update_hero(session, hero_id, hero_update)
    if not updated:
        raise HTTPException(status_code=404, detail="Hero not found")
    return updated


app.include_router(router)


if __name__ == "__main__":
    import uvicorn

    uvicorn.run("api:app", host="127.0.0.1", port=8000, reload=True)

