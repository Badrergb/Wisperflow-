import re

path = r'd:\Wisperflow_hackathon\index.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Fix the null check in renderSnaps() at line ~3328
content = content.replace(
    "$('xSnaps').innerHTML=a.length?",
    "if($('xSnaps')) $('xSnaps').innerHTML=a.length?"
)

# 2. Fix the header to be clean, responsive, and prevent ugly wrapping
clean_header = """<header class="pos-header">
  <div style="display:flex; justify-content:space-between; align-items:center; width:100%; flex-wrap:wrap; gap:10px;">
    <div class="pos-brand">
      <h1 style="margin:0; font-size:20px; font-weight:800; display:flex; align-items:center; gap:8px;">
        ⚡ Wisperflow <span style="font-weight:400; font-size:14px; opacity:0.85; background:rgba(255,255,255,0.1); padding:2px 8px; border-radius:6px;">POS</span>
      </h1>
      <span class="badge-offline">● Offline Active</span>
    </div>
    <div style="display:flex; gap:8px; align-items:center;">
      <button id="openStoreModalBtn" style="background:#f59e0b; color:#000; font-weight:800; font-size:13px; border:none; border-radius:8px; padding:8px 14px; cursor:pointer; display:flex; align-items:center; gap:6px; box-shadow:0 2px 4px rgba(245,158,11,0.3);">
        ✨ Register Store / Upload Bill
      </button>
    </div>
  </div>
  <div class="pos-nav-tabs" style="margin-top:8px; width:100%; overflow-x:auto; padding-bottom:2px;">
    <button class="pos-tab active" data-tab="tab-billing">🛒 Counter Register</button>
    <button class="pos-tab" data-tab="tab-udhaar">📖 Udhaar Khata</button>
    <button class="pos-tab" data-tab="tab-inventory">📦 Stock &amp; Catalog</button>
    <button class="pos-tab" data-tab="tab-reports">📊 GST &amp; Reports</button>
    <button class="pos-tab" data-tab="tab-settings">⚙️ Settings &amp; Hardware</button>
  </div>
</header>"""

content = re.sub(r'<header class=.pos-header.>[\s\S]*?</header>', clean_header, content, count=1)

# 3. Fix the Hero Voice Terminal buttons and layout (perfect alignment, identical 42px height, no weird wrapping)
old_voice_hero_match = re.search(r'<div class=.voice-hero.>[\s\S]*?</div>\s*</div>\s*<!-- Assistant Message Card -->', content)
if old_voice_hero_match:
    clean_voice_hero = """<div class="voice-hero">
      <div class="voice-hero-top">
        <div style="font-weight:800; font-size:13px; text-transform:uppercase; letter-spacing:0.5px; opacity:0.9; display:flex; align-items:center; gap:6px;">
          <span>🎙️ Voice Terminal (Tamil · Tanglish · English)</span>
        </div>
        <div style="display:flex; gap:8px; align-items:center;">
          <button id="muteBtn" data-act="mute" style="background:rgba(255,255,255,0.12); border:1px solid rgba(255,255,255,0.2); color:#fff; font-size:12px; padding:5px 10px; border-radius:6px; cursor:pointer;">🔊 Voice on</button>
          <select id="langSel" style="background:rgba(255,255,255,0.12); color:#fff; border:1px solid rgba(255,255,255,0.2); font-size:12px; padding:5px 8px; border-radius:6px;">
            <option value="auto">Auto Language</option>
            <option value="ta">தமிழ் (Tamil)</option>
            <option value="en">English</option>
          </select>
        </div>
      </div>

      <div class="pos-slot-bar" id="slotIndicator" style="margin-bottom:10px;">
        <span style="font-size:12px; font-weight:800; color:#f59e0b;">LIVE:</span>
        <span id="slotItem" class="pos-slot-badge">🛍️ Item: <i>Waiting...</i></span>
        <span id="slotQty" class="pos-slot-badge">⚖️ Qty: <i>--</i></span>
        <span id="slotRate" class="pos-slot-badge">🏷️ Price: <i>--</i></span>
        <span id="slotTotal" class="pos-slot-badge" style="background:#059669; color:#fff;">💰 Total: ₹0</span>
      </div>

      <div id="cmdCard">
        <textarea id="cmd" rows="2" autofocus placeholder="Speak order: '2 kg rice, 1 sunflower oil, Ramesh credit 100' or '20 rs jeera'"></textarea>
      </div>

      <div style="display:flex; gap:10px; align-items:center; margin-top:12px; flex-wrap:wrap;">
        <button id="micBtn" style="background:#2563eb; color:#fff; font-weight:800; font-size:14px; padding:10px 20px; height:42px; border-radius:8px; border:none; cursor:pointer; display:inline-flex; align-items:center; gap:6px; box-shadow:0 2px 6px rgba(37,99,235,0.3);">
          🎤 Speak
        </button>
        <button id="sendBtn" data-act="send" style="background:#f59e0b; color:#000; font-weight:800; font-size:14px; padding:10px 20px; height:42px; border-radius:8px; border:none; cursor:pointer; display:inline-flex; align-items:center; gap:6px; box-shadow:0 2px 6px rgba(245,158,11,0.3);">
          ⚡ Bill Order (Enter)
        </button>
        <button id="exBtn" data-act="example" style="background:rgba(255,255,255,0.12); border:1px solid rgba(255,255,255,0.25); color:#fff; font-size:13px; padding:10px 16px; height:42px; border-radius:8px; cursor:pointer; display:inline-flex; align-items:center;">
          ✨ Try Example
        </button>
      </div>
      <div id="voiceNote" style="font-size:12px; color:#94a3b8; margin-top:8px;"></div>
    </div>
    <!-- Assistant Message Card -->"""
    content = content[:old_voice_hero_match.start()] + clean_voice_hero + content[old_voice_hero_match.end()-len('<!-- Assistant Message Card -->'):]

# 4. Fix Quick Catalog Header Buttons to be clean high-contrast chips
old_catalog_header = '<div style="display:flex; justify-content:space-between; align-items:center;">\n        <h2>⚡ Fast Touch Catalog (1-Tap Add)</h2>\n        <div style="display:flex; gap:4px;">\n          <button class="pos-tab preset-btn" data-shop="kirana" style="font-size:12px; padding:3px 8px;">Kirana</button>\n          <button class="pos-tab preset-btn" data-shop="mandi" style="font-size:12px; padding:3px 8px;">Mandi</button>\n          <button class="pos-tab preset-btn" data-shop="pharmacy" style="font-size:12px; padding:3px 8px;">Pharma</button>\n          <button class="pos-tab preset-btn" data-shop="bakery" style="font-size:12px; padding:3px 8px;">Bakery</button>\n        </div>\n      </div>'

new_catalog_header = """<div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:6px; flex-wrap:wrap; gap:8px;">
        <h2 style="margin:0; font-size:16px;">⚡ Fast Touch Catalog (1-Tap Add)</h2>
        <div style="display:flex; gap:6px;">
          <button class="catalog-chip active" data-shop="kirana">🏪 Kirana</button>
          <button class="catalog-chip" data-shop="mandi">🥬 Mandi</button>
          <button class="catalog-chip" data-shop="pharmacy">💊 Pharma</button>
          <button class="catalog-chip" data-shop="bakery">☕ Bakery</button>
        </div>
      </div>"""

if old_catalog_header in content:
    content = content.replace(old_catalog_header, new_catalog_header)

# 5. Add styling for .catalog-chip in <style>
chip_css = """
/* Catalog Category Chips */
.catalog-chip {
  background: #f1f5f9;
  color: #334155;
  border: 1px solid #cbd5e1;
  border-radius: 20px;
  padding: 4px 12px;
  font-size: 12px;
  font-weight: 700;
  cursor: pointer;
  transition: all 0.15s ease;
}
.catalog-chip:hover {
  background: #e2e8f0;
  color: #0f172a;
}
.catalog-chip.active {
  background: #091e42;
  color: #ffffff;
  border-color: #091e42;
}
"""
content = content.replace('button, select { font: inherit; }', 'button, select { font: inherit; }\n' + chip_css)

# 6. Ensure renderQuickCatalog() also runs immediately after DOM load
content = content.replace(
    "render = function(){\n    _origRender();\n    renderQuickCatalog();\n  };",
    "render = function(){\n    _origRender();\n    renderQuickCatalog();\n  };\n  setTimeout(renderQuickCatalog, 100);"
)

# 7. Add click handler for .catalog-chip
chip_click_handler = """
  document.addEventListener('click', function(e){
    var chip = e.target.closest('.catalog-chip');
    if(chip && chip.getAttribute('data-shop')){
      document.querySelectorAll('.catalog-chip').forEach(function(c){ c.classList.remove('active'); });
      chip.classList.add('active');
      var storeKey = chip.getAttribute('data-shop');
      var preset = STORE_PRESETS[storeKey];
      if(preset && engine){
        engine.data.shop.name = preset.name;
        preset.items.forEach(function(pIt){
          var exists = engine.data.items.some(function(it){ return it.id === pIt.id; });
          if(!exists){
            var copy = Object.assign({}, pIt);
            copy.stock = 50; copy.low = 5;
            engine.data.items.unshift(copy);
          }
        });
        persist(); render();
        playSoundChime('success');
      }
    }
  });
"""

content = content.replace("window.SolluBill={createEngine:createEngine,", chip_click_handler + "\nwindow.SolluBill={createEngine:createEngine,")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Visual perfection script executed successfully.")
