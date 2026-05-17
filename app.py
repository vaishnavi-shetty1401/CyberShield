from fastapi import FastAPI, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from scanner import scan_url
from database import SessionLocal, Scan

app = FastAPI()

# Static Folder
app.mount("/static", StaticFiles(directory="static"), name="static")

# Templates Folder
templates = Jinja2Templates(directory="templates")


# HOME PAGE
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):

    db = SessionLocal()

    scans = db.query(Scan).all()

    db.close()

    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "result": None,
            "url": "",
            "scans": scans
        }
    )


# SCAN URL
@app.post("/scan", response_class=HTMLResponse)
async def scan(request: Request, url: str = Form(...)):

    # Scan URL
    result = scan_url(url)

    # Database Connection
    db = SessionLocal()

    # Save Scan
    new_scan = Scan(
        url=url,
        risk=result["status"],
        score=result["risk"]
    )

    db.add(new_scan)
    db.commit()

    # Fetch All Scans
    scans = db.query(Scan).all()

    db.close()

    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "result": result,
            "url": url,
            "scans": scans
        }
    )