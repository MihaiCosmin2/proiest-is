from fastapi import FastAPI
from app.auth.routes import router as auth_router
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI(
    docs_url="/api/docs",               # ← this is crucial
    redoc_url="/api/redoc",
    openapi_url="/api/openapi.json"     # ← this too
)


origins = [
    "http://localhost",
    "http://localhost:80",
    "http://127.0.0.1",
    "http://127.0.0.1:80",
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


app.include_router(auth_router, prefix="/api")

@app.get("/")
async def root():
    return {"message": "Hello World"}