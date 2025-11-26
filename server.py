
from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import pandas as pd
from datetime import datetime
from classify import hybrid_classify

# Initialize FastAPI app
app = FastAPI()

# Mount static files and templates
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@app.get("/classify")
async def classify_logs():
    """Classify all logs from production.log and return JSON."""
    try:
        # Read log file safely
        with open("data/production.log", "r", encoding="utf-8") as f:
            lines = f.readlines()

        # Create DataFrame
        df = pd.DataFrame(lines, columns=["log_message"])
        df["log_message"] = df["log_message"].str.strip()

        # Apply hybrid classification
        df["category"] = df["log_message"].apply(hybrid_classify)

        # Add solution suggestions
        df["solution"] = df["category"].apply(
            lambda c: "Check API endpoint" if c == "API Call" else "Investigate issue"
        )

        # Add current date for display (extend later for real timestamps)
        df["date"] = datetime.now().strftime("%Y-%m-%d")

        return JSONResponse(df.to_dict(orient="records"))
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)


@app.get("/filter")
async def filter_logs(start_date: str = None, end_date: str = None, category: str = None):
    """Filter logs by category and date range."""
    try:
        # Read log file
        with open("data/production.log", "r", encoding="utf-8") as f:
            lines = f.readlines()

        df = pd.DataFrame(lines, columns=["log_message"])
        df["log_message"] = df["log_message"].str.strip()
        df["category"] = df["log_message"].apply(hybrid_classify)
        df["solution"] = df["category"].apply(
            lambda c: "Check API endpoint" if c == "API Call" else "Investigate issue"
        )
        df["date"] = datetime.now().strftime("%Y-%m-%d")

        # Apply category filter
        if category:
            df = df[df["category"] == category]

        # Apply date filter (currently all logs have today's date)
        if start_date and end_date:
            df = df[(df["date"] >= start_date) & (df["date"] <= end_date)]

        return JSONResponse(df.to_dict(orient="records"))
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)


@app.get("/", response_class=HTMLResponse)
async def dashboard(request: Request):
    """Serve the main dashboard page."""
    return templates.TemplateResponse("index.html", {"request": request})


