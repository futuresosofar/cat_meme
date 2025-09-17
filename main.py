import logging
from fastapi import FastAPI
from fastapi.responses import FileResponse

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger("fastapi-cat")

app = FastAPI(title="Cat Picture")

LOCAL_CAT_PATH = "pictures/cat_meme.jpg"


@app.get("/memes/cat", summary="Get a cat picture")
async def get_cat():
    """
    Возвращает картинку кота
    """
    logger.info("Serving local cat image")
    return FileResponse(LOCAL_CAT_PATH, media_type="image/jpeg")
