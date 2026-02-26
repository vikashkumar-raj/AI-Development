from backend import FastAPI
from backend.middleware.cors import CORSMiddleware
from app.routers import auth, ai_advisor, prediction, portfolio

app = FastAPI(title="NEXUS Terminal Backend")

# CORS for React Frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include Routers
app.include_router(ai_advisor.router)
# app.include_router(auth.router) # Baaki routers bhi isi tarah add honge

@app.get("/")
def read_root():
    return {"status": "NEXUS API is Online"}