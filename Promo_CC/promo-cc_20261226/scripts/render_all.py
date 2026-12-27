"""Render all svg_output pages to PNG via Playwright chromium (visual inspection)."""
import asyncio
from pathlib import Path
from playwright.async_api import async_playwright

ROOT = Path(__file__).resolve().parents[1]
OUT = Path(__file__).resolve().parent / "_preview"
OUT.mkdir(exist_ok=True)

async def main():
    files = sorted((ROOT / "svg_output").glob("*.svg"))
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1280, "height": 720}, device_scale_factor=1)
        for f in files:
            await pg.goto(f.as_uri())
            await pg.wait_for_timeout(150)
            await pg.screenshot(path=str(OUT / (f.stem + ".png")), clip={"x": 0, "y": 0, "width": 1280, "height": 720})
        await b.close()
    print("rendered", len(files))

asyncio.run(main())
