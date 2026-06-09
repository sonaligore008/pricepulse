// This script runs on Amazon, Flipkart, Croma pages automatically.
// When popup.js asks "what is the product name?", this script reads
// the page title and sends it back.

chrome.runtime.onMessage.addListener((request, sender, sendResponse) => {
  if (request.action === "getProductName") {
    let productName = "";

    // Try to get specific product title element
    const selectors = [
      // Amazon
      "#productTitle",
      // Flipkart
      "h1.yhB1nd span",
      ".B_NuCI",
      // Croma
      "h1.pdp-title",
      // Generic fallback
      "h1",
    ];

    for (const selector of selectors) {
      const el = document.querySelector(selector);
      if (el && el.innerText.trim().length > 5) {
        productName = el.innerText.trim().substring(0, 100); // limit to 100 chars
        break;
      }
    }

    // If still empty, use the page title
    if (!productName) {
      productName = document.title.replace(/- Amazon.in|Flipkart|Croma/gi, "").trim();
    }

    sendResponse({ productName });
  }
  return true; // keep message channel open for async
});
