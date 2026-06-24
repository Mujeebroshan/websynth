from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from src.core.database import get_db
from src.models.project import Project

router = APIRouter()

@router.get("/")
async def list_projects(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(Project))
    projects = result.scalars().all()
    return [{"id": p.id, "name": p.name} for p in projects]

@router.post("/")
async def create_project(name: str, db: AsyncSession = Depends(get_db)):
    project = Project(name=name)
    db.add(project)
    await db.commit()
    await db.refresh(project)
    return {"id": project.id, "name": project.name}
