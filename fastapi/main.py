from fastapi import FastAPI, Request
from fastapi.templating import Jinja2Templates
from fastapi.responses import HTMLResponse

app = FastAPI()

# Templates folder set karna
templates = Jinja2Templates(directory="templates")
@app.get("/")
async def read_root():
    return {"Hello": "World"}

@app.get("/index", response_class=HTMLResponse)
async def render_home(request: Request):
    return templates.TemplateResponse("index.html", {"request": request})

@app.get("/about", response_class=HTMLResponse)
async def render_about(request: Request):
    return templates.TemplateResponse("about.html", {"request": request})

@app.get("/contact", response_class=HTMLResponse)
async def render_contact(request: Request):
    return templates.TemplateResponse("contact.html", {"request": request})
