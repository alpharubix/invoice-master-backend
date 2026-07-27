from starlette import requests
from fastapi import APIRouter
from fastapi import Request
from controller.dbControl import getCollections
db_info_router = APIRouter(prefix="/v1/db-info",tags=["DB Router"])

@db_info_router.get("/show-collections")
async def execute_show_collection(request:Request):
    return await getCollections(request)