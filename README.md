⚡ Price Pulse — Chrome Extension Price Comparator
A Chrome extension that compares product prices across Amazon and Flipkart in real time. Open any product page, click the extension, and instantly see which platform offers the better deal.


### Result after Comparing Prices
![Result ](Screenshots/Image5.png)


🚀 Features
One-click comparison — click the extension on any Amazon or Flipkart product page
Auto product detection — reads the product name directly from the page
Parallel scraping — searches both sites simultaneously, not one by one
Best price badge — highlights the cheaper option automatically
Direct links — click any result to open that product page directly
Smart name cleaner — strips marketing noise from titles to improve search accuracy
Retry logic — handles Amazon rate limiting with automatic retries

🛠️ Tech Stack
LayerTechnologyChrome ExtensionHTML, CSS, JavaScriptBackend APIPython, FastAPIWeb ScrapingPlaywright (headless Chromium)ConcurrencyThreadPoolExecutor (parallel scraping)
📁 Project Structure
price-pulse/
├── backend/
│   ├── main.py          # FastAPI server — receives requests, returns prices
│   ├── scraper.py       # Playwright scrapers for Amazon and Flipkart
│   └── requirements.txt # Python dependencies
└── extension/
├── manifest.json    # Chrome extension config
├── popup.html       # Popup window UI
├── popup.js         # Button logic and API calls
└── content.js       # Reads product name from the current page
⚙️ Setup & Installation
Prerequisites
Python 3.10+
Google Chrome browser

Git
Clone the repository
git clone https://github.com/shivprasad000/Price-Pulse
cd price-pulse

Install Python dependencies
bashcd backend
pip install fastapi uvicorn playwright
playwright install chromium

Start the backend server
bashuvicorn main:app --reload
You should see:
INFO: Uvicorn running on http://127.0.0.1:8000
INFO: Application startup complete.
Keep this terminal open while using the extension.

Load the extension in Chrome
Open Chrome and go to chrome://extensions
Enable Developer mode (top right toggle)
Click Load unpacked
Select the extension folder from this project
Pin the Price Pulse extension to your toolbar

🧪 How to Use
Make sure the backend is running (uvicorn main:app --reload)
Go to any product page on Amazon.in or Flipkart.com
Click the ⚡ Price Pulse icon in your Chrome toolbar
The product name auto-fills from the page
Click Compare
See prices from both platforms with the BEST PRICE badge on the cheaper one
Click any card to open that product directly

🔧 How It Works
User clicks Compare
↓
Extension reads product name from page DOM (content.js)
↓
HTTP POST to FastAPI backend → /compare
↓
Backend cleans product name (removes marketing noise)
↓
2 parallel Playwright browsers launch simultaneously
↓
Amazon scraper:                    Flipkart scraper:
Search page → product page         Search page → product page
Extract price                       Extract price
↓                                   ↓
Results combined into JSON
↓
Popup displays prices + best badge

📸 Screenshots/Steps

Step 1: Open the E-commerce website and your product in chrome browser after installing Extension.
![Step 1](Screenshots/Image1.png)

Step 2:Click on the Extenssion button(puzzle)
![Step 2](Screenshots/Image2.png)

Step 3:Click on Price Pulse option
![Step 3](Screenshots/Image3.png)

Step 4:Click on Compare
![Step 4](Screenshots/Image4.png)

Step 5:You Will see the Result and if you want to go on that particular website then just click the website option.
![Step 4](Screenshots/Image5.png)


⚠️ Known Limitations
Backend must run locally — the Python server needs to be running before using the extension
Amazon inconsistency — Amazon occasionally blocks headless browsers; retry logic handles this but may sometimes return N/A
Slow response — scraping 2 sites takes 15–25 seconds due to full page loads
Flipkart CSS selectors — Flipkart periodically changes their class names, which may require selector updates

🔮 Future Enhancements
Price history graph (store prices in SQLite over time)
Price drop alerts via email or notification
Faster scraping using site search APIs instead of full page loads
Deploy backend to cloud (Railway/Render) so no local setup is needed
Support more platforms (Tata CLiQ, Vijay Sales)
Auto-start backend without opening a terminal

🤝 Contributing
Pull requests are welcome. For major changes, please open an issue first to discuss what you would like to change.
📄 License
This project is developed for educational and learning purposes.
👨‍💻 Author
Shivprasad Baraskar
