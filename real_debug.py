import sys
sys.path.insert(0, '/Users/a1234/Library/Python/3.9/lib/python/site-packages')

from playwright.sync_api import sync_playwright

with sync_playwright() as p:
    browser = p.chromium.launch(headless=True)
    page = browser.new_page()

    errors = []
    page.on('console', lambda msg: errors.append('[%s] %s' % (msg.type, msg.text)) if msg.type == 'error' else None)
    page.on('pageerror', lambda err: errors.append('[pageerror] %s' % err))

    resp = page.goto('http://127.0.0.1:8765/inventory_report_inline.html', timeout=15000)
    print('Status: %s' % (resp.status if resp else None))

    page.wait_for_timeout(6000)

    print('Title: %s' % page.title())

    canvas_count = page.evaluate('document.querySelectorAll("canvas").length')
    print('Canvas count: %s' % canvas_count)

    chart_count = page.evaluate('document.querySelectorAll("[id^=chart_]").length')
    print('Chart divs: %s' % chart_count)

    echarts_type = page.evaluate('typeof echarts')
    print('echarts type: %s' % echarts_type)

    chart_info = page.evaluate('''() => {
        var results = [];
        document.querySelectorAll("[id^=chart_]").forEach(function(el) {
            results.push({id: el.id, innerLen: el.innerHTML.length, offsetW: el.offsetWidth, offsetH: el.offsetHeight, display: window.getComputedStyle(el).display});
        });
        return JSON.stringify(results);
    }''')
    print('Chart divs info: %s' % chart_info)

    if errors:
        print('ERRORS:')
        for e in errors:
            print('  %s' % e)
    else:
        print('No console errors')

    page.screenshot(path='/Users/a1234/hermes-webui/report_debug.png', full_page=True)
    print('Screenshot: /Users/a1234/hermes-webui/report_debug.png')
    browser.close()
