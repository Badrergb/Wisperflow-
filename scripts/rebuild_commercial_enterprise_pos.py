import re

path = r'd:\Wisperflow_hackathon\index.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

enterprise_css = '''<style>
/* =====================================================================
   WISPERFLOW COMMERCIAL ENTERPRISE POS DESIGN SYSTEM
   Razor-Sharp Hierarchy · Zero Blurry Shadows · Commercial Fintech Grade
   ===================================================================== */
:root {
  --bg-canvas: #f8fafc;
  --bg-surface: #ffffff;
  --bg-subtle: #f1f5f9;
  
  --border-color: #e2e8f0;
  --border-dark: #cbd5e1;
  --border-focus: #2563eb;
  
  --text-main: #0f172a;
  --text-secondary: #475569;
  --text-muted: #64748b;
  
  --brand-navy: #0f172a;
  --brand-blue: #2563eb;
  --brand-blue-hover: #1d4ed8;
  
  --state-success: #059669;
  --state-success-bg: #ecfdf5;
  --state-warning: #d97706;
  --state-warning-bg: #fffbeb;
  --state-danger: #dc2626;
  --state-danger-bg: #fef2f2;
  
  --radius-sm: 6px;
  --radius-md: 8px;
  --radius-lg: 12px;
  
  --shadow-card: 0 1px 3px 0 rgba(0, 0, 0, 0.05), 0 1px 2px -1px rgba(0, 0, 0, 0.05);
  --shadow-elevated: 0 4px 6px -1px rgba(0, 0, 0, 0.07), 0 2px 4px -2px rgba(0, 0, 0, 0.05);
}

* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0;
  background: var(--bg-canvas);
  color: var(--text-main);
  font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, "Noto Sans Tamil", system-ui, sans-serif;
  font-size: 14px;
  line-height: 1.5;
  -webkit-font-smoothing: antialiased;
}

/* Commercial POS Header Bar */
.pos-header {
  background: var(--brand-navy);
  color: #fff;
  padding: 8px 18px;
  display: flex;
  flex-direction: column;
  gap: 8px;
  border-bottom: 2px solid #3b82f6;
  position: sticky;
  top: 0;
  z-index: 50;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.15);
}
.pos-brand-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  width: 100%;
  flex-wrap: wrap;
  gap: 10px;
}
.pos-store-identity {
  display: flex;
  align-items: center;
  gap: 10px;
}
.pos-store-logo {
  width: 38px;
  height: 38px;
  border-radius: var(--radius-sm);
  background: #1e293b;
  border: 1px solid rgba(255, 255, 255, 0.2);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 18px;
  cursor: pointer;
  overflow: hidden;
}
.pos-store-logo img {
  width: 100%; height: 100%; object-fit: cover;
}
.pos-store-title h1 {
  margin: 0;
  font-size: 17px;
  font-weight: 700;
  color: #ffffff;
  letter-spacing: -0.01em;
}
.pos-store-title .powered-badge {
  font-size: 11px;
  font-weight: 600;
  color: #93c5fd;
  background: rgba(37, 99, 235, 0.25);
  border: 1px solid rgba(147, 197, 253, 0.3);
  padding: 1px 7px;
  border-radius: 4px;
  display: inline-block;
  margin-top: 1px;
}

/* Sharp Header Navigation Tabs */
.pos-nav-tabs {
  display: flex;
  gap: 4px;
  overflow-x: auto;
  border-top: 1px solid rgba(255, 255, 255, 0.1);
  padding-top: 6px;
}
.pos-tab {
  background: transparent;
  color: #94a3b8;
  border: none;
  padding: 6px 14px;
  border-radius: var(--radius-sm);
  font-size: 13px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.15s ease;
  white-space: nowrap;
}
.pos-tab:hover {
  background: rgba(255, 255, 255, 0.1);
  color: #ffffff;
}
.pos-tab.active {
  background: #2563eb;
  color: #ffffff;
  font-weight: 700;
}

/* Layout Grid */
.pos-layout {
  display: grid;
  grid-template-columns: minmax(0, 1.28fr) minmax(390px, 0.72fr);
  gap: 16px;
  padding: 14px 18px;
  max-width: 1540px;
  margin: 0 auto;
  height: calc(100vh - 95px);
}
@media (max-width: 980px) {
  .pos-layout { grid-template-columns: 1fr; height: auto; }
}

/* Left Panel: Register Terminal & Catalog */
.pos-terminal-pane {
  display: flex;
  flex-direction: column;
  gap: 14px;
  overflow-y: auto;
  padding-right: 2px;
}

/* Enterprise Surface Cards */
.pos-card {
  background: var(--bg-surface);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 14px 16px;
  box-shadow: var(--shadow-card);
}
.pos-card h2 {
  margin: 0 0 10px;
  font-size: 15px;
  font-weight: 700;
  color: var(--text-main);
  display: flex;
  align-items: center;
  gap: 6px;
}

/* Modern Voice Terminal Banner */
.voice-hero {
  background: #0f172a;
  color: #fff;
  border-radius: var(--radius-md);
  padding: 14px 16px;
  border: 1px solid #1e293b;
  box-shadow: var(--shadow-elevated);
}
.voice-hero-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 10px;
}
.pos-slot-bar {
  display: flex;
  gap: 6px;
  background: #1e293b;
  padding: 6px 10px;
  border-radius: var(--radius-sm);
  border: 1px solid #334155;
  flex-wrap: wrap;
  align-items: center;
}
.pos-slot-badge {
  background: #ffffff;
  color: #0f172a;
  padding: 2px 8px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 600;
}

/* Clean Professional Input */
textarea#cmd {
  width: 100%;
  font: inherit;
  font-size: 16px;
  line-height: 1.45;
  padding: 10px 12px;
  border: 1px solid #cbd5e1;
  border-radius: var(--radius-sm);
  min-height: 56px;
  color: var(--text-main);
  background: #ffffff;
  resize: none;
  transition: border-color 0.15s ease, box-shadow 0.15s ease;
}
textarea#cmd:focus {
  outline: none;
  border-color: #2563eb;
  box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.15);
}

/* Clean Product Catalog Grid */
.pos-catalog-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(135px, 1fr));
  gap: 10px;
  margin-top: 10px;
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
  min-height: 74px;
}
.pos-item-tile:hover {
  border-color: #2563eb;
  background: #f8faff;
  box-shadow: 0 2px 4px rgba(37, 99, 235, 0.08);
}
.pos-item-tile:active {
  transform: translateY(1px);
}
.pos-item-name {
  font-size: 13px;
  font-weight: 600;
  color: var(--text-main);
  line-height: 1.25;
  height: 32px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.pos-item-price {
  font-size: 14px;
  font-weight: 700;
  color: var(--state-success);
  margin-top: 4px;
  font-variant-numeric: tabular-nums;
}

/* Category Filter Chips */
.catalog-chip {
  background: #ffffff;
  color: var(--text-secondary);
  border: 1px solid var(--border-color);
  border-radius: var(--radius-sm);
  padding: 5px 12px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.12s ease;
}
.catalog-chip:hover {
  border-color: var(--border-dark);
  color: var(--text-main);
}
.catalog-chip.active {
  background: #0f172a;
  color: #ffffff;
  border-color: #0f172a;
}

/* Right Panel: Official Cash Register Ticket */
.pos-ticket-pane {
  display: flex;
  flex-direction: column;
  background: #ffffff;
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-elevated);
  overflow: hidden;
  position: sticky;
  top: 90px;
  height: calc(100vh - 110px);
}
.pos-ticket-header {
  background: #f8fafc;
  padding: 10px 14px;
  border-bottom: 1px solid var(--border-color);
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.pos-ticket-tabs {
  display: flex;
  gap: 4px;
  background: #e2e8f0;
  padding: 2px;
  border-radius: var(--radius-sm);
}
.pos-ticket-tab {
  border: none;
  background: transparent;
  padding: 4px 10px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 600;
  cursor: pointer;
  color: var(--text-secondary);
}
.pos-ticket-tab.active {
  background: #ffffff;
  color: var(--text-main);
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.05);
}
.pos-ticket-body {
  flex: 1;
  overflow-y: auto;
  padding: 12px 14px;
}
.pos-ticket-footer {
  background: #f8fafc;
  border-top: 1px solid var(--border-color);
  padding: 12px 14px;
}

/* Receipt Table */
table.bill {
  width: 100%;
  border-collapse: collapse;
  font-size: 14px;
}
table.bill th {
  background: #f8fafc;
  padding: 6px 8px;
  border-bottom: 1px solid var(--border-dark);
  font-size: 11px;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.5px;
  text-align: left;
}
table.bill td {
  padding: 8px;
  border-bottom: 1px solid var(--border-color);
}
table.bill td.n, table.bill th.n {
  text-align: right;
  font-variant-numeric: tabular-nums;
  font-weight: 600;
}
table.bill tr.unres td {
  background: var(--state-warning-bg);
  color: var(--state-warning);
}

/* Order Totals */
.totals {
  margin-top: 10px;
  font-size: 14px;
  border-top: 1px solid var(--border-color);
  padding-top: 8px;
}
.totals div {
  display: flex;
  justify-content: space-between;
  padding: 2px 0;
  color: var(--text-secondary);
}
.totals .grand {
  font-weight: 800;
  font-size: 22px;
  border-top: 2px solid var(--text-main);
  margin-top: 4px;
  padding-top: 6px;
  color: var(--state-success);
}

/* High-Contrast Crisp Payment Action Buttons */
.pos-pay-bar {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  margin-top: 8px;
}
.pos-pay-btn {
  border: 1px solid transparent;
  padding: 10px 8px;
  border-radius: var(--radius-sm);
  font-size: 13px;
  font-weight: 700;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 1px;
  transition: all 0.12s ease;
}
.pos-pay-btn:active {
  transform: translateY(1px);
}
.pos-pay-btn.cash {
  background: #059669;
  color: #fff;
}
.pos-pay-btn.cash:hover {
  background: #047857;
}
.pos-pay-btn.upi {
  background: #2563eb;
  color: #fff;
}
.pos-pay-btn.upi:hover {
  background: #1d4ed8;
}
.pos-pay-btn.udhaar {
  background: #d97706;
  color: #fff;
}
.pos-pay-btn.udhaar:hover {
  background: #b45309;
}
.pos-pay-btn.print {
  background: #ffffff;
  color: var(--text-main);
  border-color: var(--border-dark);
}
.pos-pay-btn.print:hover {
  background: #f1f5f9;
}

/* Status Badges */
.badge {
  display: inline-block;
  padding: 2px 7px;
  border-radius: 4px;
  font-weight: 600;
  font-size: 11px;
  border: 1px solid transparent;
}
.badge.pending { background: #fef3c7; color: #92400e; border-color: #fde68a; }
.badge.confirmed { background: #d1fae5; color: #065f46; border-color: #a7f3d0; }
.badge.disputed { background: #fee2e2; color: #991b1b; border-color: #fecaca; }

/* Modals */
.modal {
  position: fixed; inset: 0;
  background: rgba(15, 23, 42, 0.6);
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
  box-shadow: 0 20px 25px -5px rgba(0, 0, 0, 0.1), 0 10px 10px -5px rgba(0, 0, 0, 0.04);
  border: 1px solid var(--border-color);
}

/* Forms */
input.txt, select.uin, input.npin {
  font: inherit;
  font-size: 14px;
  padding: 7px 10px;
  border: 1px solid #cbd5e1;
  border-radius: var(--radius-sm);
  background: #ffffff;
  color: var(--text-main);
}
input.txt:focus, select.uin:focus {
  outline: none;
  border-color: #2563eb;
  box-shadow: 0 0 0 2px rgba(37, 99, 235, 0.2);
}
button, select { font: inherit; }
</style>'''

content = re.sub(r'<style>[\s\S]*?</style>', enterprise_css, content, count=1)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Commercial enterprise POS styling applied.")
