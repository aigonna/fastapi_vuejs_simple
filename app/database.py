# !/usr/bin/env python
# -*-coding:utf-8 -*-
# File       : database.py
# Time       ：2025/10/25 19:29
# Author     ：aigonna
import os
from sqlmodel import SQLModel, create_engine, Session
from dotenv import load_dotenv
load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
engine = create_engine(DATABASE_URL, echo=True)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session


if __name__ == '__main__':
    with engine.connect() as conn:
        print(conn.exec_driver_sql("SELECT 1 AS ok").scalar())
