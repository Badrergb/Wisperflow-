import re

path = r'd:\Wisperflow_hackathon\index.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

perfect_css = '''<style>
/* =====================================================================
   WISPERFLOW FINTECH-GRADE POS DESIGN SYSTEM
   Harmonious Color Grading · WCAG AAA Contrast · High-Speed Counter Ergonomics
   ===================================================================== */
:root {
  --canvas: #f8fafc;
  --surface: #ffffff;
  --surface-subtle: #f1f5f9;
  --border: #e2e8f0;
  --border-focus: #3b82f6;
  --text-main: #0f172a;
  --text-muted: #64748b;
  --text-subtle: #94a3b8;
  
  --brand-navy: #091e42;
  --brand-navy-light: #1e293b;
  --brand-accent: #f59e0b;
  
  --primary: #2563eb;
  --primary-hover: #1d4ed8;
  --primary-light: #eff6ff;
  
  --success: #059669;
  --success-hover: #047857;
  --success-light: #ecfdf5;
  
  --warning: #d97706;
  --warning-hover: #b45309;
  --warning-light: #fffbeb;
  
  --danger: #dc2626;
  --danger-light: #fef2f2;

  --shadow-sm: 0 1px 2px 0 rgba(15, 23, 42, 0.05);
  --shadow-md: 0 4px 6px -1px rgba(15, 23, 42, 0.08), 0 2px 4px -2px rgba(15, 23, 42, 0.06);
  --shadow-lg: 0 10px 15px -3px rgba(15, 23, 42, 0.1), 0 4px 6px -4px rgba(15, 23, 42, 0.08);
  --shadow-hero: 0 12px 28px -5px rgba(9, 30, 66, 0.35);
  
  --radius-sm: 6px;
  --radius-md: 10px;
  --radius-lg: 14px;
}

* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0;
  background: var(--canvas);
  color: var(--text-main);
  font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, "Noto Sans Tamil", system-ui, sans-serif;
  font-size: 15px;
  line-height: 1.5;
  -webkit-font-smoothing: antialiased;
}

/* Header Navbar */
.pos-header {
  background: var(--brand-navy);
  color: #fff;
  padding: 10px 20px;
  display: flex;
  justify-content: space-between;
  align-items: center;
  border-bottom: 2px solid rgba(245, 158, 11, 0.8);
  box-shadow: 0 4px 16px rgba(9, 30, 66, 0.25);
  position: sticky;
  top: 0;
  z-index: 50;
}
.pos-brand {
  display: flex;
  align-items: center;
  gap: 12px;
}
.pos-brand h1 {
  margin: 0;
  font-size: 20px;
  font-weight: 800;
  letter-spacing: -0.02em;
  display: flex;
  align-items: center;
  gap: 6px;
}
.pos-brand span.badge-offline {
  background: rgba(16, 185, 129, 0.2);
  color: #34d399;
  border: 1px solid rgba(52, 211, 153, 0.4);
  font-size: 11px;
  font-weight: 700;
  padding: 2px 8px;
  border-radius: 999px;
  letter-spacing: 0.5px;
  text-transform: uppercase;
}
.pos-nav-tabs {
  display: flex;
  gap: 6px;
  background: rgba(255, 255, 255, 0.06);
  padding: 3px;
  border-radius: 8px;
}
.pos-tab {
  background: transparent;
  color: #cbd5e1;
  border: none;
  padding: 6px 14px;
  border-radius: 6px;
  font-size: 13px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.15s ease;
}
.pos-tab:hover {
  background: rgba(255, 255, 255, 0.1);
  color: #fff;
}
.pos-tab.active {
  background: #f59e0b;
  color: #000;
  font-weight: 800;
  box-shadow: 0 2px 6px rgba(245, 158, 11, 0.35);
}

/* POS Workspace Grid */
.pos-layout {
  display: grid;
  grid-template-columns: minmax(0, 1.25fr) minmax(380px, 0.75fr);
  gap: 18px;
  padding: 18px;
  max-width: 1480px;
  margin: 0 auto;
  height: calc(100vh - 65px);
}
@media (max-width: 980px) {
  .pos-layout {
    grid-template-columns: 1fr;
    height: auto;
  }
}

/* Left Panel: Terminal & Catalog */
.pos-terminal-pane {
  display: flex;
  flex-direction: column;
  gap: 14px;
  overflow-y: auto;
  padding-right: 4px;
}
.pos-card {
  background: var(--surface);
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 16px;
  box-shadow: var(--shadow-sm);
  transition: box-shadow 0.2s ease;
}
.pos-card:hover {
  box-shadow: var(--shadow-md);
}
.pos-card h2 {
  margin: 0 0 12px;
  font-size: 16px;
  font-weight: 800;
  letter-spacing: -0.01em;
  color: var(--text-main);
  display: flex;
  align-items: center;
  gap: 8px;
}

/* Voice Terminal Hero */
.voice-hero {
  background: linear-gradient(145deg, #091e42 0%, #172b4d 100%);
  color: #fff;
  border-radius: var(--radius-lg);
  padding: 18px;
  box-shadow: var(--shadow-hero);
  border: 1px solid rgba(255, 255, 255, 0.1);
  position: relative;
  overflow: hidden;
}
.voice-hero::after {
  content: "";
  position: absolute;
  top: -40px; right: -40px;
  width: 140px; height: 140px;
  background: radial-gradient(circle, rgba(59, 130, 246, 0.18) 0%, rgba(59, 130, 246, 0) 70%);
  pointer-events: none;
}
.voice-hero-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}
.voice-pulse-btn {
  background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
  color: #fff;
  border: none;
  border-radius: 999px;
  padding: 10px 22px;
  font-size: 15px;
  font-weight: 800;
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 8px;
  box-shadow: 0 4px 12px rgba(37, 99, 235, 0.35);
  transition: all 0.2s cubic-bezier(0.4, 0, 0.2, 1);
}
.voice-pulse-btn:hover {
  transform: translateY(-1px);
  box-shadow: 0 6px 16px rgba(37, 99, 235, 0.45);
}
.voice-pulse-btn.listening {
  background: #dc2626;
  animation: pulse-ring 1.4s cubic-bezier(0.4, 0, 0.6, 1) infinite;
}
@keyframes pulse-ring {
  0% { box-shadow: 0 0 0 0 rgba(220, 38, 38, 0.6); }
  70% { box-shadow: 0 0 0 16px rgba(220, 38, 38, 0); }
  100% { box-shadow: 0 0 0 0 rgba(220, 38, 38, 0); }
}

/* Slot Visualizer Bar */
.pos-slot-bar {
  display: flex;
  gap: 8px;
  background: rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(8px);
  padding: 8px 12px;
  border-radius: var(--radius-sm);
  border: 1px solid rgba(255, 255, 255, 0.12);
  flex-wrap: wrap;
  align-items: center;
}
.pos-slot-badge {
  background: rgba(255, 255, 255, 0.95);
  color: var(--text-main);
  padding: 3px 9px;
  border-radius: 6px;
  font-size: 13px;
  font-weight: 700;
  box-shadow: 0 1px 2px rgba(0, 0, 0, 0.08);
}

/* Command Box */
textarea#cmd {
  width: 100%;
  font: inherit;
  font-size: 17px;
  line-height: 1.45;
  padding: 12px 14px;
  border: 1px solid rgba(255, 255, 255, 0.25);
  border-radius: var(--radius-md);
  min-height: 64px;
  color: var(--text-main);
  background: #ffffff;
  resize: none;
  box-shadow: inset 0 1px 3px rgba(0, 0, 0, 0.1);
  transition: all 0.15s ease;
}
textarea#cmd:focus {
  outline: none;
  border-color: #f59e0b;
  box-shadow: 0 0 0 3px rgba(245, 158, 11, 0.35);
}

/* Quick Touch Catalog Grid */
.pos-catalog-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(130px, 1fr));
  gap: 10px;
  margin-top: 10px;
}
.pos-item-tile {
  background: #ffffff;
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  padding: 12px 10px;
  cursor: pointer;
  text-align: center;
  transition: all 0.18s cubic-bezier(0.4, 0, 0.2, 1);
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-height: 80px;
  box-shadow: var(--shadow-sm);
}
.pos-item-tile:hover {
  border-color: #3b82f6;
  transform: translateY(-2px);
  box-shadow: var(--shadow-md);
  background: #f8faff;
}
.pos-item-tile:active {
  transform: scale(0.97);
}
.pos-item-name {
  font-size: 13.5px;
  font-weight: 700;
  color: var(--text-main);
  line-height: 1.25;
}
.pos-item-price {
  font-size: 14px;
  font-weight: 800;
  color: var(--success);
  margin-top: 6px;
  font-variant-numeric: tabular-nums;
}

/* Right Panel: The Digital Register Ticket */
.pos-ticket-pane {
  display: flex;
  flex-direction: column;
  background: #ffffff;
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-lg);
  overflow: hidden;
  position: sticky;
  top: 75px;
  height: calc(100vh - 90px);
}
.pos-ticket-header {
  background: #f8fafc;
  padding: 12px 16px;
  border-bottom: 1px solid var(--border);
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.pos-ticket-tabs {
  display: flex;
  gap: 4px;
  background: #e2e8f0;
  padding: 2px;
  border-radius: 6px;
}
.pos-ticket-tab {
  border: none;
  background: transparent;
  padding: 5px 12px;
  border-radius: 4px;
  font-size: 12px;
  font-weight: 800;
  cursor: pointer;
  color: var(--text-muted);
  transition: all 0.15s ease;
}
.pos-ticket-tab.active {
  background: #ffffff;
  color: var(--text-main);
  box-shadow: var(--shadow-sm);
}
.pos-ticket-body {
  flex: 1;
  overflow-y: auto;
  padding: 14px 18px;
}
.pos-ticket-footer {
  background: #f8fafc;
  border-top: 2px solid var(--border);
  padding: 14px 18px;
  box-shadow: 0 -4px 10px rgba(0, 0, 0, 0.03);
}

/* Receipt Line Items Table */
table.bill {
  width: 100%;
  border-collapse: collapse;
  font-size: 14.5px;
}
table.bill th {
  background: #f8fafc;
  padding: 8px 6px;
  border-bottom: 1px solid var(--border);
  font-size: 11.5px;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.5px;
  text-align: left;
}
table.bill td {
  padding: 9px 6px;
  border-bottom: 1px dashed var(--border);
}
table.bill td.n, table.bill th.n {
  text-align: right;
  font-variant-numeric: tabular-nums;
  font-weight: 700;
}
table.bill tr.unres td {
  background: var(--warning-light);
  color: var(--warning);
}

/* Order Totals */
.totals {
  margin-top: 12px;
  font-size: 14.5px;
  border-top: 1px solid var(--border);
  padding-top: 10px;
}
.totals div {
  display: flex;
  justify-content: space-between;
  padding: 3px 0;
  color: var(--text-muted);
}
.totals .grand {
  font-weight: 900;
  font-size: 26px;
  border-top: 2px solid var(--text-main);
  margin-top: 6px;
  padding-top: 8px;
  color: var(--success);
}

/* Sticky Payment Action Bar */
.pos-pay-bar {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 8px;
  margin-top: 10px;
}
.pos-pay-btn {
  border: none;
  padding: 12px 10px;
  border-radius: var(--radius-md);
  font-size: 14px;
  font-weight: 800;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 2px;
  transition: all 0.15s ease;
  box-shadow: var(--shadow-sm);
}
.pos-pay-btn:hover {
  transform: translateY(-1px);
  filter: brightness(0.95);
}
.pos-pay-btn:active {
  transform: scale(0.98);
}
.pos-pay-btn.cash {
  background: var(--success);
  color: #fff;
}
.pos-pay-btn.upi {
  background: var(--primary);
  color: #fff;
}
.pos-pay-btn.udhaar {
  background: var(--warning);
  color: #fff;
}
.pos-pay-btn.print {
  background: #334155;
  color: #fff;
}

/* Status Badges */
.badge {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 999px;
  font-weight: 700;
  font-size: 11.5px;
  letter-spacing: 0.3px;
  border: 1px solid;
}
.badge.pending {
  background: var(--warning-light);
  color: var(--warning);
  border-color: rgba(217, 119, 6, 0.3);
}
.badge.confirmed {
  background: var(--success-light);
  color: var(--success);
  border-color: rgba(5, 150, 105, 0.3);
}
.badge.disputed {
  background: var(--danger-light);
  color: var(--danger);
  border-color: rgba(220, 38, 38, 0.3);
}

/* Modal Surface */
.modal {
  position: fixed;
  inset: 0;
  background: rgba(15, 23, 42, 0.65);
  z-index: 100;
  overflow: auto;
  padding: 20px;
  backdrop-filter: blur(4px);
}
.sheet {
  background: #ffffff;
  border-radius: var(--radius-lg);
  padding: 24px;
  max-width: 820px;
  margin: 30px auto;
  box-shadow: 0 25px 50px -12px rgba(15, 23, 42, 0.35);
  border: 1px solid var(--border);
}

/* Common form elements */
input.txt, select.uin, input.npin {
  font: inherit;
  font-size: 14px;
  padding: 8px 12px;
  border: 1px solid var(--border);
  border-radius: var(--radius-sm);
  background: #ffffff;
  color: var(--text-main);
  transition: all 0.15s ease;
}
input.txt:focus, select.uin:focus {
  outline: none;
  border-color: var(--border-focus);
  box-shadow: 0 0 0 3px rgba(59, 130, 246, 0.15);
}
button, select { font: inherit; }
</style>'''

content = re.sub(r'<style>[\s\S]*?</style>', perfect_css, content, count=1)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Fintech-grade color grading applied successfully.")
