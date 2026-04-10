const API_URL = window.API_URL || "http://localhost:8000";

document.getElementById("apiUrl").textContent = API_URL;

// Tab management
document.querySelectorAll(".tab-btn").forEach(btn => {
    btn.addEventListener("click", (e) => {
        const tabName = e.target.dataset.tab;
        switchTab(tabName);
    });
});

function switchTab(tabName) {
    document.querySelectorAll(".tab-content").forEach(tab => {
        tab.classList.remove("active");
    });
    document.querySelectorAll(".tab-btn").forEach(btn => {
        btn.classList.remove("active");
    });
    
    document.getElementById(tabName).classList.add("active");
    document.querySelector(`[data-tab="${tabName}"]`).classList.add("active");
}

// Register Device
document.getElementById("registerForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    
    const data = {
        customer_id: document.getElementById("customerId").value,
        imei: document.getElementById("imei").value,
        email: document.getElementById("email").value,
        phone: document.getElementById("phone").value,
        device_name: document.getElementById("deviceName").value
    };
    
    try {
        const response = await fetch(`${API_URL}/api/device/register`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        showResult("registerResult", result, response.ok ? "success" : "error");
        
        if (response.ok) {
            document.getElementById("registerForm").reset();
            document.getElementById("txDeviceHash").value = result.device_hash;
        }
    } catch (error) {
        showResult("registerResult", { error: error.message }, "error");
    }
});

// Check Transaction
document.getElementById("transactionForm").addEventListener("submit", async (e) => {
    e.preventDefault();
    
    const data = {
        customer_id: document.getElementById("txCustomerId").value,
        device_hash: document.getElementById("txDeviceHash").value,
        amount: parseFloat(document.getElementById("txAmount").value),
        screen_share: document.getElementById("txScreenShare").checked,
        call_count: parseInt(document.getElementById("txCallCount").value) || 0
    };
    
    try {
        const response = await fetch(`${API_URL}/api/transaction/check`, {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify(data)
        });
        
        const result = await response.json();
        const resultBox = document.getElementById("transactionResult");
        
        resultBox.innerHTML = `
            <h3>Transaction Decision</h3>
            <div class="decision-badge ${result.decision}">
                ${result.decision} (Risk Score: ${result.risk_score}/500)
            </div>
            <p><strong>Reason:</strong> ${result.reason}</p>
            <p><strong>Details:</strong></p>
            <pre>${JSON.stringify(result.details, null, 2)}</pre>
        `;
        
        resultBox.className = "result-box show " + (result.decision === "APPROVE" ? "success" : result.decision === "BLOCK" ? "error" : "warning");
    } catch (error) {
        showResult("transactionResult", { error: error.message }, "error");
    }
});

// Load Transaction History
async function loadHistory() {
    const customerId = document.getElementById("historyCustomerId").value;
    
    if (!customerId) {
        alert("Please enter Customer ID");
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/api/transaction/history/${customerId}`);
        const result = await response.json();
        
        const resultBox = document.getElementById("historyResult");
        
        if (result.transactions && result.transactions.length > 0) {
            let html = `<h3>Transaction History (${result.total})</h3><table style="width:100%; border-collapse: collapse;">
                <tr style="background: #f0f0f0; border-bottom: 2px solid #ddd;">
                    <th style="padding: 10px; text-align: left;">ID</th>
                    <th style="padding: 10px; text-align: left;">Amount</th>
                    <th style="padding: 10px; text-align: left;">Decision</th>
                    <th style="padding: 10px; text-align: left;">Risk Score</th>
                    <th style="padding: 10px; text-align: left;">Date</th>
                </tr>`;
            
            result.transactions.forEach(t => {
                html += `<tr style="border-bottom: 1px solid #ddd;">
                    <td style="padding: 10px;">${t.id}</td>
                    <td style="padding: 10px;">$${t.amount.toFixed(2)}</td>
                    <td style="padding: 10px; font-weight: bold; color: ${t.decision === 'APPROVE' ? 'green' : t.decision === 'BLOCK' ? 'red' : 'orange'};">${t.decision}</td>
                    <td style="padding: 10px;">${t.risk_score}</td>
                    <td style="padding: 10px;">${new Date(t.created_at).toLocaleString()}</td>
                </tr>`;
            });
            
            html += "</table>";
            resultBox.innerHTML = html;
            resultBox.className = "result-box show info";
        } else {
            resultBox.innerHTML = "<p>No transactions found.</p>";
            resultBox.className = "result-box show info";
        }
    } catch (error) {
        showResult("historyResult", { error: error.message }, "error");
    }
}

// Load Full Blockchain Ledger
async function loadFullLedger() {
    try {
        const response = await fetch(`${API_URL}/api/blockchain/ledger`);
        const result = await response.json();
        
        const resultBox = document.getElementById("blockchainResult");
        resultBox.innerHTML = `<h3>Full Blockchain Ledger (${result.total_entries} entries)</h3><pre>${JSON.stringify(result.entries.slice(-10), null, 2)}</pre><p style="color: #666;">Showing last 10 entries. Full ledger has ${result.total_entries} entries.</p>`;
        resultBox.className = "result-box show info";
    } catch (error) {
        showResult("blockchainResult", { error: error.message }, "error");
    }
}

// Load Device History
async function loadDeviceHistory() {
    const deviceHash = document.getElementById("blockchainDeviceHash").value;
    
    if (!deviceHash) {
        alert("Please enter Device Hash");
        return;
    }
    
    try {
        const response = await fetch(`${API_URL}/api/blockchain/history/${deviceHash}`);
        const result = await response.json();
        
        const resultBox = document.getElementById("blockchainResult");
        resultBox.innerHTML = `<h3>Device History (${result.total_entries} entries)</h3><pre>${JSON.stringify(result.entries, null, 2)}</pre>`;
        resultBox.className = "result-box show info";
    } catch (error) {
        showResult("blockchainResult", { error: error.message }, "error");
    }
}

function showResult(elementId, data, type) {
    const element = document.getElementById(elementId);
    element.className = `result-box show ${type}`;
    element.innerHTML = `<pre>${JSON.stringify(data, null, 2)}</pre>`;
}

// Health Check
async function checkHealthStatus() {
    try {
        const response = await fetch(`${API_URL}/health`);
        if (response.ok) {
            document.getElementById("apiStatus").textContent = "✅ Connected";
            document.getElementById("apiStatus").style.color = "green";
        } else {
            throw new Error("API returned non-200 status");
        }
    } catch (error) {
        document.getElementById("apiStatus").textContent = "❌ Disconnected";
        document.getElementById("apiStatus").style.color = "red";
    }
}

// Check health on load
checkHealthStatus();
setInterval(checkHealthStatus, 5000);
