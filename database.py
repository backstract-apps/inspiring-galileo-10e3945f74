

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-ee2148f5e01645559d1212d69620ac09-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzYxNjc0OTUsInAiOnsicm9hIjp7Im5zIjpbIjAxOWQ4YmQ1LTBjMDEtN2Q2Zi04YjA3LTc2ZjUxNTQ1OWVhNiJdfSwicnciOnsibnMiOlsiMDE5ZDhiZDUtMGMwMS03ZDZmLThiMDctNzZmNTE1NDU5ZWE2Il19fSwicmlkIjoiNWJjZjkxOWEtMGExOC00MjUwLThlMWQtMzc1NTU0MGRmZmYwIn0.VxuCK1G5A77SOsvJwV2I6ip5NopzNk3RguruUIf9WCY8TbSupwPYuin82ESC_ovd925BeQ9DhFjjRTZA7u7ADg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

