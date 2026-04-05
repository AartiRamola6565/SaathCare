from fastapi import FastAPI
from starlette.middleware.sessions import SessionMiddleware
from starlette.staticfiles import StaticFiles
from starlette.templating import Jinja2Templates
from app.services.init_db import init_db
from app.routers import web, admin
from app.core.config import settings

app = FastAPI(
    title=settings.app_name,
    description='SaathCare is a remote care coordination MVP for young professionals managing ageing parent care across Indian cities.',
)

app.add_middleware(SessionMiddleware, secret_key=settings.secret_key)
app.mount('/static', StaticFiles(directory='app/static'), name='static')
app.state.templates = Jinja2Templates(directory='app/templates')

app.include_router(web)
app.include_router(admin)


@app.on_event('startup')
async def startup_event():
    init_db()
