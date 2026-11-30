import re

path = r'd:\Wisperflow_hackathon\index.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Neumorphic Design System (60-30-10 Flux Palette)
neumorphic_css = '''<style>
/* =====================================================================
   WISPERFLOW NEUMORPHIC POS (FLUX ACADEMY 60-30-10 SYSTEM)
   60% Soft Slate Canvas · 30% Tactile Extruded Surfaces · 10% Vibrant Action Pop
   ===================================================================== */
:root {
  --neu-base: #e6edf5;
  --neu-surface: #eef2f7;
  --neu-dark-shadow: #c8d3e2;
  --neu-light-shadow: #ffffff;
  
  --neu-text: #0f172a;
  --neu-muted: #52617a;
  
  /* 10% Flux Pop Accents */
  --accent-voice: #2563eb;
  --accent-gold: #f59e0b;
  --accent-cash: #059669;
  --accent-upi: #4f46e5;
  --accent-udhaar: #d97706;
}

* { box-sizing: border-box; }
html, body {
  margin: 0; padding: 0;
  background: var(--neu-base);
  color: var(--neu-text);
  font-family: -apple-system, BlinkMacSystemFont, "Inter", "Segoe UI", Roboto, "Noto Sans Tamil", system-ui, sans-serif;
  font-size: 15px;
  line-height: 1.5;
  -webkit-font-smoothing: antialiased;
}

/* Header Navbar: Soft Neumorphic Bar */
.pos-header {
  background: #e6edf5;
  color: var(--neu-text);
  padding: 10px 20px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  border-bottom: 1px solid rgba(255,255,255,0.8);
  box-shadow: 0 4px 12px var(--neu-dark-shadow);
  position: sticky;
  top: 0;
  z-index: 50;
}
.pos-brand-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  width: 100%;
  flex-wrap: wrap;
  gap: 12px;
}
.pos-store-identity {
  display: flex;
  align-items: center;
  gap: 12px;
}
.pos-store-logo {
  width: 44px;
  height: 44px;
  border-radius: 12px;
  background: #e6edf5;
  box-shadow: 4px 4px 8px var(--neu-dark-shadow), -4px -4px 8px var(--neu-light-shadow);
  display: flex;
  align-items: center;
  justify-content: center;
  font-size: 22px;
  cursor: pointer;
  border: 1px solid rgba(255,255,255,0.7);
  overflow: hidden;
}
.pos-store-logo img {
  width: 100%; height: 100%; object-fit: cover; border-radius: 12px;
}
.pos-store-title h1 {
  margin: 0;
  font-size: 18px;
  font-weight: 900;
  color: #0f172a;
  letter-spacing: -0.02em;
}
.pos-store-title .powered-badge {
  font-size: 11.5px;
  font-weight: 700;
  color: #4338ca;
  background: #e0e7ff;
  padding: 2px 8px;
  border-radius: 999px;
  display: inline-block;
  margin-top: 2px;
}

/* Neumorphic Navigation Tabs */
.pos-nav-tabs {
  display: flex;
  gap: 8px;
  overflow-x: auto;
  padding: 4px 2px;
}
.pos-tab {
  background: #e6edf5;
  color: var(--neu-muted);
  border: none;
  padding: 8px 16px;
  border-radius: 10px;
  font-size: 13.5px;
  font-weight: 700;
  cursor: pointer;
  box-shadow: 4px 4px 8px var(--neu-dark-shadow), -4px -4px 8px var(--neu-light-shadow);
  transition: all 0.15s ease;
  white-space: nowrap;
}
.pos-tab:hover {
  color: var(--neu-text);
  transform: translateY(-1px);
}
.pos-tab.active {
  background: #e6edf5;
  color: #1e3a8a;
  font-weight: 900;
  box-shadow: inset 3px 3px 6px var(--neu-dark-shadow), inset -3px -3px 6px var(--neu-light-shadow);
  border: 1px solid rgba(37,99,235,0.2);
}

/* POS Layout Grid */
.pos-layout {
  display: grid;
  grid-template-columns: minmax(0, 1.25fr) minmax(380px, 0.75fr);
  gap: 20px;
  padding: 20px;
  max-width: 1520px;
  margin: 0 auto;
  height: calc(100vh - 120px);
}
@media (max-width: 980px) {
  .pos-layout { grid-template-columns: 1fr; height: auto; }
}

/* Left Panel: Terminal & Catalog */
.pos-terminal-pane {
  display: flex;
  flex-direction: column;
  gap: 16px;
  overflow-y: auto;
  padding-right: 4px;
}

/* Tactile Neumorphic Cards */
.pos-card {
  background: var(--neu-surface);
  border-radius: 16px;
  padding: 18px;
  box-shadow: 8px 8px 18px var(--neu-dark-shadow), -8px -8px 18px var(--neu-light-shadow);
  border: 1px solid rgba(255,255,255,0.7);
}
.pos-card h2 {
  margin: 0 0 12px;
  font-size: 16px;
  font-weight: 800;
  color: var(--neu-text);
  display: flex;
  align-items: center;
  gap: 8px;
}

/* Voice Terminal Hero: Deep Obsidian Slate with Soft Outer Shadow */
.voice-hero {
  background: linear-gradient(145deg, #091a36 0%, #11284d 100%);
  color: #fff;
  border-radius: 18px;
  padding: 20px;
  box-shadow: 10px 10px 24px rgba(15,23,42,0.18), -8px -8px 20px var(--neu-light-shadow);
  position: relative;
  overflow: hidden;
  border: 1px solid rgba(255,255,255,0.15);
}
.voice-hero-top {
  display: flex;
  justify-content: space-between;
  align-items: center;
  margin-bottom: 12px;
}
.pos-slot-bar {
  display: flex;
  gap: 8px;
  background: rgba(255,255,255,0.08);
  backdrop-filter: blur(8px);
  padding: 8px 12px;
  border-radius: 8px;
  border: 1px solid rgba(255,255,255,0.12);
  flex-wrap: wrap;
  align-items: center;
}
.pos-slot-badge {
  background: #ffffff;
  color: #0f172a;
  padding: 3px 9px;
  border-radius: 6px;
  font-size: 13px;
  font-weight: 700;
  box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}

/* Tactile Inset Command Box */
textarea#cmd {
  width: 100%;
  font: inherit;
  font-size: 17px;
  line-height: 1.45;
  padding: 12px 14px;
  border: 1px solid rgba(255,255,255,0.2);
  border-radius: 12px;
  min-height: 64px;
  color: #0f172a;
  background: #ffffff;
  resize: none;
  box-shadow: inset 2px 2px 5px rgba(0,0,0,0.12);
  transition: all 0.15s ease;
}
textarea#cmd:focus {
  outline: none;
  border-color: #f59e0b;
  box-shadow: 0 0 0 3px rgba(245,158,11,0.35);
}

/* Neumorphic 1-Tap Touch Catalog Grid */
.pos-catalog-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(130px, 1fr));
  gap: 12px;
  margin-top: 10px;
}
.pos-item-tile {
  background: #e6edf5;
  border-radius: 14px;
  padding: 12px 10px;
  cursor: pointer;
  text-align: center;
  transition: all 0.15s ease;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-height: 85px;
  box-shadow: 5px 5px 10px var(--neu-dark-shadow), -5px -5px 10px var(--neu-light-shadow);
  border: 1px solid rgba(255,255,255,0.6);
}
.pos-item-tile:hover {
  transform: translateY(-2px);
  box-shadow: 7px 7px 14px var(--neu-dark-shadow), -7px -7px 14px var(--neu-light-shadow);
}
.pos-item-tile:active {
  box-shadow: inset 3px 3px 6px var(--neu-dark-shadow), inset -3px -3px 6px var(--neu-light-shadow);
  transform: translateY(0);
}
.pos-item-name {
  font-size: 13.5px;
  font-weight: 800;
  color: #0f172a;
  line-height: 1.25;
}
.pos-item-price {
  font-size: 14px;
  font-weight: 900;
  color: #059669;
  margin-top: 6px;
  font-variant-numeric: tabular-nums;
}

/* Catalog Category Chips */
.catalog-chip {
  background: #e6edf5;
  color: #475569;
  border: none;
  border-radius: 20px;
  padding: 5px 14px;
  font-size: 12px;
  font-weight: 800;
  cursor: pointer;
  box-shadow: 3px 3px 6px var(--neu-dark-shadow), -3px -3px 6px var(--neu-light-shadow);
  transition: all 0.15s ease;
}
.catalog-chip.active {
  background: #091a36;
  color: #ffffff;
  box-shadow: inset 2px 2px 4px rgba(0,0,0,0.4);
}

/* Right Panel: Neumorphic Digital Register Ticket */
.pos-ticket-pane {
  display: flex;
  flex-direction: column;
  background: var(--neu-surface);
  border-radius: 18px;
  box-shadow: 10px 10px 22px var(--neu-dark-shadow), -10px -10px 22px var(--neu-light-shadow);
  border: 1px solid rgba(255,255,255,0.8);
  overflow: hidden;
  position: sticky;
  top: 130px;
  height: calc(100vh - 145px);
}
.pos-ticket-header {
  background: #e6edf5;
  padding: 14px 18px;
  border-bottom: 1px solid rgba(0,0,0,0.06);
  display: flex;
  justify-content: space-between;
  align-items: center;
}
.pos-ticket-tabs {
  display: flex;
  gap: 6px;
  background: #dce5f0;
  padding: 3px;
  border-radius: 10px;
  box-shadow: inset 2px 2px 4px var(--neu-dark-shadow);
}
.pos-ticket-tab {
  border: none;
  background: transparent;
  padding: 5px 12px;
  border-radius: 8px;
  font-size: 12px;
  font-weight: 800;
  cursor: pointer;
  color: #64748b;
  transition: all 0.15s ease;
}
.pos-ticket-tab.active {
  background: #e6edf5;
  color: #0f172a;
  box-shadow: 2px 2px 5px var(--neu-dark-shadow), -2px -2px 5px var(--neu-light-shadow);
}
.pos-ticket-body {
  flex: 1;
  overflow-y: auto;
  padding: 16px 20px;
  background: #ffffff;
  border-radius: 14px;
  margin: 12px;
  box-shadow: inset 2px 2px 5px rgba(0,0,0,0.04);
}
.pos-ticket-footer {
  background: #e6edf5;
  border-top: 1px solid rgba(255,255,255,0.8);
  padding: 16px 18px;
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
  border-bottom: 2px solid #e2e8f0;
  font-size: 11.5px;
  color: #64748b;
  text-transform: uppercase;
  letter-spacing: 0.5px;
  text-align: left;
}
table.bill td {
  padding: 9px 6px;
  border-bottom: 1px dashed #e2e8f0;
}
table.bill td.n, table.bill th.n {
  text-align: right;
  font-variant-numeric: tabular-nums;
  font-weight: 700;
}

/* Order Totals */
.totals {
  margin-top: 12px;
  font-size: 14.5px;
  border-top: 1px solid #e2e8f0;
  padding-top: 10px;
}
.totals div {
  display: flex;
  justify-content: space-between;
  padding: 3px 0;
  color: #64748b;
}
.totals .grand {
  font-weight: 900;
  font-size: 26px;
  border-top: 2px solid #0f172a;
  margin-top: 6px;
  padding-top: 8px;
  color: var(--accent-cash);
}

/* Neumorphic 10% Pop Tactile Payment Buttons */
.pos-pay-bar {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 10px;
  margin-top: 10px;
}
.pos-pay-btn {
  border: none;
  padding: 12px 10px;
  border-radius: 12px;
  font-size: 14px;
  font-weight: 900;
  cursor: pointer;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 2px;
  transition: all 0.15s ease;
}
.pos-pay-btn:active {
  transform: scale(0.97);
}
.pos-pay-btn.cash {
  background: linear-gradient(145deg, #10b981, #059669);
  color: #fff;
  box-shadow: 4px 4px 10px rgba(5,150,105,0.35), -3px -3px 8px var(--neu-light-shadow);
}
.pos-pay-btn.upi {
  background: linear-gradient(145deg, #3b82f6, #1d4ed8);
  color: #fff;
  box-shadow: 4px 4px 10px rgba(37,99,235,0.35), -3px -3px 8px var(--neu-light-shadow);
}
.pos-pay-btn.udhaar {
  background: linear-gradient(145deg, #f59e0b, #d97706);
  color: #fff;
  box-shadow: 4px 4px 10px rgba(217,119,6,0.35), -3px -3px 8px var(--neu-light-shadow);
}
.pos-pay-btn.print {
  background: #e6edf5;
  color: #334155;
  box-shadow: 4px 4px 10px var(--neu-dark-shadow), -4px -4px 10px var(--neu-light-shadow);
}

/* Status Badges */
.badge {
  display: inline-block;
  padding: 2px 8px;
  border-radius: 999px;
  font-weight: 800;
  font-size: 11.5px;
  border: 1px solid;
}
.badge.pending { background: #fffbeb; color: #d97706; border-color: rgba(217,119,6,0.3); }
.badge.confirmed { background: #ecfdf5; color: #059669; border-color: rgba(5,150,105,0.3); }
.badge.disputed { background: #fef2f2; color: #dc2626; border-color: rgba(220,38,38,0.3); }

/* Modal Surface */
.modal {
  position: fixed; inset: 0;
  background: rgba(15,23,42,0.65);
  z-index: 100;
  overflow: auto;
  padding: 20px;
  backdrop-filter: blur(4px);
}
.sheet {
  background: #eef2f7;
  border-radius: 18px;
  padding: 24px;
  max-width: 820px;
  margin: 30px auto;
  box-shadow: 0 25px 50px -12px rgba(15,23,42,0.35);
  border: 1px solid rgba(255,255,255,0.8);
}

input.txt, select.uin, input.npin {
  font: inherit;
  font-size: 14px;
  padding: 8px 12px;
  border: 1px solid #cbd5e1;
  border-radius: 8px;
  background: #ffffff;
  color: #0f172a;
}
button, select { font: inherit; }
</style>'''

content = re.sub(r'<style>[\s\S]*?</style>', neumorphic_css, content, count=1)

# 2. Header: Add Custom Store Logo upload, Custom Shop Name, and "Powered by Wisperflow" co-branding
new_header_html = '''<header class="pos-header">
  <div class="pos-brand-row">
    <div class="pos-store-identity">
      <div class="pos-store-logo" id="storeLogoBadge" title="Click to change logo" onclick="document.getElementById('logoFileInput').click();">
        <span id="storeLogoIcon">🏪</span>
        <img id="storeLogoImg" style="display:none;" alt="Store Logo">
      </div>
      <input type="file" id="logoFileInput" accept="image/*" style="display:none;">
      <div class="pos-store-title">
        <h1 id="headerStoreName">Murugan Kirana Stores</h1>
        <div style="display:flex; align-items:center; gap:8px;">
          <span class="powered-badge">⚡ Powered by Wisperflow AI</span>
          <span style="font-size:11px; font-weight:700; color:#059669;">● 100% Offline Ready</span>
        </div>
      </div>
    </div>
    <div>
      <button id="openStoreModalBtn" class="pos-tab" style="background:#f59e0b; color:#000; font-weight:900; box-shadow:4px 4px 10px rgba(245,158,11,0.3), -3px -3px 8px #ffffff;">
        ✨ Register Store / Upload Bill
      </button>
    </div>
  </div>
  <div class="pos-nav-tabs">
    <button class="pos-tab active" data-tab="tab-billing">🛒 Counter Register</button>
    <button class="pos-tab" data-tab="tab-udhaar">📖 Udhaar Khata</button>
    <button class="pos-tab" data-tab="tab-inventory">📦 Stock &amp; Catalog</button>
    <button class="pos-tab" data-tab="tab-reports">📊 GST &amp; Reports</button>
    <button class="pos-tab" data-tab="tab-settings">⚙️ Settings &amp; Hardware</button>
  </div>
</header>'''

content = re.sub(r'<header class=.pos-header.>[\s\S]*?</header>', new_header_html, content, count=1)

# 3. Add Store Logo Upload & Header Synchronization JS logic
store_branding_js = '''
  /* Store Logo & Dynamic Branding Sync */
  function syncStoreBranding(){
    if(!engine || !engine.data) return;
    var sn = document.getElementById('headerStoreName');
    if(sn && engine.data.shop && engine.data.shop.name){
      sn.textContent = engine.data.shop.name;
    }
  }

  document.addEventListener('change', function(e){
    if(e.target && e.target.id === 'logoFileInput'){
      var file = e.target.files[0];
      if(!file) return;
      var reader = new FileReader();
      reader.onload = function(evt){
        var img = document.getElementById('storeLogoImg');
        var ico = document.getElementById('storeLogoIcon');
        if(img && ico){
          img.src = evt.target.result;
          img.style.display = 'block';
          ico.style.display = 'none';
          playSoundChime('success');
          note('Store logo updated!');
        }
      };
      reader.readAsDataURL(file);
    }
  });

  // Call syncStoreBranding on render
  var _brandRender = render;
  render = function(){
    _brandRender();
    syncStoreBranding();
  };
'''

content = content.replace("window.SolluBill={createEngine:createEngine,", store_branding_js + "\nwindow.SolluBill={createEngine:createEngine,")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Flux Neumorphic design system applied successfully.")
