#!/usr/bin/env python3
# usage: python3 render_poster.py poster.html out.png WIDTH HEIGHT [--pdf out.pdf] [--scale 2]
import asyncio, argparse, pathlib
from playwright.async_api import async_playwright
ap = argparse.ArgumentParser(); ap.add_argument('html'); ap.add_argument('out'); ap.add_argument('w', type=int); ap.add_argument('h', type=int)
ap.add_argument('--pdf'); ap.add_argument('--scale', type=float, default=1.0); a = ap.parse_args()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width': a.w, 'height': a.h}, device_scale_factor=a.scale)
        await pg.goto(pathlib.Path(a.html).resolve().as_uri())
        await pg.evaluate("document.fonts.ready.then(()=>1)"); await pg.wait_for_timeout(150)
        await pg.screenshot(path=a.out, clip={'x': 0, 'y': 0, 'width': a.w, 'height': a.h})
        if a.pdf: await pg.pdf(path=a.pdf, width=f'{a.w}px', height=f'{a.h}px', print_background=True, page_ranges='1')
        await b.close()
asyncio.run(main()); print('saved', a.out, a.pdf or '')
