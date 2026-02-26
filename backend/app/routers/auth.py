from fastapi import APIRouter, HTTPException, status
from app.models.user import UserCreate, UserLogin
from app.database import users_col
from app.core.security import get_password_hash, verify_password, create_access_token
from datetime import datetime

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.post("/register")
async def register(user: UserCreate):
    # Check if user exists
    existing_user = await users_col.find_one({"email": user.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")
    
    # Prepare data
    user_data = user.dict()
    user_data["password"] = get_password_hash(user.password)
    user_data["level"] = 1  # Starting level
    user_data["created_at"] = datetime.utcnow()
    
    # Save to MongoDB
    await users_col.insert_one(user_data)
    return {"message": "User created successfully"}

@router.post("/login")
async def login(credentials: UserLogin):
    user = await users_col.find_one({"email": credentials.email})
    if not user or not verify_password(credentials.password, user["password"]):
        raise HTTPException(status_code=401, detail="Invalid credentials")
    
    # Generate Token
    token = create_access_token(data={"sub": user["email"]})
    return {
        "access_token": token, 
        "token_type": "bearer",
        "user": {"username": user["username"], "level": user.get("level", 1)}
    }