from fastapi import FastAPI
from fastapi.templating import Jinja2Templates
from fastapi.requests import Request

app = FastAPI(title="Traceback")
templates = Jinja2Templates(directory="app/templates")

@app.get("/")
async def dashboard(request: Request):
    return templates.TemplateResponse(request, "dashboard.html")

@app.get("/health")
def health():
    return {"status": "ok"}