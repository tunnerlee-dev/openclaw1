---
name: agent-browser
description: Browser automation using Playwright for web scraping, testing, and automated interactions.
metadata: {"clawdbot":{"emoji":"🌐","requires":{"bins":["chromium","python3","playwright"]},"install":[{"id":"pip","kind":"pip","packages":["selenium","playwright"],"label":"Install python packages"}]}}
---

# agent-browser

Use Playwright to automate browser interactions on the server.

## Setup

The following is already installed on the server:
- Chromium browser
- Python3 + pip
- playwright library

## Quick Start

### Python Script Template

```python
#!/usr/bin/env python3
from playwright.sync_api import sync_playwright

def run():
    with sync_playwright() as p:
        # Launch browser (headless mode for server)
        browser = p.chromium.launch(
            headless=True,
            args=['--no-sandbox', '--disable-dev-shm-usage']
        )
        page = browser.new_page()
        
        # Navigate to URL
        page.goto("https://example.com")
        
        # Get page title
        print(f"Title: {page.title()}")
        
        # Take screenshot
        page.screenshot(path="screenshot.png")
        
        # Get element text
        # element = page.locator("h1").text_content()
        
        # Click element
        # page.click("button#submit")
        
        # Fill form
        # page.fill("input[name='q']", "search query")
        # page.press("input[name='q']", "Enter")
        
        # Get HTML
        # html = page.content()
        
        browser.close()

if __name__ == "__main__":
    run()
```

### Run Script

```bash
python3 /path/to/script.py
```

## Common Use Cases

### 1. Web Scraping

```python
from playwright.sync_api import sync_playwright

def scrape():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=['--no-sandbox'])
        page = browser.new_page()
        page.goto("https://news.ycombinator.com")
        
        # Get all titles
        titles = page.locator(".titleline > a").all_text_contents()
        for t in titles:
            print(t)
        
        browser.close()
```

### 2. Login Automation

```python
def login():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=['--no-sandbox'])
        page = browser.new_page()
        
        page.goto("https://example.com/login")
        page.fill("#username", "your_user")
        page.fill("#password", "your_pass")
        page.click("button[type='submit']")
        
        # Wait for navigation
        page.wait_for_url("**/dashboard")
        print(f"Logged in! URL: {page.url}")
        
        browser.close()
```

### 3. Take Screenshots

```python
def screenshot():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=['--no-sandbox'])
        page = browser.new_page(viewport={"width": 1920, "height": 1080})
        
        page.goto("https://example.com")
        page.screenshot(path="full_page.png", full_page=True)
        
        browser.close()
```

### 4. Extract Table Data

```python
def extract_table():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=['--no-sandbox'])
        page = browser.new_page()
        
        page.goto("https://example.com/table")
        
        # Get all rows
        rows = page.locator("table tr").all()
        for row in rows:
            cells = row.locator("td").all_text_contents()
            print(cells)
        
        browser.close()
```

### 5. Wait for Dynamic Content

```python
def wait_for_content():
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True, args=['--no-sandbox'])
        page = browser.new_page()
        
        page.goto("https://example.com")
        
        # Wait for element to appear
        page.wait_for_selector(".content-loaded", timeout=10000)
        
        print(page.locator(".content-loaded").text_content())
        
        browser.close()
```

## CLI Tools

### Playwright CLI

```bash
# Open interactive console
playwright codegen

# Record actions to script
playwright codegen --target python -o script.py
```

### Quick Commands

```bash
# Print PDF
chromium --headless --print-to-pdf=output.pdf https://example.com

# Take screenshot
chromium --headless --screenshot=output.png https://example.com
```

## Notes

- Always use `--no-sandbox` argument on Linux servers
- Use `headless=True` for server environments without display
- Set appropriate timeouts for slow-loading pages
- Handle errors gracefully with try/except blocks

## Troubleshooting

### "Browser not found" error
```python
# Specify Chromium path
browser = p.chromium.launch(
    executable_path="/usr/bin/chromium",
    ...
)
```

### Page loading issues
```python
# Wait for network idle
page.goto("https://example.com", wait_until="networkidle")
```

### Memory issues
```python
# Add browser args
browser = p.chromium.launch(
    args=['--disable-dev-shm-usage', '--no-sandbox']
)
```