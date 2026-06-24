from fastapi import APIRouter
from .crawl import router as crawl_router
from .jobs import router as jobs_router
from .projects import router as projects_router
from .health import router as health_router

router = APIRouter()

router.include_router(health_router, prefix="/health", tags=["health"])
router.include_router(crawl_router, prefix="/crawl", tags=["crawl"])
router.include_router(jobs_router, prefix="/jobs", tags=["jobs"])
router.include_router(projects_router, prefix="/projects", tags=["projects"])
