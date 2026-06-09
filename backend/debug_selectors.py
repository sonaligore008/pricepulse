from playwright.sync_api import sync_playwright
import re
 
def dump(page, site):
    print(f"\n--- {site} (title: {page.title()[:60]}) ---")
    anchors = page.query_selector_all("a[href]")
    found_links = 0
    for a in anchors:
        href = a.get_attribute("href") or ""
        txt = a.inner_text().strip()[:50]
        if any(k in href.lower() for k in ['iphone','apple','mobile','smartphone','17-pro']):
            if 'case' not in href.lower() and 'cover' not in href.lower() and 'accessory' not in href.lower():
                print(f"  LINK: '{txt}' → {href[:80]}")
                found_links += 1
                if found_links >= 5: break
 
    all_els = page.query_selector_all("*")
    found_prices = 0
    for el in all_els:
        try:
            txt = el.inner_text().strip()
            if re.match(r'^[₹][\d,]{5,}', txt) or re.match(r'^[\d,]{6,}$', txt):
                cls = el.get_attribute("class") or ""
                tag = el.evaluate("e => e.tagName")
                print(f"  PRICE: <{tag} class='{cls[:70]}'> → '{txt[:30]}'")
                found_prices += 1
                if found_prices >= 5: break
        except: pass
 
with sync_playwright() as p:
    browser = p.chromium.launch(headless=False)
    ctx = browser.new_context(user_agent="Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36")
 
    # Vijay Sales - try different URL patterns
    for url in [
        "https://www.vijaysales.com/iphone-17-pro-max",
        "https://www.vijaysales.com/search?q=iphone+17+pro+max",
        "https://www.vijaysales.com/c/iphones?q=iphone+17+pro+max",
    ]:
        pg = ctx.new_page()
        pg.goto(url, wait_until="domcontentloaded", timeout=15000)
        pg.wait_for_timeout(3000)
        title = pg.title()
        print(f"\nVijay Sales URL: {url}")
        print(f"Title: {title[:60]}")
        if "404" not in title and "error" not in title.lower():
            dump(pg, "VIJAY SALES - " + url.split("/")[-1])
            break
 
    # Tata CLiQ - search only for the phone, filter out accessories
    pg2 = ctx.new_page()
    pg2.goto("https://www.tatacliq.com/search/?searchCategory=all&text=apple+iphone+17+pro+max+512gb", wait_until="domcontentloaded")
    pg2.wait_for_timeout(5000)
    dump(pg2, "TATA CLIQ")
 
    # Poorvika - bonus site
    pg3 = ctx.new_page()
    pg3.goto("https://www.poorvika.com/catalogsearch/result/?q=iphone+17+pro+max", wait_until="domcontentloaded")
    pg3.wait_for_timeout(4000)
    dump(pg3, "POORVIKA")
 
    browser.close()
    print("\nDone!")
 