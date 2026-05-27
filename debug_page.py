import asyncio
from playwright.async_api import async_playwright
import os

async def debug_page():
    screenshot_path = "/Users/a1234/hermes-webui/screenshot_report.png"
    console_output_path = "/Users/a1234/hermes-webui/console_output.txt"

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=True)
        page = await browser.new_page()

        console_messages = []
        page.on("console", lambda msg: console_messages.append(f"[{msg.type}] {msg.text}"))

        page_errors = []
        page.on("pageerror", lambda err: page_errors.append(str(err)))

        print("Opening page...")
        resp = await page.goto("http://127.0.0.1:8765/inventory_report.html", wait_until="networkidle", timeout=15000)
        print(f"Page response status: {resp.status if resp else 'None'}")

        await asyncio.sleep(3)

        print("\n=== CONSOLE MESSAGES ===")
        if console_messages:
            for msg in console_messages:
                print(msg)
        else:
            print("No console messages")

        print("\n=== PAGE ERRORS ===")
        if page_errors:
            for err in page_errors:
                print(f"PAGE ERROR: {err}")
        else:
            print("No page errors")

        print("\n=== ECHARTS CHECK ===")
        echarts_check = await page.evaluate("""() => {
            return typeof echarts !== 'undefined' ? 'echarts is defined: ' + typeof echarts : 'echarts is NOT defined';
        }""")
        print(echarts_check)

        print("\n=== SCRIPT TAGS ===")
        scripts = await page.evaluate("""() => {
            return Array.from(document.querySelectorAll('script[src]')).map(s => s.src);
        }""")
        for s in scripts:
            print(f"  {s}")

        print("\n=== CHART DIV ===")
        chart_html = await page.evaluate("""() => {
            const el = document.getElementById('chart_brand_cnt');
            return el ? el.innerHTML.substring(0, 300) : 'Element not found';
        }""")
        print(f"chart_brand_cnt: {chart_html}")

        print("\n=== CANVAS CHECK ===")
        canvas_count = await page.evaluate("""() => {
            return document.querySelectorAll('canvas').length;
        }""")
        print(f"Canvas elements: {canvas_count}")

        await page.screenshot(path=screenshot_path)
        print(f"\nScreenshot: {screenshot_path}")

        with open(console_output_path, 'w') as f:
            f.write(f"Response status: {resp.status if resp else 'None'}\n")
            f.write("=== CONSOLE ===\n")
            for msg in console_messages:
                f.write(msg + "\n")
            f.write("=== PAGE ERRORS ===\n")
            for err in page_errors:
                f.write(err + "\n")
            f.write(f"echarts check: {echarts_check}\n")
            f.write(f"scripts: {scripts}\n")
            f.write(f"canvas count: {canvas_count}\n")

        await browser.close()
        print("Done.")

asyncio.run(debug_page())
