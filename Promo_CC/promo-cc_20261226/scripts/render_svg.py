"""Render project svg_output/*.svg to PNG via Playwright chromium (visual inspection only)."""
import sys, asyncio
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent / "_preview"
OUT.mkdir(exist_ok=True)

async def main(sel):
    files = sorted((ROOT / "svg_output").glob("*.svg"))
    if sel:
        files = [f for f in files if any(f.name.startswith(s) for s in sel)]
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
        for f in files:
            await pg.goto(f.as_uri())
            await pg.wait_for_timeout(250)
            await pg.screenshot(path=str(OUT / (f.stem + ".png")), clip={"x":0,"y":0,"width":1280,"height":720})
            print("shot", f.name)
        await b.close()

asyncio.run(main(sys.argv[1:]))
