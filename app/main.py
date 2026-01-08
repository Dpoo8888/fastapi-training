from fastapi import FastAPI ,Request
import time
from app.db.database import SessionLocal , Base, engine
from fastapi import Depends
from app.api.routers import users, auth , posts
from app.models.user import User
from app.models.post import Post
from fastapi.middleware.cors import CORSMiddleware


Base.metadata.create_all(bind=engine)
print("Tables created successfully!")
app = FastAPI(
    title="FastAPI Training Project",
    version="1.0.0"
)

@app.middleware("http")
async def add_process_time_header(request: Request, call_next):
    start_time = time.time()
    response = await call_next(request)
    duration  = time.time() - start_time
    print(f"{request.method} {request.url.path} completed in {duration:.4f} seconds")
    return response

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # hoặc ["http://localhost:5173"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(users.router, prefix="/users", tags=["Users"])
app.include_router(auth.router, prefix="/auth", tags=["Authentication"])
app.include_router(posts.router, prefix="/posts", tags=["Posts"])

@app.get("/health")
def health_check():
    return {"status": "ok", "message": "Server is running!"}

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


