# !/usr/bin/env python
# -*-coding:utf-8 -*-
# File       : schemas.py
# Time       ：2025/10/25 19:14
# Author     ：aigonna
from typing import Optional
from sqlmodel import SQLModel

class HeroCreate(SQLModel):
    name: str
    age: Optional[int] = None
    secret_name: str

class HeroRead(SQLModel):
    id: int
    name: str
    age: Optional[int]
    secret_name: str

class HeroUpdate(SQLModel):
    name: Optional[str] = None
    age: Optional[int] = None
    secret_name: Optional[str] = None