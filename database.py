

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-fbe8e09bf8fe473497b13fe29a8a5e4e-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQ2MjAwMzAsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQyZjk4LWE3MDEtNzM4Mi05MWNiLTA5NWRiYzQ1MzFkNiJdfSwicnciOnsibnMiOlsiMDE5ZDJmOTgtYTcwMS03MzgyLTkxY2ItMDk1ZGJjNDUzMWQ2Il19fSwicmlkIjoiN2Q2ODk0Y2YtNjIzNi00YjM2LWIzMjEtYmIzZDJjNzMyM2UzIn0.JYQFOqtEw5JTQEX27um_pPet1qwhBLiWdwywc8bGaBEzEM5YHWwqBfEE7NdvnIe94L9uo158KnmXXFp8gt-LCA",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

