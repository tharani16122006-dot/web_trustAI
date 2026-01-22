async function analyze() {
  const url = document.getElementById("urlInput").value;

  const res = await fetch("http://127.0.0.1:5000/analyze", {
    method: "POST",
    headers: {"Content-Type": "application/json"},
    body: JSON.stringify({url})
  });

  const data = await res.json();

  document.getElementById("riskValue").innerText = data.risk + "%";
  document.getElementById("status").innerText = data.status + " WEBSITE";

  document.querySelector(".circle").style.background =
    `conic-gradient(
      ${data.status === "SAFE" ? "#00ff88" : "#ff5252"} ${data.risk * 3.6}deg,
      #222 ${data.risk * 3.6}deg
    )`;

  let explanationHTML = "<h3>AI Explanation</h3><ul>";
  data.explanation.forEach(e => {
    explanationHTML += `<li>${e}</li>`;
  });
  explanationHTML += "</ul>";

  document.getElementById("explanation").innerHTML = explanationHTML;
}