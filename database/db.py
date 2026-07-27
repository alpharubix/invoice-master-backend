from pymongo import AsyncMongoClient
from beanie import init_beanie
from dotenv import load_dotenv
import os

from schemas.DistributorMaster import DistributorMaster

load_dotenv(override=True)

_mongo_client: AsyncMongoClient | None = None
_db = None


async def init_mongo():
    global _mongo_client, _db

    mongo_uri = os.getenv("MONGO_URI")

    if not mongo_uri:
        raise ValueError("MONGO_URI not found")

    _mongo_client = AsyncMongoClient(mongo_uri)

    await _mongo_client.admin.command("ping")

    db_name = os.getenv("DB_NAME", "data_repository")

    _db = _mongo_client[db_name]

    await init_beanie(
        database=_db,
        document_models=[
            DistributorMaster
        ]
    )

    print("[MongoDB] Connected successfully")
    print("[Beanie] Initialized successfully")


async def close_mongo():
    global _mongo_client

    if _mongo_client:
        await _mongo_client.close()
        _mongo_client = None

        print("[MongoDB] Connection closed")


def get_mongo_db():

    if _db is None:
        raise RuntimeError("MongoDB not initialized")

    return _db