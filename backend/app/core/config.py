import os
from dotenv import load_dotenv

# .env file ko load karne ke liye
load_dotenv()

class Settings:
    PROJECT_NAME: str = "NEXUS Terminal"
    
    # os.getenv use karte waqt hamesha ek fallback (default value) rakhein
    # taaki agar .env load na ho toh code crash na kare
    MONGO_URL: str = os.getenv("MONGO_URL", "mongodb://localhost:27017")
    DB_NAME: str = os.getenv("DB_NAME", "nexus_terminal")
    SECRET_KEY: str = os.getenv("SECRET_KEY", "DEVELOPMENT_SECRET_KEY_123")
    ALGORITHM: str = os.getenv("ALGORITHM", "HS256")
    
    # Integers ko convert karna zaroori hai kyunki os.getenv string return karta hai
    ACCESS_TOKEN_EXPIRE_MINUTES: int = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", 60))

# Settings ka instance create karein
settings = Settings()