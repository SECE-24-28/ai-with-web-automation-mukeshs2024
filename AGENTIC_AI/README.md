# Playwright Website Automation Tester

Automate website testing using [Playwright](https://playwright.dev/python/) and Python. This script launches a real browser, navigates to a target URL, and runs assertions to validate page behavior.

---

## Project Structure

```
archive/
├── main.py               # Main test script
├── requirements.txt      # Python dependencies
├── .gitignore            # Files excluded from Git
└── README.md             # This file
```

---

## Prerequisites

- Python 3.8 or higher
- pip (Python package manager)

Check your Python version:
```bash
python --version
```

---

## Installation

### 1. Clone or download the project

```bash
git clone <your-repo-url>
cd archive
```

### 2. (Optional) Create a virtual environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python -m venv venv
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Install Playwright browsers

```bash
playwright install chromium
```

> To install all browsers (Chromium, Firefox, WebKit):
> ```bash
> playwright install
> ```

---

## How to Run

### 1. Set your target URL

Open `main.py` and update the `TARGET_URL`:

```python
TARGET_URL = "https://your-website.com"  # Replace this
```

### 2. Run the script

```bash
python main.py
```

### Expected Output

```
Navigating to https://your-website.com
✅ Page title: Your Website Title
✅ Page loaded with status: 200
✅ Page body is visible
✅ All tests passed!
```

---

## What It Tests

| Test | Description |
|------|-------------|
| Page Title | Asserts the page has a non-empty title |
| HTTP Status | Asserts the response status code is less than 400 |
| Body Visibility | Asserts the page body element is visible |

---

## Customization

### Run in headless mode (no browser window)

In `main.py`, change:
```python
browser = await p.chromium.launch(headless=False)
```
to:
```python
browser = await p.chromium.launch(headless=True)
```

### Test a login form

```python
await page.fill("#username", "your_username")
await page.fill("#password", "your_password")
await page.click("button[type='submit']")
await expect(page).to_have_url("https://your-website.com/dashboard")
```

### Test navigation links

```python
await page.click("a[href='/about']")
await expect(page).to_have_url("https://your-website.com/about")
print(f"✅ Navigated to: {page.url}")
```

### Take a screenshot

```python
await page.screenshot(path="screenshot.png")
```

### Use a different browser

```python
browser = await p.firefox.launch()   # Firefox
browser = await p.webkit.launch()    # Safari (WebKit)
```

---

## Troubleshooting

**`playwright: command not found`**
Make sure Playwright is installed and your virtual environment is activated:
```bash
pip install playwright
playwright install chromium
```

**`ModuleNotFoundError: No module named 'playwright'`**
Run:
```bash
pip install -r requirements.txt
```

**Browser window does not open**
Set `headless=False` in `main.py` and make sure you're not running in a headless server environment (like SSH without display).

---

## Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| playwright | >=1.40.0 | Browser automation |

---

## License

MIT License — free to use, modify, and distribute.
