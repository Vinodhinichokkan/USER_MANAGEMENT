from fastapi import FastAPI
from app.config.database import Base, engine
from app.routers.user_routers import router as user_router

Base.metadata.create_all(bind=engine)

app = FastAPI()
app.include_router(user_router)

@app.get("/")
def main_page():
    return {"message": "Welcome to the User_Management!"}












