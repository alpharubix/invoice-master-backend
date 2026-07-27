from starlette.requests import Request
async def getCollections(request:Request):
    try:
        db = request.app.state.mongo_db 

    except Exception as e:
        print(e)
        raise RuntimeError("Couldnt fetch the collections",e)
    return await db.list_collection_names()