// PHISHING CHECK - Check current URL with Backend ML Model
let currentUrl = window.location.href;

fetch("http://localhost:5000/api/check-url", {
  method: "POST",
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify({ url: currentUrl })
})
.then(res => res.json())
.then(data => {
  if (data.result === "PHISHING") {
    // Show Red Warning Page if phishing detected
    document.body.innerHTML = `
      <div style="text-align:center; padding:100px; font-family:Arial;">
        <h1 style="color:red;">⚠️ WARNING: This Site May Be Unsafe</h1>
        <p>RAKSHAK 360 detected this site as PHISHING.</p>
        <button onclick="history.back()">Go Back - Safe Option</button>
      </div>
    `;
  }
});