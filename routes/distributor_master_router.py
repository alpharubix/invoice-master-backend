from fastapi import APIRouter,Request
from fastapi import UploadFile,File
from controller.dist_master_controller import dist_master_control


dist_master_router = APIRouter(prefix="/v1/dist")

@dist_master_router.post("/upload-file")
async def upload_dist_master(file:UploadFile=File(...)):
    return await dist_master_control(file=file)