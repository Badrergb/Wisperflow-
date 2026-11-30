import re

def polish_wisperflow(path):
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    # 1. Add Plus Jakarta Sans font
    font_link = '<link rel="preconnect" href="https://fonts.googleapis.com">\n<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n<link href="https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=Noto+Sans+Tamil:wght@400;600;700&display=swap" rel="stylesheet">'
    if "Plus+Jakarta+Sans" not in html:
        html = html.replace("<head>", "<head>\n  " + font_link)

    # 2. Modern Polished CSS Design System (Clean White Navbar + Deep Midnight Hero Terminal)
    polished_css = """<style>
/* =====================================================================
   WISPERFLOW SIGNATURE HIGH-POLISH FINTECH DESIGN SYSTEM
   Professional · Modern Typography · High Contrast · Human-Crafted UI
   ===================================================================== */
:root {
  --bg-canvas: #f8fafc;
  --bg-surface: #ffffff;
  --bg-subtle: #f1f5f9;
  --border-color: #e2e8f0;
  --border-focus: #2563eb;
  --text-main: #0f172a;
  --text-secondary: #475569;
  --text-muted: #64748b;
  --brand-navy: #0f172a;
  --brand-blue: #2563eb;
  --brand-blue-hover: #1d4ed8;
  --state-success: #059669;
  --state-amber: #d97706;
  --state-danger: #dc2626;
  --radius-sm: 6px;
  --radius-md: 10px;
  --radius-lg: 14px;
  --radius-full: 9999px;
  --shadow-subtle: 0 1px 3px 0 rgba(0, 0, 0, 0.04), 0 1px 2px -1px rgba(0, 0, 0, 0.04);
  --shadow-card: 0 4px 6px -1px rgba(0, 0, 0, 0.05), 0 2px 4px -2px rgba(0, 0, 0, 0.03);
  --font-sans: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Noto Sans Tamil", sans-serif;
}

* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0;
  background: var(--bg-canvas);
  color: var(--text-main);
  font-family: var(--font-sans);
  font-size: 14px;
  line-height: 1.5;
  -webkit-font-smoothing: antialiased;
}

/* World-Class Modern Top Navbar */
.pos-header {
  background: #ffffff;
  border-bottom: 1px solid var(--border-color);
  padding: 10px 24px;
  position: sticky;
  top: 0;
  z-index: 50;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.03);
}
.pos-brand-row {
  display: flex;
  align-items: center;
  gap: 14px;
}
.pos-brand-mark {
  display: flex;
  align-items: center;
  gap: 8px;
  text-decoration: none;
  color: #0f172a;
}
.pos-logo-badge {
  width: 34px;
  height: 34px;
  background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 2px 4px rgba(15, 23, 42, 0.15);
}
.pos-brand-text {
  font-size: 17px;
  font-weight: 800;
  letter-spacing: -0.4px;
  color: #0f172a;
  display: flex;
  align-items: center;
  gap: 6px;
}
.pos-brand-tag {
  font-size: 10.5px;
  font-weight: 800;
  letter-spacing: 0.5px;
  color: #4f46e5;
  background: #eef2ff;
  padding: 2px 7px;
  border-radius: var(--radius-full);
}
.pos-store-pill {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 4px 12px;
  background: #f1f5f9;
  border: 1px solid #e2e8f0;
  border-radius: var(--radius-full);
  font-size: 13px;
  font-weight: 600;
  color: #334155;
  cursor: pointer;
  transition: all 0.15s ease;
}
.pos-store-pill:hover {
  background: #e2e8f0;
  border-color: #cbd5e1;
}

/* Nav Tabs in Center */
.pos-nav-tabs {
  display: flex;
  align-items: center;
  gap: 4px;
  background: #f1f5f9;
  padding: 4px;
  border-radius: var(--radius-full);
  border: 1px solid #e2e8f0;
}
.pos-tab {
  background: transparent;
  border: none;
  font-size: 13px;
  font-weight: 600;
  color: #64748b;
  padding: 6px 14px;
  border-radius: var(--radius-full);
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 6px;
  transition: all 0.15s ease;
}
.pos-tab:hover {
  color: #0f172a;
  background: rgba(0, 0, 0, 0.03);
}
.pos-tab.active {
  background: #ffffff;
  color: #2563eb;
  font-weight: 700;
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.08);
}

/* Right Nav Controls */
.pos-nav-actions {
  display: flex;
  align-items: center;
  gap: 12px;
}
.pos-status-chip {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  font-size: 12px;
  font-weight: 700;
  color: #059669;
  background: #ecfdf5;
  border: 1px solid #a7f3d0;
  padding: 4px 10px;
  border-radius: var(--radius-full);
}
.pos-cta-btn {
  background: #0f172a;
  color: #ffffff;
  border: none;
  font-size: 13px;
  font-weight: 700;
  padding: 7px 15px;
  border-radius: var(--radius-full);
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 6px;
  transition: all 0.15s ease;
  box-shadow: 0 2px 4px rgba(15, 23, 42, 0.12);
}
.pos-cta-btn:hover {
  background: #1e293b;
  transform: translateY(-1px);
}

/* Main Workspace Grid */
.pos-layout {
  max-width: 1440px;
  margin: 18px auto 30px;
  padding: 0 24px;
  display: grid;
  grid-template-columns: 1fr 430px;
  gap: 20px;
  align-items: start;
}
@media (max-width: 1024px) {
  .pos-layout { grid-template-columns: 1fr; }
}

/* Left Workspace */
.pos-terminal-pane {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

/* Voice Terminal Hero Command Center */
.voice-hero {
  background: linear-gradient(135deg, #0f172a 0%, #1e1b4b 100%);
  border-radius: var(--radius-lg);
  padding: 22px 26px;
  color: #ffffff;
  box-shadow: 0 8px 24px -6px rgba(15, 23, 42, 0.25);
  border: 1px solid rgba(255, 255, 255, 0.1);
  position: relative;
  overflow: hidden;
}
.voice-hero-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
  padding-bottom: 10px;
  border-bottom: 1px solid rgba(255, 255, 255, 0.12);
}
.voice-hero-title {
  font-size: 12.5px;
  font-weight: 800;
  letter-spacing: 1px;
  text-transform: uppercase;
  color: #93c5fd;
  display: flex;
  align-items: center;
  gap: 8px;
}
.pos-slot-bar {
  display: flex;
  align-items: center;
  gap: 8px;
  margin-bottom: 12px;
  flex-wrap: wrap;
}
.pos-slot-badge {
  background: rgba(255, 255, 255, 0.08);
  border: 1px solid rgba(255, 255, 255, 0.14);
  padding: 4px 10px;
  border-radius: 6px;
  font-size: 12px;
  font-weight: 600;
  color: #e2e8f0;
}

/* Command Textarea Input */
#cmd {
  width: 100%;
  background: #ffffff;
  color: #0f172a;
  border: 2px solid transparent;
  border-radius: var(--radius-md);
  padding: 12px 16px;
  font-family: inherit;
  font-size: 14.5px;
  line-height: 1.4;
  resize: none;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.08);
  outline: none;
  transition: all 0.15s ease;
}
#cmd:focus {
  border-color: #3b82f6;
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.25);
}

/* Surface Cards */
.pos-card {
  background: #ffffff;
  border: 1px solid var(--border-color);
  border-radius: var(--radius-lg);
  padding: 20px 22px;
  box-shadow: var(--shadow-subtle);
}
.pos-card h2 {
  margin: 0 0 14px 0;
  font-size: 15px;
  font-weight: 700;
  color: #0f172a;
  display: flex;
  align-items: center;
  gap: 8px;
}

/* Product Catalog Grid */
.pos-catalog-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(135px, 1fr));
  gap: 10px;
  margin-top: 12px;
}
.pos-item-tile {
  background: #ffffff;
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 10px 12px;
  cursor: pointer;
  text-align: left;
  transition: all 0.15s ease;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-height: 80px;
}
.pos-item-tile:hover {
  border-color: #2563eb;
  background: #f8faff;
  box-shadow: 0 2px 6px rgba(37, 99, 235, 0.08);
  transform: translateY(-1px);
}
.pos-item-title {
  font-size: 13px;
  font-weight: 700;
  color: #0f172a;
  line-height: 1.25;
}
.pos-item-ta {
  font-size: 11px;
  color: #64748b;
  margin-top: 2px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.pos-item-price {
  font-size: 13.5px;
  font-weight: 800;
  color: var(--state-success);
  margin-top: 6px;
}

/* Right Panel: Order Ticket */
.pos-ticket-pane {
  background: #ffffff;
  border: 1px solid var(--border-color);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-card);
  display: flex;
  flex-direction: column;
  position: sticky;
  top: 72px;
  overflow: hidden;
}
.pos-ticket-header {
  padding: 14px 18px;
  border-bottom: 1px solid var(--border-color);
  display: flex;
  align-items: center;
  justify-content: space-between;
}
.pos-ticket-tabs {
  display: flex;
  background: #f1f5f9;
  padding: 3px;
  border-radius: var(--radius-full);
  gap: 2px;
}
.pos-ticket-tab {
  background: transparent;
  border: none;
  font-size: 12px;
  font-weight: 600;
  color: #64748b;
  padding: 4px 12px;
  border-radius: var(--radius-full);
  cursor: pointer;
  transition: all 0.15s ease;
}
.pos-ticket-tab.active {
  background: #ffffff;
  color: #0f172a;
  font-weight: 700;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.06);
}
.pos-ticket-body {
  padding: 16px 18px;
  min-height: 280px;
  max-height: 400px;
  overflow-y: auto;
}
.pos-ticket-footer {
  padding: 14px 18px;
  background: #f8fafc;
  border-top: 1px solid var(--border-color);
}
.pos-pay-bar {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
}
.pos-pay-btn {
  padding: 10px 14px;
  border-radius: var(--radius-md);
  border: none;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  font-weight: 800;
  font-size: 12.5px;
  transition: all 0.15s ease;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
}
.pos-pay-btn:hover {
  transform: translateY(-1px);
  filter: brightness(1.04);
}
.pos-pay-btn.cash {
  background: #059669;
  color: #ffffff;
}
.pos-pay-btn.upi {
  background: #2563eb;
  color: #ffffff;
}
.pos-pay-btn.udhaar {
  background: #d97706;
  color: #ffffff;
}
.pos-pay-btn.print {
  background: #ffffff;
  color: #0f172a;
  border: 1px solid #cbd5e1;
}

/* Signature Audio Wave Button */
.wisperflow-voice-btn {
  background: #2563eb;
  color: #ffffff;
  font-weight: 800;
  font-size: 13.5px;
  padding: 10px 18px;
  height: 42px;
  border-radius: var(--radius-md);
  border: none;
  cursor: pointer;
  display: inline-flex;
  align-items: center;
  gap: 8px;
  box-shadow: 0 2px 6px rgba(37,99,235,0.3);
  transition: all 0.2s ease;
}
.wisperflow-voice-btn:hover {
  background: #1d4ed8;
  transform: translateY(-1px);
}
.wisperflow-voice-btn.listening {
  background: linear-gradient(135deg, #e11d48 0%, #be123c 100%) !important;
  box-shadow: 0 0 15px rgba(225, 29, 72, 0.45) !important;
}
.wisperflow-wave-icon, .wisperflow-wave-live {
  display: inline-flex;
  align-items: center;
  gap: 3px;
  height: 18px;
}
.wisperflow-wave-icon span {
  display: block;
  width: 3.5px;
  background: #ffffff;
  border-radius: 2px;
}
.wisperflow-wave-icon span:nth-child(1) { height: 6px; }
.wisperflow-wave-icon span:nth-child(2) { height: 12px; }
.wisperflow-wave-icon span:nth-child(3) { height: 18px; }
.wisperflow-wave-icon span:nth-child(4) { height: 12px; }
.wisperflow-wave-icon span:nth-child(5) { height: 6px; }

.wisperflow-wave-live span {
  display: block;
  width: 3.5px;
  background: #ffffff;
  border-radius: 2px;
  animation: wisper-wave-pulse 0.9s ease-in-out infinite alternate;
}
.wisperflow-wave-live span:nth-child(1) { height: 5px; animation-delay: 0.15s; }
.wisperflow-wave-live span:nth-child(2) { height: 14px; animation-delay: 0.35s; }
.wisperflow-wave-live span:nth-child(3) { height: 20px; animation-delay: 0.0s; }
.wisperflow-wave-live span:nth-child(4) { height: 13px; animation-delay: 0.45s; }
.wisperflow-wave-live span:nth-child(5) { height: 7px; animation-delay: 0.2s; }

@keyframes wisper-wave-pulse {
  0% { transform: scaleY(0.35); opacity: 0.65; }
  100% { transform: scaleY(1.3); opacity: 1; }
}

/* Modals */
.modal {
  position: fixed; inset: 0;
  background: rgba(15, 23, 42, 0.7);
  backdrop-filter: blur(4px);
  z-index: 100;
  overflow: auto;
  padding: 20px;
}
.sheet {
  background: #ffffff;
  border-radius: var(--radius-lg);
  padding: 24px;
  max-width: 820px;
  margin: 30px auto;
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.15);
  border: 1px solid var(--border-color);
}
</style>
"""

    # 3. Modern Navbar HTML (Clean White, Center Tabs, Right Actions)
    new_header_html = """<header class="pos-header">
  <div class="pos-brand-row">
    <div class="pos-brand-mark">
      <div class="pos-logo-badge">
        <div class="wisperflow-wave-icon" style="height:14px; gap:2px;">
          <span style="width:2px; height:4px; background:#60a5fa;"></span>
          <span style="width:2px; height:9px; background:#60a5fa;"></span>
          <span style="width:2px; height:13px; background:#60a5fa;"></span>
          <span style="width:2px; height:9px; background:#60a5fa;"></span>
          <span style="width:2px; height:4px; background:#60a5fa;"></span>
        </div>
      </div>
      <div class="pos-brand-text">
        <span>Wisperflow</span>
        <span class="pos-brand-tag">PRO</span>
      </div>
    </div>
    <div class="pos-store-pill" id="topShopName" title="Click to rename store">
      <span>🏪</span>
      <span id="headerStoreName">Murugan Kirana Stores</span>
      <span style="color:#94a3b8; font-size:10px;">✎</span>
    </div>
  </div>

  <div class="pos-nav-tabs">
    <button class="pos-tab active" data-tab="tab-billing">🛒 Counter Register</button>
    <button class="pos-tab" data-tab="tab-udhaar">📖 Udhaar Khata</button>
    <button class="pos-tab" data-tab="tab-inventory">📦 Stock &amp; Catalog</button>
    <button class="pos-tab" data-tab="tab-reports">📊 GST &amp; Reports</button>
    <button class="pos-tab" data-tab="tab-settings">⚙️ Settings</button>
  </div>

  <div class="pos-nav-actions">
    <div class="pos-status-chip">
      <span style="display:inline-block; width:6px; height:6px; border-radius:50%; background:#059669;"></span>
      <span>100% Offline Ready</span>
    </div>
    <button id="openStoreModalBtn" onclick="window.openUniversalModal && window.openUniversalModal();" class="pos-cta-btn">
      <span>✨ Register Store / Upload Bill</span>
    </button>
  </div>
</header>
"""

    # Replace <style> block
    css_start = html.find("<style>")
    css_end = html.find("</style>")
    if css_start != -1 and css_end != -1:
        html = html[:css_start] + polished_css + html[css_end + len("</style>"):]
        print("Replaced CSS")

    # Replace <header class="pos-header"> ... </header>
    header_start = html.find('<header class="pos-header">')
    header_end = html.find('</header>')
    if header_start != -1 and header_end != -1:
        html = html[:header_start] + new_header_html + html[header_end + len('</header>'):]
        print("Replaced Header")

    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print("Successfully polished", path)

polish_wisperflow(r'd:\Wisperflow_hackathon\index.html')
polish_wisperflow(r'd:\Wisperflow_hackathon\src\index.html')
