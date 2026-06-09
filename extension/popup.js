const BACKEND_URL = "http://localhost:8000/compare";

const SITE_CONFIG = {
  "Amazon":   { icon: "🛒" },
  "Flipkart": { icon: "🛍️" },
};

document.addEventListener("DOMContentLoaded", () => {
  chrome.tabs.query({ active: true, currentWindow: true }, (tabs) => {
    const tab = tabs[0];
    if (!tab) return;
    chrome.tabs.sendMessage(tab.id, { action: "getProductName" }, (response) => {
      if (chrome.runtime.lastError) return;
      if (response && response.productName) {
        document.getElementById("product-input").value = response.productName;
      }
    });
  });
});

document.getElementById("search-btn").addEventListener("click", startSearch);
document.getElementById("product-input").addEventListener("keydown", (e) => {
  if (e.key === "Enter") startSearch();
});

async function startSearch() {
  const productName = document.getElementById("product-input").value.trim();
  if (!productName) {
    setStatus("⚠️ Please enter a product name.");
    return;
  }
  setLoading(true);
  setStatus("Comparing prices on Amazon & Flipkart...", true);
  document.getElementById("results").innerHTML = "";

  try {
    const response = await fetch(BACKEND_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ product_name: productName }),
    });
    if (!response.ok) throw new Error(`Server error: ${response.status}`);
    const data = await response.json();
    displayResults(data.results);
    setStatus(`Prices found for "${productName.substring(0, 30)}..."`);
  } catch (err) {
    setStatus("❌ Backend not reachable. Is it running?");
    document.getElementById("results").innerHTML = `
      <div class="error-msg">
        <div class="icon">🔌</div>
        <div>Run <strong>uvicorn main:app</strong><br>in your backend terminal.</div>
      </div>`;
  } finally {
    setLoading(false);
  }
}

function displayResults(results) {
  const container = document.getElementById("results");
  if (!results || results.length === 0) {
    container.innerHTML = `<div class="error-msg"><div class="icon">😕</div><div>No results found.</div></div>`;
    return;
  }

  // Find best (lowest) price
  const valid = results
    .map(r => ({ ...r, num: parseFloat((r.price || "").replace(/,/g, "")) }))
    .filter(r => !isNaN(r.num) && r.num > 0);
  const minPrice = valid.length > 0 ? Math.min(...valid.map(r => r.num)) : null;

  container.innerHTML = "";
  results.forEach(result => {
    const config = SITE_CONFIG[result.site] || { icon: "🏪" };
    const num = parseFloat((result.price || "").replace(/,/g, ""));
    const isBest = minPrice !== null && num === minPrice;
    const priceDisplay = result.price && result.price !== "N/A" ? `₹${result.price}` : result.price || "N/A";

    const card = document.createElement("a");
    card.className = "result-card" + (isBest ? " best" : "");
    card.href = result.link || "#";
    card.target = "_blank";
    card.rel = "noopener noreferrer";
    card.innerHTML = `
      <div class="site-info">
        <div class="site-icon">${config.icon}</div>
        <div>
          <div class="site-name">${result.site}</div>
          <div class="site-sub">Click to open product</div>
        </div>
      </div>
      <div class="price-info">
        <div class="price">${priceDisplay}</div>
        <div class="badge">BEST PRICE</div>
      </div>`;
    container.appendChild(card);
  });
}

function setLoading(on) {
  document.getElementById("search-btn").disabled = on;
  document.getElementById("spinner").style.display = on ? "block" : "none";
}
function setStatus(msg) {
  document.getElementById("status-text").textContent = msg;
}
