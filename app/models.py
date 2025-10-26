# !/usr/bin/env python
# -*-coding:utf-8 -*-
# File       : models.py
# Time       ：2025/10/25 19:19
# Author     ：aigonna
from typing import Optional
from sqlmodel import SQLModel, Field


class Hero(SQLModel, table=True):
    id: Optional[int] = Field(default=None, primary_key=True)
    name: str
    age: Optional[int] = None
    secret_name: str