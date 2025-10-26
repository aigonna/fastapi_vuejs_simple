# !/usr/bin/env python
# -*-coding:utf-8 -*-
# File       : crud.py
# Time       ：2025/10/25 19:21
# Author     ：aigonna
from sqlmodel import Session, select
from models import Hero
from schemas import HeroCreate, HeroUpdate

def create_hero(session: Session, hero_create: HeroCreate) -> Hero:
    hero = Hero.from_orm(hero_create)
    session.add(hero)
    session.commit()
    session.refresh(hero)
    return hero

def get_heroes(session: Session, offset: int = 0, limit: int = 100):
    return session.exec(select(Hero).offset(offset).limit(limit)).all()


def delete_hero(session: Session, hero_id: int) -> bool:
    hero = session.get(Hero, hero_id)
    if not hero:
        return False
    session.delete(hero)
    session.commit()
    return True


def update_hero(session: Session, hero_id: int, hero_update: HeroUpdate) -> Hero | None:
    hero = session.get(Hero, hero_id)
    if not hero:
        return None

    # Update only provided fields
    hero_data = hero_update.dict(exclude_unset=True)
    for key, value in hero_data.items():
        setattr(hero, key, value)

    session.add(hero)
    session.commit()
    session.refresh(hero)

    return  hero