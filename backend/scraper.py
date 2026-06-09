import re
import time
import asyncio
import concurrent.futures
from playwright.sync_api import sync_playwright

def clean_price(text: str) -> str:
    if not text:
        return "N/A"
    text = text.replace("\u20b9", "").replace("₹", "").strip()
    match = re.search(r"[\d,]+", text)
    return match.group() if match else "N/A"

def clean_product_name(name: str) -> str:
    noise = [
        r'\(.*?\)', r'\[.*?\]',
        r'with Promotion.*', r'A\d+\s*Pro\s*Chip.*',
        r'Best Battery.*', r'Pro Fusion.*',
        r'\d+\.\d+\s*cm.*', r'Display.*',
        r'Featuring.*', r',\s*\d{4}\s*Model.*',
    ]
    result = name
    for pattern in noise:
        result = re.sub(pattern, '', result, flags=re.IGNORECASE)
    result = re.sub(r'\s+', ' ', result).strip().rstrip(':,').strip()
    if len(result) > 50:
        result = result[:50].rsplit(' ', 1)[0]
    print(f"[Cleaner] '{name[:50]}' → '{result}'")
    return result

def make_context(p):
    browser = p.chromium.launch(
        headless=True,
        args=["--no-sandbox", "--disable-dev-shm-usage",
              "--disable-blink-features=AutomationControlled"]
    )
    context = browser.new_context(
        user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36",
        viewport={"width": 1280, "height": 800},
        extra_http_headers={"Accept-Language": "en-IN,en;q=0.9"}
    )
    return browser, context

# ── AMAZON ────────────────────────────────────────────────────────────────────
def scrape_amazon(product_name: str) -> dict:
    for attempt in range(3):
        try:
            if attempt > 0:
                time.sleep(2 * attempt)
                print(f"[Amazon] Retry {attempt+1}...")
            with sync_playwright() as p:
                browser, context = make_context(p)
                page = context.new_page()
                query = product_name.replace(" ", "+")
                url = f"https://www.amazon.in/s?k={query}"
                print(f"[Amazon] Searching: {url}")
                page.goto(url, timeout=30000, wait_until="domcontentloaded")
                page.wait_for_timeout(3000)

                link_el = None
                for sel in ["a[href*='/dp/']", "a[href*='/gp/product/']"]:
                    link_el = page.query_selector(sel)
                    if link_el:
                        break

                if not link_el:
                    browser.close()
                    continue

                href = link_el.get_attribute("href") or ""
                product_url = "https://www.amazon.in" + href if href.startswith("/") else href
                product_url = product_url.split("?")[0] if "/dp/" in product_url else product_url
                print(f"[Amazon] Product page: {product_url[:70]}")

                page.goto(product_url, timeout=30000, wait_until="domcontentloaded")
                page.wait_for_timeout(2500)

                price_text = ""
                for sel in [
                    ".a-price .a-offscreen",
                    "#corePriceDisplay_desktop_feature_div .a-price .a-offscreen",
                    ".priceToPay .a-offscreen",
                    "#priceblock_ourprice",
                    "span.a-price-whole",
                ]:
                    el = page.query_selector(sel)
                    if el:
                        t = el.inner_text().strip()
                        if t and any(c.isdigit() for c in t):
                            price_text = t
                            print(f"[Amazon] ✓ Price: '{price_text}'")
                            break

                browser.close()
                if price_text:
                    return {"site": "Amazon", "price": clean_price(price_text), "link": product_url}
                continue

        except Exception as e:
            print(f"[Amazon] ERROR attempt {attempt+1}: {e}")

    return {"site": "Amazon", "price": "N/A", "link": "https://www.amazon.in"}


# ── FLIPKART ──────────────────────────────────────────────────────────────────
def scrape_flipkart(product_name: str) -> dict:
    try:
        with sync_playwright() as p:
            browser, context = make_context(p)
            page = context.new_page()
            query = product_name.replace(" ", "%20")
            url = f"https://www.flipkart.com/search?q={query}"
            print(f"[Flipkart] Searching: {url}")
            page.goto(url, timeout=30000, wait_until="domcontentloaded")
            page.wait_for_timeout(3000)

            try:
                btn = page.query_selector("button._2KpZ6l")
                if btn:
                    btn.click()
                    page.wait_for_timeout(500)
            except Exception:
                pass

            link_el = page.query_selector("a[href*='/p/itm']")
            if not link_el:
                for sel in ["a._1fQZEK", "a.s1Q9rs", "a.CGtC98", "a[href*='/p/']"]:
                    link_el = page.query_selector(sel)
                    if link_el:
                        break

            if not link_el:
                browser.close()
                return {"site": "Flipkart", "price": "Not found", "link": url}

            href = link_el.get_attribute("href") or ""
            product_url = "https://www.flipkart.com" + href if href.startswith("/") else href
            print(f"[Flipkart] Product page: {product_url[:70]}")

            page.goto(product_url, timeout=30000, wait_until="domcontentloaded")
            page.wait_for_timeout(2000)

            price_text = ""
            for sel in [
                "div.v1zwn21l.v1zwn20",   # confirmed selling price June 2026
                "div.v1zwn21m.v1zwn21",   # MRP fallback
                "div.Nx9bqj", "div._30jeq3",
                "div._16Jk6d", "div.UOCQB1",
            ]:
                el = page.query_selector(sel)
                if el:
                    t = el.inner_text().strip()
                    if t and any(c.isdigit() for c in t):
                        price_text = t
                        print(f"[Flipkart] ✓ Price: '{price_text}'")
                        break

            browser.close()
            return {"site": "Flipkart", "price": clean_price(price_text) or "N/A", "link": product_url}

    except Exception as e:
        print(f"[Flipkart] ERROR: {e}")
        return {"site": "Flipkart", "price": "Error", "link": "https://www.flipkart.com"}


# ── Entry point ───────────────────────────────────────────────────────────────
async def scrape_all_sites(product_name: str) -> list:
    short_name = clean_product_name(product_name)
    print(f"\n{'='*50}\nScraping: {short_name}\n{'='*50}")
    loop = asyncio.get_event_loop()
    with concurrent.futures.ThreadPoolExecutor(max_workers=2) as executor:
        futures = [
            loop.run_in_executor(executor, scrape_amazon,   short_name),
            loop.run_in_executor(executor, scrape_flipkart, short_name),
        ]
        results = await asyncio.gather(*futures)
    print(f"\nDone: {list(results)}")
    return list(results)
