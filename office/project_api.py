from fastapi import APIRouter,Header,HTTPException
from pydantic import BaseModel,Field
from .chat_api import check
from .projects import create_project,list_projects,assign,tasks,transition
from .runner import run_task
from .model_policy import default_model
router=APIRouter(prefix="/api/projects")

class Project(BaseModel):
    name:str=Field(min_length=1,max_length=150)
    goal:str=Field(min_length=1,max_length=4000)
class Assignment(BaseModel):
    agent:str
    prompt:str=Field(min_length=1,max_length=8000)

@router.get("")
def listing(authorization:str|None=Header(default=None)):
    check(authorization)
    return list_projects()

@router.post("")
def new(body:Project,authorization:str|None=Header(default=None)):
    check(authorization)
    try:
        return {"id":create_project(body.name,body.goal)}
    except ValueError:
        raise HTTPException(400,"INVALID_PROJECT")

@router.get("/{project_id}/tasks")
def listing_tasks(project_id:int,authorization:str|None=Header(default=None)):
    check(authorization)
    return tasks(project_id)

@router.post("/{project_id}/tasks")
def new_task(project_id:int,body:Assignment,authorization:str|None=Header(default=None)):
    check(authorization)
    try:
        return {"id":assign(project_id,body.agent,body.prompt)}
    except ValueError:
        raise HTTPException(400,"INVALID_ASSIGNMENT")
