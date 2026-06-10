# ⚡ Price Pulse — Chrome Extension Price Comparator

A Chrome Extension that compares product prices across **Amazon** and **Flipkart** in real time. Open any product page, click the extension, and instantly see which platform offers the better deal.

---

## 📸 Result After Comparing Prices

![Result](Screenshots/Image5.png)

---

## 🚀 Features

* **One-click comparison** — Compare prices directly from any Amazon or Flipkart product page.
* **Auto product detection** — Reads the product name directly from the webpage.
* **Parallel scraping** — Searches both platforms simultaneously.
* **Best Price Badge** — Highlights the cheaper option automatically.
* **Direct product links** — Open the product page directly from the results.
* **Smart title cleaning** — Removes marketing noise from product names.
* **Retry logic** — Handles Amazon rate-limiting with automatic retries.

---

## 🛠️ Tech Stack

| Layer            | Technology                     |
| ---------------- | ------------------------------ |
| Chrome Extension | HTML, CSS, JavaScript          |
| Backend API      | Python, FastAPI                |
| Web Scraping     | Playwright (Headless Chromium) |
| Concurrency      | ThreadPoolExecutor             |

---

## 📁 Project Structure

```text
price-pulse/
│
├── backend/
│   ├── main.py
│   ├── scraper.py
│   └── requirements.txt
│
├── extension/
│   ├── manifest.json
│   ├── popup.html
│   ├── popup.js
│   └── content.js
│
├── Screenshots/
│   ├── Image1.png
│   ├── Image2.png
│   ├── Image3.png
│   ├── Image4.png
│   └── Image5.png
│
└── README.md
```

---

## ⚙️ Setup & Installation

### Prerequisites

* Python 3.10+
* Google Chrome
* Git

### Clone the Repository

```bash
git clone https://github.com/sonaligore008/price.pulse_extension.git
cd price-pulse
```

### Install Dependencies

```bash
cd backend

pip install fastapi uvicorn playwright

playwright install chromium
```

### Start the Backend Server

```bash
uvicorn main:app --reload
```

You should see:

```text
INFO: Uvicorn running on http://127.0.0.1:8000
INFO: Application startup complete.
```

Keep this terminal running while using the extension.

### Load the Extension in Chrome

1. Open `chrome://extensions`
2. Enable **Developer Mode**
3. Click **Load unpacked**
4. Select the `extension` folder
5. Pin **Price Pulse** to the Chrome toolbar

---

## 🧪 How to Use

1. Start the backend server.
2. Open any product page on Amazon or Flipkart.
3. Click the **⚡ Price Pulse** extension icon.
4. The product name will be automatically detected.
5. Click **Compare**.
6. View prices from both platforms.
7. Click any result to open the product directly.

---

## 🔧 How It Works

### Step 1: Product Detection

The extension reads the product title directly from the current Amazon or Flipkart page using `content.js`.

### Step 2: Backend Request

The detected product name is sent to the FastAPI backend through a POST request.

### Step 3: Product Name Cleaning

The backend removes unnecessary marketing keywords and normalizes the title for accurate matching.

### Step 4: Parallel Scraping

Two Playwright browsers launch simultaneously:

* Amazon Scraper
* Flipkart Scraper

### Step 5: Price Extraction

Both scrapers search for the product and extract live pricing information.

### Step 6: Result Comparison

The backend compares prices, identifies the cheaper option, and returns the results.

### Step 7: Display Results

The extension popup displays both prices and highlights the **BEST PRICE** automatically.

---

## 📸 Screenshots

### Step 1: Open Product Page

Open an Amazon or Flipkart product page after installing the extension.

![Step 1](Screenshots/Image1.png)

### Step 2: Open Extensions Menu

Click the Chrome Extensions (Puzzle) icon.

![Step 2](Screenshots/Image2.png)

### Step 3: Select Price Pulse

Click the **Price Pulse** extension.

![Step 3](Screenshots/Image3.png)

### Step 4: Compare Prices

Click the **Compare** button.

![Step 4](Screenshots/Image4.png)

### Step 5: View Results

See prices from both platforms and open any product directly by clicking its card.

![Step 5](Screenshots/Image5.png)

---

## ⚠️ Known Limitations

* Backend must run locally before using the extension.
* Amazon may occasionally block headless browsers.
* Scraping can take 15–25 seconds due to page loading.
* Flipkart occasionally changes CSS selectors, requiring updates.

---

## 🔮 Future Enhancements

* Price History Tracking
* Price Drop Alerts
* Email & Browser Notifications
* Faster API-Based Searches
* Cloud Deployment (Railway/Render)
* Support for More E-commerce Platforms
* Automatic Backend Startup

---

## 🤝 Contributing

Contributions are welcome.

1. Fork the repository.
2. Create a feature branch.
3. Commit your changes.
4. Open a Pull Request.

---

## 📄 License

This project is developed for educational and learning purposes.

---

## 👨‍💻 Author

**Sonali Gore**