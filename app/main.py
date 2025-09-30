from fastapi import FastAPI
from app.routes import states, commission, cases, captcha
from app.utils import mappings

app = FastAPI(
    title="Lexi DCDRC Scraper API",
    description="Fetches Consumer Court case data from Jagriti portal",
    version="1.0.0"
)

app.include_router(states.router)
app.include_router(commission.router)
app.include_router(captcha.router)
app.include_router(cases.router)

