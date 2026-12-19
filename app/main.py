from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="PromptGuard")


class ProjectCreate(BaseModel):
    name: str


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/projects")
def create_project(project: ProjectCreate):
    return {"name": project.name, "message": "Project received"}