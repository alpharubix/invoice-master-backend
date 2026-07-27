from fastapi import FastAPI,Request
from starlette.middleware.cors import CORSMiddleware
import asyncio
from contextlib import asynccontextmanager
import os 
import logging
import uvicorn
from database.db import get_mongo_db,close_mongo,init_beanie,init_mongo
logger = logging.getLogger(__name__)
from starlette.requests import Request
from routes.db_info_router import db_info_router
from routes.distributor_master_router import dist_master_router
from schemas.DistributorMaster import DistributorMaster


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logging.getLogger("motor").setLevel(logging.WARNING)
logging.getLogger("pymongo").setLevel(logging.WARNING)

async def printCollectionsUnderDb(request:Request):
    db = request.app.state.mongo_db 
    collections = await db.list_collection_names()

    print(collections)

    return {"collections ":collections}


@asynccontextmanager
async def connect_to_databases(app:FastAPI):
    try:
        await init_mongo()
        mongo_db = get_mongo_db()
        port = os.getenv("PORT","8000")
        app.state.mongo_db = mongo_db
        print("DATABASE Connected successfully ")
        print(f"Server on : http://localhost:{port}")
        # await printCollectionsUnderDb(mongo_db)
        yield
    except Exception as e:
        print("Error connecting database ",e)
        raise e 
    finally:
        await close_mongo()



app = FastAPI(lifespan=connect_to_databases)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

if __name__=="__main__":
    port = int(os.getenv("PORT",8000))
    uvicorn.run("main",host="0.0.0.0",port=port,reload=True)

app.include_router(db_info_router)
app.include_router(dist_master_router)