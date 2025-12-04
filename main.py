from fastapi import FastAPI, Query
from fastapi.responses import JSONResponse
from playwright.sync_api import sync_playwright
import time

app = FastAPI(title="Google News Link Resolver")

def extract_real_link(url: str):
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)
        page = browser.new_page()
        page.goto(url, wait_until="load", timeout=30000)
        time.sleep(2)

        links = page.eval_on_selector_all(
            "a",
            "elements => elements.map(e => e.href)"
        )

        browser.close()

        real_links = [l for l in links if l.startswith("http") and "news.google.com" not in l and "google.com" not in l]
        return real_links[0] if real_links else None

@app.get("/resolve")
def resolve(url: str = Query(..., description="Link do Google News")):
    try:
        real = extract_real_link(url)
        if real:
            return JSONResponse({"real_url": real})
        else:
            return JSONResponse({"error": "Não foi possível resolver o link"}, status_code=404)
    except Exception as e:
        return JSONResponse({"error": str(e)}, status_code=500)
