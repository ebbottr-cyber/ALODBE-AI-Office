from fastapi import APIRouter,Header,HTTPException
from pydantic import BaseModel,Field
from .chat_api import check
from .page_research import read_selected
router=APIRouter(prefix="/api/research")

class Page(BaseModel):
    url:str=Field(min_length=1,max_length=2000)

@router.post("/page")
async def page(body:Page,authorization:str|None=Header(default=None)):
    check(authorization)
    try:
        return await read_selected(body.url)
    except ValueError:
        raise HTTPException(400,"PAGE_NOT_ALLOWED")
    except (RuntimeError,ImportError):
        raise HTTPException(503,"PAGE_READING_UNAVAILABLE")
