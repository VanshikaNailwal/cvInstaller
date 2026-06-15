from pydantic_settings import BaseSettings


from functools import lru_cache








# ----------------------------------
# Application Settings
# Reads values from .env
# ----------------------------------

class Settings(BaseSettings):


    # ------------------------------
    # APP
    # ------------------------------

    APP_NAME: str = "HMEL Computer Vision Platform"


    ENVIRONMENT: str = "development"








    # ------------------------------
    # DATABASE
    # ------------------------------

    DATABASE_URL: str








    # ------------------------------
    # JWT SECURITY
    # ------------------------------

    SECRET_KEY: str


    ALGORITHM: str = "HS256"


    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60









    # ------------------------------
    # AI SETTINGS
    # ------------------------------

    CONFIDENCE_THRESHOLD: float = 0.4


    FRAME_SKIP: int = 5


    ALERT_COOLDOWN: int = 20










    # ------------------------------
    # STORAGE PATHS
    # ------------------------------

    STORAGE_PATH: str = "storage"


    MODEL_PATH: str = "storage/models"


    EVIDENCE_PATH: str = "storage/evidence"











    # ------------------------------
    # DEFAULT SUPER ADMIN
    # Used only first startup
    # ------------------------------

    SUPER_ADMIN_EMAIL: str


    SUPER_ADMIN_PASSWORD: str


    SUPER_ADMIN_NAME: str = "System Administrator"


    SUPER_ADMIN_EMPLOYEE_ID: str = "ADMIN001"











    class Config:


        env_file = ".env"


        env_file_encoding = "utf-8"












# ----------------------------------
# Cached Settings Object
# ----------------------------------

@lru_cache()

def get_settings():


    return Settings()










settings = get_settings()