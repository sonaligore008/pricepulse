# ⚡ Price Pulse — Complete Setup Guide (Windows)

## Project Structure
```
price-pulse/
├── backend/
│   ├── main.py          ← FastAPI server
│   ├── scraper.py       ← Scrapes Amazon, Flipkart, Croma
│   └── requirements.txt ← Python packages needed
└── extension/
    ├── manifest.json    ← Chrome extension config
    ├── popup.html       ← The popup window UI
    ├── popup.js         ← Button logic + API call
    └── content.js       ← Reads product name from webpage
```

---

## STEP 1 — Open the project in VS Code

1. Download and extract the `price-pulse` folder anywhere (e.g. Desktop)
2. Open VS Code
3. Click **File → Open Folder** → select the `price-pulse` folder
4. You'll see both `backend` and `extension` folders in the sidebar

---

## STEP 2 — Install Python packages

1. In VS Code, open a terminal: press **Ctrl + `** (backtick key)
2. Navigate into the backend folder:
   ```
   cd backend
   ```
3. Install the required packages:
   ```
   pip install fastapi uvicorn playwright
   ```
4. Install Playwright browsers (this downloads Chromium — ~200MB):
   ```
   playwright install chromium
   ```
   Wait for it to finish downloading. You'll see "Chromium downloaded" when done.

---

## STEP 3 — Start the backend server

Still inside the `backend` folder in the terminal, run:
```
uvicorn main:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000 (Press CTRL+C to quit)
INFO:     Started reloader process
```

✅ Your backend is now running! Open your browser and go to:
**http://localhost:8000** — you should see: `{"message":"Price Pulse backend is running!"}`

**Keep this terminal open** while using the extension. The server must stay running.

---

## STEP 4 — Test the backend (without extension)

Open your browser and go to:
**http://localhost:8000/docs**

This opens a built-in test page (Swagger UI). You can:
1. Click on **POST /compare**
2. Click **Try it out**
3. Enter: `{"product_name": "iPhone 17 Pro Max 256GB"}`
4. Click **Execute**
5. See the prices returned in JSON

This is basically what the extension does automatically!

---

## STEP 5 — Load the extension in Chrome

1. Open Chrome browser
2. Go to: **chrome://extensions**
3. Turn ON **Developer mode** (toggle in top-right corner)
4. Click **Load unpacked**
5. Select the `extension` folder (not `backend`, not `price-pulse` — specifically `extension`)
6. You'll see "Price Pulse" appear in your extensions list

---

## STEP 6 — Use Price Pulse!

1. Go to any Amazon/Flipkart/Croma product page  
   e.g. https://www.amazon.in and search for "iPhone 17 Pro Max"
2. Open the product page
3. Click the ⚡ Price Pulse icon in your Chrome toolbar
   (If you don't see it, click the puzzle piece icon 🧩 and pin Price Pulse)
4. The product name auto-fills from the page
5. Click **Compare**
6. In ~10-15 seconds you'll see prices from all 3 sites with links!

---

## Troubleshooting

| Problem | Solution |
|---|---|
| "Could not connect" in popup | Make sure `uvicorn main:app` is still running in terminal |
| No price found for a site | That site may have changed its HTML — normal for scrapers |
| Playwright error on install | Run terminal as Administrator and retry `playwright install chromium` |
| Extension not showing | Make sure you loaded the `extension` folder, not `price-pulse` |
| Prices take too long | Normal — scraping 3 sites takes 10-20 seconds |

---

## Icons (optional)

Create a folder called `icons` inside the `extension` folder.
Add 3 PNG images named: `icon16.png`, `icon48.png`, `icon128.png`
(Any lightning bolt or price tag icon works — you can use free icons from flaticon.com)

If you skip this step, Chrome will show a default grey icon — extension still works fine.

---

## Notes

- The backend runs **locally on your PC** — no hosting needed while developing
- The extension talks to `http://localhost:8000` — both must be running at the same time
- Scrapers may occasionally fail if Amazon/Flipkart change their website HTML
  (this is normal for all price comparison tools — just update the CSS selectors in scraper.py)
