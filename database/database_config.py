from dotenv import load_dotenv
import os
load_dotenv(override=True)

class DatabaseConfig:
    MONGO_URI = os.getenv("MONGO_URI")
    DB_NAME = os.getenv("DB_NAME")

database_config = DatabaseConfig()