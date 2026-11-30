import re

path = r'd:\Wisperflow_hackathon\index.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update the CSS to a true modern POS terminal theme (Square/Toast inspired)
pos_css = """<style>
:root{
  --pos-bg:#0f172a; --pos-canvas:#f1f5f9; --pos-card:#ffffff; --pos-border:#e2e8f0;
  --pos-primary:#2563eb; --pos-primary-hover:#1d4ed8;
  --pos-success:#059669; --pos-success-bg:#ecfdf5;
  --pos-warning:#d97706; --pos-warning-bg:#fffbeb;
  --pos-danger:#dc2626; --pos-danger-bg:#fef2f2;
  --pos-text:#0f172a; --pos-muted:#64748b;
  --pos-ticket-bg:#ffffff;
}
*{box-sizing:border-box}
html,body{margin:0;padding:0;background:var(--pos-canvas);color:var(--pos-text);font-family:-apple-system,BlinkMacSystemFont,"Inter","Segoe UI","Noto Sans Tamil",system-ui,sans-serif;-webkit-font-smoothing:antialiased}

/* Header */
.pos-header{background:#0a192f;color:#fff;padding:10px 18px;display:flex;justify-content:space-between;align-items:center;border-bottom:3px solid #ffbf00;box-shadow:0 4px 12px rgba(0,0,0,0.15);position:sticky;top:0;z-index:40}
.pos-brand{display:flex;align-items:center;gap:12px}
.pos-brand h1{margin:0;font-size:22px;font-weight:900;letter-spacing:-0.5px;display:flex;align-items:center;gap:6px}
.pos-brand span.badge-offline{background:#10b981;color:#fff;font-size:11px;font-weight:800;padding:2px 8px;border-radius:12px;letter-spacing:0.5px;text-transform:uppercase}
.pos-nav-tabs{display:flex;gap:6px}
.pos-tab{background:rgba(255,255,255,0.08);color:#cbd5e1;border:1px solid rgba(255,255,255,0.15);padding:7px 14px;border-radius:8px;font-size:14px;font-weight:700;cursor:pointer;transition:all 0.15s ease}
.pos-tab:hover{background:rgba(255,255,255,0.15);color:#fff}
.pos-tab.active{background:#ffbf00;color:#000;border-color:#ffbf00;font-weight:900}

/* POS Workspace Grid */
.pos-layout{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(380px,0.75fr);gap:16px;padding:14px;max-width:1500px;margin:0 auto;height:calc(100vh - 65px)}
@media (max-width:980px){.pos-layout{grid-template-columns:1fr;height:auto}}

/* Left Panel: Terminal & Catalog */
.pos-terminal-pane{display:flex;flex-direction:column;gap:12px;overflow-y:auto;padding-right:4px}
.pos-card{background:var(--pos-card);border:1px solid var(--pos-border);border-radius:12px;padding:14px;box-shadow:0 1px 3px rgba(0,0,0,0.04)}
.pos-card h2{margin:0 0 10px;font-size:17px;font-weight:800;color:#1e293b;display:flex;align-items:center;gap:6px}

/* Voice Terminal Hero */
.voice-hero{background:linear-gradient(135deg, #1e3a8a 0%, #172554 100%);color:#fff;border-radius:14px;padding:16px;box-shadow:0 10px 25px -5px rgba(30,58,138,0.25)}
.voice-hero-top{display:flex;justify-content:space-between;align-items:center;margin-bottom:12px}
.voice-pulse-btn{background:#3b82f6;color:#fff;border:none;border-radius:50px;padding:10px 22px;font-size:16px;font-weight:800;cursor:pointer;display:flex;align-items:center;gap:8px;box-shadow:0 0 0 0 rgba(59,130,246,0.7);transition:all 0.2s}
.voice-pulse-btn.listening{background:#ef4444;animation:pulse-red 1.5s infinite}
@keyframes pulse-red{0%{box-shadow:0 0 0 0 rgba(239,68,68,0.7)}70%{box-shadow:0 0 0 14px rgba(239,68,68,0)}100%{box-shadow:0 0 0 0 rgba(239,68,68,0)}}

/* Slot visualizer */
.pos-slot-bar{display:flex;gap:8px;background:rgba(255,255,255,0.1);padding:8px 12px;border-radius:8px;border:1px solid rgba(255,255,255,0.15);flex-wrap:wrap;align-items:center}
.pos-slot-badge{background:#fff;color:#0f172a;padding:3px 8px;border-radius:6px;font-size:13px;font-weight:700}

/* Command box */
textarea#cmd{width:100%;font:inherit;font-size:18px;line-height:1.4;padding:10px 12px;border:2px solid rgba(255,255,255,0.2);border-radius:8px;min-height:60px;color:#0f172a;background:#fff;resize:none}
textarea#cmd:focus{outline:3px solid #ffbf00;border-color:#ffbf00}

/* Quick Touch Catalog Grid */
.pos-catalog-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(120px,1fr));gap:8px;margin-top:8px}
.pos-item-tile{background:#fff;border:1px solid #cbd5e1;border-radius:10px;padding:10px;cursor:pointer;text-align:center;transition:all 0.15s ease;display:flex;flex-direction:column;justify-content:space-between;min-height:75px}
.pos-item-tile:hover{border-color:#2563eb;transform:translateY(-2px);box-shadow:0 4px 6px -1px rgba(0,0,0,0.08)}
.pos-item-tile:active{transform:scale(0.97)}
.pos-item-name{font-size:14px;font-weight:800;color:#1e293b;line-height:1.2}
.pos-item-price{font-size:14px;font-weight:900;color:#059669;margin-top:4px}

/* Right Panel: The Order Ticket (Register) */
.pos-ticket-pane{display:flex;flex-direction:column;background:var(--pos-ticket-bg);border:1px solid #cbd5e1;border-radius:14px;box-shadow:0 10px 25px -5px rgba(0,0,0,0.08);overflow:hidden;position:sticky;top:70px;height:calc(100vh - 85px)}
.pos-ticket-header{background:#f8fafc;padding:12px 16px;border-bottom:1px solid #e2e8f0;display:flex;justify-content:space-between;align-items:center}
.pos-ticket-tabs{display:flex;gap:4px;background:#e2e8f0;padding:3px;border-radius:8px}
.pos-ticket-tab{border:none;background:transparent;padding:4px 10px;border-radius:6px;font-size:12px;font-weight:800;cursor:pointer;color:#64748b}
.pos-ticket-tab.active{background:#fff;color:#0f172a;box-shadow:0 1px 2px rgba(0,0,0,0.1)}

.pos-ticket-body{flex:1;overflow-y:auto;padding:12px 16px}
.pos-ticket-footer{background:#f8fafc;border-top:2px solid #e2e8f0;padding:14px 16px}

/* Receipt lines */
table.bill{width:100%;border-collapse:collapse;font-size:15px}
table.bill th{background:#f1f5f9;padding:6px;border-bottom:2px solid #cbd5e1;font-size:12px;color:#475569;text-transform:uppercase;text-align:left}
table.bill td{padding:8px 6px;border-bottom:1px solid #e2e8f0}
table.bill td.n,table.bill th.n{text-align:right;font-variant-numeric:tabular-nums}
table.bill tr.unres td{background:#fffbeb;color:#92400e}

.totals{margin-top:8px;font-size:16px}
.totals div{display:flex;justify-content:space-between;padding:2px 0}
.totals .grand{font-weight:900;font-size:26px;border-top:2px solid #0f172a;padding-top:6px;color:#059669}

/* Large Sticky Payment Bar */
.pos-pay-bar{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:12px}
.pos-pay-btn{border:none;padding:12px 8px;border-radius:10px;font-size:15px;font-weight:900;cursor:pointer;display:flex;flex-direction:column;align-items:center;gap:2px;transition:all 0.15s ease}
.pos-pay-btn.cash{background:#059669;color:#fff}
.pos-pay-btn.cash:hover{background:#047857}
.pos-pay-btn.upi{background:#2563eb;color:#fff}
.pos-pay-btn.upi:hover{background:#1d4ed8}
.pos-pay-btn.udhaar{background:#d97706;color:#fff}
.pos-pay-btn.udhaar:hover{background:#b45309}
.pos-pay-btn.print{background:#475569;color:#fff}
.pos-pay-btn.print:hover{background:#334155}

/* Badges & Modals */
.badge{display:inline-block;padding:2px 8px;border-radius:999px;font-weight:800;font-size:12px;border:1px solid}
.badge.pending{background:#fffbeb;color:#d97706;border-color:#d97706}
.badge.confirmed{background:#ecfdf5;color:#059669;border-color:#059669}
.badge.disputed{background:#fef2f2;color:#dc2626;border-color:#dc2626}
.modal{position:fixed;inset:0;background:rgba(15,23,42,0.65);z-index:90;overflow:auto;padding:14px;backdrop-filter:blur(3px)}
.sheet{background:#fff;border-radius:14px;padding:20px;max-width:820px;margin:30px auto;box-shadow:0 25px 50px rgba(0,0,0,0.3)}

/* Hidden elements maintained for engine compatibility */
.engine-compat-hidden{display:none!important}
button,select{font:inherit}
</style>"""

# Replace <style> block
content = re.sub(r'<style>[\s\S]*?</style>', pos_css, content, count=1)

# 2. Update Header HTML with POS Navigation Tabs and Store Selector
new_header = """<header class="pos-header">
  <div class="pos-brand">
    <h1>⚡ Wisperflow <span style="font-weight:400; font-size:16px; opacity:0.85;">POS Terminal</span></h1>
    <span class="badge-offline">● 100% Offline Active</span>
  </div>
  <div class="pos-nav-tabs">
    <button class="pos-tab active" data-tab="tab-billing">🛒 Counter Register</button>
    <button class="pos-tab" data-tab="tab-udhaar">📖 Udhaar Khata</button>
    <button class="pos-tab" data-tab="tab-inventory">📦 Stock &amp; Catalog</button>
    <button class="pos-tab" data-tab="tab-reports">📊 GST &amp; Reports</button>
    <button class="pos-tab" data-tab="tab-settings">⚙️ Settings</button>
  </div>
  <div>
    <button id="openStoreModalBtn" style="background:#ffbf00; color:#000; font-weight:900; font-size:13px; border:none; border-radius:6px; padding:7px 14px; cursor:pointer;">✨ Register Store / Upload Bill</button>
  </div>
</header>"""

content = re.sub(r'<header[\s\S]*?</header>', new_header, content, count=1)

# 3. Restructure main layout to Two-Panel POS Workspace
# Let's inspect where main.grid starts and replace it with professional two-panel POS layout
# Left side: Voice Hero, Assistant reply, Quick items grid, and tab views
# Right side: Order Ticket with #draft, subtotal, customer select, and #phoneCol toggle!
new_main_layout = """<main class="pos-layout">
  <!-- LEFT PANEL: Voice Terminal & Workspace -->
  <section class="pos-terminal-pane" aria-label="Terminal">
    <!-- Hero Voice Box -->
    <div class="voice-hero">
      <div class="voice-hero-top">
        <div style="font-weight:800; font-size:14px; text-transform:uppercase; letter-spacing:0.5px; opacity:0.9;">🎙️ Vernacular Voice Engine (Tamil / English)</div>
        <div style="display:flex; gap:6px; align-items:center;">
          <button id="muteBtn" data-act="mute" style="background:rgba(255,255,255,0.15); border:none; color:#fff; font-size:12px; padding:4px 8px; border-radius:6px; cursor:pointer;">🔊 Voice on</button>
          <select id="langSel" style="background:rgba(255,255,255,0.15); color:#fff; border:none; font-size:12px; padding:4px 6px; border-radius:6px;">
            <option value="auto">Language: Auto</option>
            <option value="ta">தமிழ்</option>
            <option value="en">English</option>
          </select>
        </div>
      </div>

      <div class="pos-slot-bar" id="slotIndicator" style="margin-bottom:10px;">
        <span style="font-size:12px; font-weight:800; color:#ffbf00;">SLOT:</span>
        <span id="slotItem" class="pos-slot-badge">🛍️ Item: <i>Waiting...</i></span>
        <span id="slotQty" class="pos-slot-badge">⚖️ Qty: <i>--</i></span>
        <span id="slotRate" class="pos-slot-badge">🏷️ Price: <i>--</i></span>
        <span id="slotTotal" class="pos-slot-badge" style="background:#059669; color:#fff;">💰 ₹0</span>
      </div>

      <div id="cmdCard">
        <textarea id="cmd" rows="2" autofocus placeholder="Speak order: '2 kg rice, 1 sunflower oil, Ramesh credit 100' or '20 rs jeera'"></textarea>
      </div>

      <div style="display:flex; justify-content:space-between; align-items:center; margin-top:10px;">
        <div style="display:flex; gap:8px;">
          <button id="sendBtn" class="voice-pulse-btn" data-act="send" style="background:#ffbf00; color:#000;">⚡ Bill (Enter)</button>
          <button id="exBtn" data-act="example" style="background:rgba(255,255,255,0.15); border:none; color:#fff; font-size:13px; padding:8px 12px; border-radius:8px; cursor:pointer;">✨ Try Example</button>
        </div>
        <div id="voiceNote" style="font-size:13px; opacity:0.85;"></div>
      </div>
    </div>

    <!-- Assistant Message Card -->
    <div class="pos-card" id="replyCard">
      <h2>🤖 Assistant / உதவியாளர்</h2>
      <div id="youSaid" class="small" style="color:#64748b; font-size:13px;"></div>
      <div id="reply" style="font-size:18px; font-weight:700; color:#1e293b; margin:4px 0;" aria-live="polite"></div>
      <div id="replyActions" class="row"></div>
    </div>

    <!-- Fast-Touch Quick Item Tiles Catalog -->
    <div class="pos-card" id="quickCatalogCard">
      <div style="display:flex; justify-content:space-between; align-items:center;">
        <h2>⚡ Fast Touch Catalog (1-Tap Add)</h2>
        <div style="display:flex; gap:4px;">
          <button class="pos-tab preset-btn" data-shop="kirana" style="font-size:12px; padding:3px 8px;">Kirana</button>
          <button class="pos-tab preset-btn" data-shop="mandi" style="font-size:12px; padding:3px 8px;">Mandi</button>
          <button class="pos-tab preset-btn" data-shop="pharmacy" style="font-size:12px; padding:3px 8px;">Pharma</button>
          <button class="pos-tab preset-btn" data-shop="bakery" style="font-size:12px; padding:3px 8px;">Bakery</button>
        </div>
      </div>
      <div class="pos-catalog-grid" id="quickItemsContainer">
        <!-- Injected dynamically from inventory -->
      </div>
    </div>

    <!-- Sub-tab Views -->
    <div id="alerts"></div>
    <div id="banner"></div>

    <div class="pos-card" id="udhaarViewCard" style="display:none;">
      <h2>📖 Udhaar Khata (Customer Credit Ledger)</h2>
      <div id="collect"></div>
      <div id="ledger" style="margin-top:14px;"></div>
    </div>

    <div class="pos-card" id="inventoryViewCard" style="display:none;">
      <h2>📦 Stock &amp; Inventory Management</h2>
      <div id="priceTable"></div>
      <div class="row" style="margin-top:10px;">
        <input id="newName" class="txt" style="width:180px; padding:6px;" placeholder="New item name">
        <input id="newPrice" class="npin" type="number" min="0.01" step="0.5" placeholder="Price ₹" style="width:90px; padding:6px;">
        <select id="newUnit" class="uin" style="padding:6px;"></select>
        <button data-act="additem" style="background:#2563eb; color:#fff; border:none; padding:6px 14px; border-radius:6px; font-weight:700;">+ Add</button>
      </div>
      <div id="bCard" style="margin-top:14px;"></div>
    </div>

    <div class="pos-card" id="reportsViewCard" style="display:none;">
      <h2>📊 GST Invoices &amp; Daily Sales Report</h2>
      <div class="row" style="margin-top:0"><label for="repPeriod" class="small">Period:</label>
        <select id="repPeriod" style="padding:4px 8px; border-radius:6px;"><option value="1">Today</option><option value="7">Last 7 days</option><option value="30">Last 30 days</option><option value="0">All time</option></select>
      </div>
      <div id="summary" style="margin-top:10px;"></div>
      <div id="reportBox"></div>
    </div>

    <div class="pos-card" id="settingsViewCard" style="display:none;">
      <h2>⚙️ Shop Settings &amp; Hardware Connections</h2>
      <div class="card set" style="border:none; padding:0; box-shadow:none;">
        <label>Shop name <input class="txt" id="shName" type="text" placeholder="e.g. Murugan Stores" style="width:100%; max-width:350px; padding:6px;"></label>
        <label>Address <input class="txt" id="shAddr" type="text" style="width:100%; max-width:350px; padding:6px;"></label>
        <label>Phone <input class="txt" id="shPhone" type="text" style="width:100%; max-width:350px; padding:6px;"></label>
        <label>GSTIN <input class="txt" id="shGstin" type="text" style="width:100%; max-width:350px; padding:6px;"></label>
        <label><input type="checkbox" id="setEnter"> Enter sends the command</label>
        <label><input type="checkbox" id="setLoyalty" checked> ⭐ Enable Customer Loyalty Rewards</label>
        <label><input type="checkbox" id="setAi"> Use optional AI helper for unrecognized speech</label>
        <input class="txt" id="setKey" type="password" style="display:none;">
        <input class="txt" id="setModel" type="text" style="display:none;">
      </div>
      <div class="card tests" style="border:none; padding:0; box-shadow:none; margin-top:14px;">
        <div class="row">
          <button id="undoBtn" data-act="undo">↶ Undo</button>
          <button id="testBtn" data-act="tests">Run 41 tests</button>
          <button id="resetBtn" data-act="reset" class="bad">Reset demo</button>
          <input type="file" id="impFile" accept=".json,application/json" style="display:none">
        </div>
        <div id="testOut" style="margin-top:8px;"></div>
      </div>
      <div id="xFields" style="margin-top:14px;"></div>
    </div>
  </section>

  <!-- RIGHT PANEL: The Active Order Register Ticket -->
  <aside class="pos-ticket-pane" aria-label="Register Ticket">
    <div class="pos-ticket-header">
      <div style="font-weight:900; font-size:16px; color:#0f172a; display:flex; align-items:center; gap:6px;">
        <span>🧾 Current Order Ticket</span>
      </div>
      <div class="pos-ticket-tabs">
        <button id="showTicketBtn" class="pos-ticket-tab active" onclick="switchRightPane('ticket')">Register</button>
        <button id="showPhoneBtn" class="pos-ticket-tab" onclick="switchRightPane('phone')">📱 Customer WhatsApp</button>
      </div>
    </div>

    <!-- Active Ticket View -->
    <div id="rightTicketView" class="pos-ticket-body">
      <div id="draft"></div>
    </div>

    <!-- Customer Phone Mockup (Toggled) -->
    <div id="rightPhoneView" class="pos-ticket-body" style="display:none; background:#0f172a; padding:12px;">
      <div style="margin-bottom:8px;">
        <select id="phoneSel" style="width:100%; font-size:14px; padding:6px; border-radius:6px; background:#1e293b; color:#fff; border:1px solid #334155;"></select>
      </div>
      <div class="phone" style="border:none; box-shadow:none; padding:0;">
        <div class="screen" id="phoneBody"></div>
      </div>
    </div>

    <!-- Sticky Bottom Charge Bar -->
    <div class="pos-ticket-footer">
      <div class="pos-pay-bar">
        <button class="pos-pay-btn cash" onclick="engine && engine.say('yes');">
          <span>💵 CASH COLLECT</span>
          <span style="font-size:11px; opacity:0.85;">Say "yes" / Confirm</span>
        </button>
        <button class="pos-pay-btn upi" data-xact="upi">
          <span>📱 UPI QR CODE</span>
          <span style="font-size:11px; opacity:0.85;">Instant QR Pay</span>
        </button>
        <button class="pos-pay-btn udhaar" onclick="document.getElementById('cmd').value='Ramesh credit 100'; document.getElementById('sendBtn').click();">
          <span>📖 RECORD UDHAAR</span>
          <span style="font-size:11px; opacity:0.85;">Save Credit Khata</span>
        </button>
        <button class="pos-pay-btn print" data-xact="thermal">
          <span>🖨️ PRINT BILL</span>
          <span style="font-size:11px; opacity:0.85;">Bluetooth / PDF</span>
        </button>
      </div>
    </div>
  </aside>
</main>"""

# Replace main.grid with new_main_layout
content = re.sub(r'<main class=.grid.>[\s\S]*?</main>', new_main_layout, content, count=1)

# 4. Add dynamic quick catalog tiles injection & tab switching functions
pos_helpers = """
  /* POS Fast Touch Catalog & Pane Switcher */
  function renderQuickCatalog(){
    var container = document.getElementById('quickItemsContainer');
    if(!container || !engine || !engine.data) return;
    var items = engine.data.items.slice(0, 12);
    container.innerHTML = '';
    items.forEach(function(it){
      var div = document.createElement('div');
      div.className = 'pos-item-tile';
      div.innerHTML = '<div class="pos-item-name">' + esc(it.en) + (it.ta ? ' <span style="font-size:11px; font-weight:400; color:#64748b;">(' + esc(it.ta) + ')</span>' : '') + '</div>' +
                      '<div class="pos-item-price">' + money(it.price) + ' <span style="font-size:11px; font-weight:400; color:#64748b;">/' + esc(it.unit) + '</span></div>';
      div.onclick = function(){
        if(engine){
          var res = engine.say('1 ' + it.en, curLang);
          afterEngine(res, '1 ' + it.en);
          playSoundChime('add');
        }
      };
      container.appendChild(div);
    });
  }

  function switchRightPane(mode){
    var tV = document.getElementById('rightTicketView');
    var pV = document.getElementById('rightPhoneView');
    var tB = document.getElementById('showTicketBtn');
    var pB = document.getElementById('showPhoneBtn');
    if(mode === 'phone'){
      if(tV) tV.style.display = 'none';
      if(pV) pV.style.display = 'block';
      if(tB) tB.classList.remove('active');
      if(pB) pB.classList.add('active');
      renderPhone();
    } else {
      if(tV) tV.style.display = 'block';
      if(pV) pV.style.display = 'none';
      if(tB) tB.classList.add('active');
      if(pB) pB.classList.remove('active');
    }
  }

  // Hook renderQuickCatalog on each render()
  var _origRender = render;
  render = function(){
    _origRender();
    renderQuickCatalog();
  };
"""

content = content.replace("window.SolluBill={createEngine:createEngine,", pos_helpers + "\nwindow.SolluBill={createEngine:createEngine,")

# 5. Connect POS Navigation Tabs to view switching
nav_handler = """
  document.addEventListener('click', function(e){
    var tab = e.target.closest('.pos-tab');
    if(tab && tab.getAttribute('data-tab')){
      document.querySelectorAll('.pos-tab').forEach(function(t){ t.classList.remove('active'); });
      tab.classList.add('active');
      var tId = tab.getAttribute('data-tab');

      var regPane = document.getElementById('quickCatalogCard');
      var heroPane = document.querySelector('.voice-hero');
      var udhView = document.getElementById('udhaarViewCard');
      var invView = document.getElementById('inventoryViewCard');
      var repView = document.getElementById('reportsViewCard');
      var setView = document.getElementById('settingsViewCard');

      if(regPane) regPane.style.display = (tId === 'tab-billing') ? 'block' : 'none';
      if(heroPane) heroPane.style.display = (tId === 'tab-billing') ? 'block' : 'none';
      if(udhView) udhView.style.display = (tId === 'tab-udhaar') ? 'block' : 'none';
      if(invView) invView.style.display = (tId === 'tab-inventory') ? 'block' : 'none';
      if(repView) repView.style.display = (tId === 'tab-reports') ? 'block' : 'none';
      if(setView) setView.style.display = (tId === 'tab-settings') ? 'block' : 'none';
    }
  });
"""

content = content.replace("window.SolluBill={createEngine:createEngine,", nav_handler + "\nwindow.SolluBill={createEngine:createEngine,")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("POS terminal rebuild complete.")
