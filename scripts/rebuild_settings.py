import re

def rebuild_settings(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Add CSS for settings layout if not present
    settings_css = """/* =====================================================================
   COMMERCIAL SETTINGS & HARDWARE MANAGEMENT CONSOLE
   ===================================================================== */
.settings-section-card {
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 12px;
  padding: 20px;
  margin-bottom: 18px;
  box-shadow: 0 1px 3px rgba(0,0,0,0.03);
}
.settings-section-title {
  font-size: 15px;
  font-weight: 700;
  color: #0f172a;
  margin: 0 0 14px 0;
  display: flex;
  align-items: center;
  gap: 8px;
  border-bottom: 1px solid #f1f5f9;
  padding-bottom: 10px;
}
.settings-form-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
  gap: 14px 18px;
}
.settings-field {
  display: flex;
  flex-direction: column;
  gap: 5px;
}
.settings-field label {
  font-size: 13px;
  font-weight: 600;
  color: #334155;
}
.settings-field input, .settings-field select {
  padding: 8px 12px;
  font-size: 14px;
  border: 1px solid #cbd5e1;
  border-radius: 6px;
  background: #f8fafc;
  color: #0f172a;
}
.settings-field input:focus, .settings-field select:focus {
  background: #ffffff;
  border-color: #2563eb;
  outline: none;
  box-shadow: 0 0 0 2px rgba(37,99,235,0.15);
}
.settings-checkbox-row {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 13px;
  font-weight: 600;
  color: #334155;
  cursor: pointer;
  margin-top: 6px;
}
.settings-action-btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 8px 14px;
  border-radius: 6px;
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  border: 1px solid #cbd5e1;
  background: #ffffff;
  color: #0f172a;
  transition: all 0.15s ease;
}
.settings-action-btn:hover {
  background: #f8fafc;
  border-color: #94a3b8;
}
.settings-action-btn.primary {
  background: #2563eb;
  color: #ffffff;
  border: none;
}
.settings-action-btn.primary:hover {
  background: #1d4ed8;
}
"""
    if "COMMERCIAL SETTINGS & HARDWARE MANAGEMENT CONSOLE" not in content:
        content = content.replace("</style>", settings_css + "\n</style>")

    # 2. Redesign the HTML for settingsViewCard
    # Locate settingsViewCard in content
    old_card_start = '<div class="pos-card" id="settingsViewCard" style="display:none;">'
    # Find up to the closing tag before aside
    pattern = r'<div class="pos-card" id="settingsViewCard" style="display:none;">[\s\S]*?</div>\s*</section>'

    new_settings_card = """<div class="pos-card" id="settingsViewCard" style="display:none; background:#f8fafc; border:none; box-shadow:none; padding:0;">
      <!-- Section 1: Store Profile & Branding -->
      <div class="settings-section-card">
        <h3 class="settings-section-title">
          <span>🏪</span> Store Profile &amp; Receipt Branding
        </h3>
        <div class="settings-form-grid">
          <div class="settings-field">
            <label for="shName">Store / Shop Name</label>
            <input class="txt" id="shName" type="text" placeholder="e.g. Murugan Kirana Stores">
          </div>
          <div class="settings-field">
            <label for="shPhone">Store WhatsApp / Phone</label>
            <input class="txt" id="shPhone" type="text" placeholder="e.g. +91 98765 43210">
          </div>
          <div class="settings-field">
            <label for="shAddr">Address / Landmark</label>
            <input class="txt" id="shAddr" type="text" placeholder="e.g. 14 Market St, Madurai">
          </div>
          <div class="settings-field">
            <label for="shGstin">GSTIN (Tax ID Number)</label>
            <input class="txt" id="shGstin" type="text" placeholder="e.g. 33AAAAA0000A1Z5">
          </div>
        </div>
        
        <div style="margin-top:14px; padding-top:12px; border-top:1px dashed #e2e8f0; display:flex; flex-direction:column; gap:8px;">
          <label class="settings-checkbox-row">
            <input type="checkbox" id="setLoyalty" checked>
            <span>⭐ Enable Customer WhatsApp Loyalty Rewards (customers earn points on billing &amp; credit)</span>
          </label>
          <label class="settings-checkbox-row">
            <input type="checkbox" id="setEnter" checked>
            <span>⚡ Press Enter key on keyboard to automatically bill the order</span>
          </label>
          <label class="settings-checkbox-row" style="display:none;">
            <input type="checkbox" id="setAi">
            <span>Use optional AI helper for unrecognized speech</span>
          </label>
          <input class="txt" id="setKey" type="password" style="display:none;">
          <input class="txt" id="setModel" type="text" style="display:none;">
        </div>
      </div>

      <!-- Section 2: Hardware & Thermal Printers -->
      <div class="settings-section-card">
        <h3 class="settings-section-title">
          <span>🖨️</span> Hardware &amp; Thermal Receipt Printers
        </h3>
        <div class="settings-form-grid">
          <div class="settings-field">
            <label>Printer Connectivity</label>
            <div style="display:flex; gap:8px; flex-wrap:wrap;">
              <button class="settings-action-btn" data-xact="ble">📡 Connect Bluetooth</button>
              <button class="settings-action-btn" data-xact="usb">🔌 Connect USB</button>
              <button class="settings-action-btn" data-xact="serial">📠 Serial POS</button>
            </div>
            <div id="xPrn" style="font-size:12px; color:#64748b; margin-top:4px;">No wireless printer connected (system PDF / browser print active).</div>
          </div>
          
          <div class="settings-field">
            <label for="xPaper">Paper Roll Width</label>
            <select id="xPaper" class="txt">
              <option value="384">58 mm (Standard 2-inch roll / Pocket printer)</option>
              <option value="576">80 mm (3-inch counter roll / Full invoice)</option>
            </select>
            <label class="settings-checkbox-row" style="margin-top:8px;">
              <input type="checkbox" id="xDr">
              <span>Automatically trigger cash drawer kick on cash collection</span>
            </label>
          </div>
        </div>
      </div>

      <!-- Section 3: Digital Payments & Dynamic UPI -->
      <div class="settings-section-card">
        <h3 class="settings-section-title">
          <span>📱</span> Digital Payments &amp; UPI Soundbox
        </h3>
        <div class="settings-form-grid">
          <div class="settings-field">
            <label for="xUpi">Store UPI ID (VPA)</label>
            <input class="txt" id="xUpi" placeholder="e.g. murugan.kirana@okaxis" value="murugan.kirana@okaxis">
            <span style="font-size:11px; color:#64748b;">Zero MDR transaction fees. Scannable via GPay, PhonePe, Paytm, CRED.</span>
          </div>
          
          <div class="settings-field">
            <label for="xLang">Voice &amp; Audio Feedback Language</label>
            <select id="xLang" class="txt">
              <option value="ta-IN">Tamil (தமிழ் - ta-IN)</option>
              <option value="en-IN">English (Indian Accent - en-IN)</option>
            </select>
            <label class="settings-checkbox-row" style="margin-top:8px;">
              <input type="checkbox" id="xAuto" checked>
              <span>Instant audio chime and voice speech on payment confirmation</span>
            </label>
          </div>
        </div>
      </div>

      <!-- Section 4: Data Safety, Backup & Cashier PIN -->
      <div class="settings-section-card">
        <h3 class="settings-section-title">
          <span>🔒</span> Data Safety, PIN Lock &amp; Offline Backups
        </h3>
        <div style="display:flex; gap:12px; flex-wrap:wrap; align-items:center; margin-bottom:12px;">
          <button class="settings-action-btn primary" data-act="export">💾 Download Store Backup (.json)</button>
          <button class="settings-action-btn" onclick="document.getElementById('impFile').click();">📥 Restore from Backup File</button>
          <input type="file" id="impFile" accept=".json,application/json" style="display:none">
          <button class="settings-action-btn" data-bact="pin">🔒 Set Cashier PIN</button>
          <button class="settings-action-btn" data-bact="nopin">🔓 Remove PIN</button>
        </div>
        <div style="font-size:12px; color:#059669; font-weight:600;">
          ● 100% Client-Side Persistence: All data is saved safely in this browser (IndexedDB) and works completely offline.
        </div>
      </div>

      <!-- Section 5: Developer Diagnostics & Hackathon Self-Test Suite (Subtle Collapsed Accordion) -->
      <details style="margin-top:16px; border:1px solid #cbd5e1; border-radius:8px; background:#f1f5f9; padding:12px 16px;">
        <summary style="font-size:13px; font-weight:700; color:#475569; cursor:pointer;">
          🛠️ System Diagnostics &amp; Unit Tests (Hackathon Evaluator Tools)
        </summary>
        <div class="card tests" style="border:none; padding:10px 0 0 0; background:transparent; box-shadow:none;">
          <div style="font-size:12px; color:#64748b; margin-bottom:8px;">
            Built-in self-testing framework verifying bilingual parser, budget arithmetic, and state integrity:
          </div>
          <div style="display:flex; gap:10px; align-items:center; flex-wrap:wrap;">
            <button id="testBtn" data-act="tests" class="settings-action-btn primary" style="background:#0f172a;">Run 41 Automated Self-Tests</button>
            <button id="undoBtn" data-act="undo" class="settings-action-btn">↶ Undo</button>
            <button id="resetBtn" data-act="reset" class="settings-action-btn" style="color:#dc2626; border-color:#fecaca;">Reset Demo to Kirana Defaults</button>
          </div>
          <div id="testOut" style="margin-top:10px;"></div>
        </div>
      </details>

      <!-- Hook for any legacy add-on fields (kept hidden or styled clean) -->
      <div id="xFields" style="display:none;"></div>
    </div>
  </section>"""

    match = re.search(pattern, content)
    if match:
        content = content[:match.start()] + new_settings_card + content[match.end():]
        print("Replaced settingsViewCard successfully in", file_path)
    else:
        print("Could not find settingsViewCard pattern in", file_path)

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)

rebuild_settings(r'd:\Wisperflow_hackathon\index.html')
rebuild_settings(r'd:\Wisperflow_hackathon\src\index.html')
