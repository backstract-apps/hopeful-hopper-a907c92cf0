

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-5d89393a7d66458095d935e47b1facfe-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzQyNzQzODksInAiOnsicm9hIjp7Im5zIjpbIjAxOWQxYWZlLTg2MDEtNzc0OS1iNjVjLTk1MWI1MGU1MmM4NCJdfSwicnciOnsibnMiOlsiMDE5ZDFhZmUtODYwMS03NzQ5LWI2NWMtOTUxYjUwZTUyYzg0Il19fSwicmlkIjoiYjJmNjU5ZDMtNWNjMS00MGQxLThkODktZGU4ZDgyZmY2OWVhIn0.3iYP6gQG38N_j3xBLAnO8T0Wp4qB02QlnwUPNmbEBTbnEb2pcyoQZnJ984K38xWjOQ-5D6QlOfhCO1Q0JzlwDQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

