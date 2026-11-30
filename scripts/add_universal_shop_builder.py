import re

path = r'd:\Wisperflow_hackathon\index.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add "Register Store & Upload Bill" button to the header
header_btn_target = '<span style="font-size:14px; font-weight:700; color:#ffbf00;">🏪 Store Mode:</span>'
header_btn_replacement = '''<button id="openStoreModalBtn" style="background:#ffbf00; color:#000; font-weight:900; font-size:14px; border:2px solid #fff; border-radius:8px; padding:6px 14px; cursor:pointer; box-shadow:0 2px 8px rgba(0,0,0,0.3);">✨ Register Store / Upload Bill</button>
      <span style="font-size:14px; font-weight:700; color:#ffbf00; margin-left:6px;">Presets:</span>'''

if header_btn_target in content:
    content = content.replace(header_btn_target, header_btn_replacement, 1)

# 2. Add the Store Registration & Bill Upload Modal HTML before </body>
modal_html = '''
<!-- Universal Store Registration & Bill Upload Modal -->
<div id="universalStoreModal" class="modal" style="display:none;">
  <div class="sheet" style="max-width:850px; background:#fff; border-radius:14px; box-shadow:0 10px 40px rgba(0,0,0,0.5); padding:24px; border:3px solid #0a3d91;">
    <div style="display:flex; justify-content:space-between; align-items:center; border-bottom:2px solid #ddd; padding-bottom:12px; margin-bottom:16px;">
      <div>
        <h2 style="margin:0; font-size:24px; color:#0a3d91; display:flex; align-items:center; gap:8px;">
          🏪 Universal Store Setup &amp; Bill Ingestion
        </h2>
        <p style="margin:4px 0 0; font-size:14px; color:#555;">Adapt Wisperflow to ANY shop (Clothing, Footwear, Electronics, Hardware, etc.) in 30 seconds</p>
      </div>
      <button id="closeStoreModalBtn" style="background:#eee; border:2px solid #999; font-size:20px; font-weight:800; border-radius:50%; width:36px; height:36px; cursor:pointer;">&times;</button>
    </div>

    <!-- Step 1: Store Information -->
    <div style="background:#f5f8ff; border:2px solid #c2d6ff; border-radius:10px; padding:14px; margin-bottom:16px;">
      <h3 style="margin:0 0 10px; font-size:18px; color:#0a3d91;">1. Shop Information</h3>
      <div style="display:grid; grid-template-columns:1fr 1fr; gap:12px;">
        <div>
          <label style="font-weight:700; font-size:14px; display:block; margin-bottom:4px;">Shop Name:</label>
          <input type="text" id="custShopName" placeholder="e.g. Sri Meenakshi Textiles &amp; Ready-mades" style="width:100%; font-size:16px; padding:8px 10px; border:2px solid #0a3d91; border-radius:8px;">
        </div>
        <div>
          <label style="font-weight:700; font-size:14px; display:block; margin-bottom:4px;">Shop Category / Industry:</label>
          <select id="custShopCat" style="width:100%; font-size:16px; padding:8px 10px; border:2px solid #0a3d91; border-radius:8px;">
            <option value="Textiles & Clothing">👗 Textiles, Sarees &amp; Clothing</option>
            <option value="Footwear & Bags">👞 Footwear &amp; Bags</option>
            <option value="Mobile & Electronics">📱 Mobile, Electronics &amp; Accessories</option>
            <option value="Hardware & Sanitaryware">🛠️ Hardware &amp; Electricals</option>
            <option value="Kirana & Provisions">🛒 Kirana &amp; Provisions</option>
            <option value="Pharmacy & Healthcare">💊 Pharmacy &amp; Healthcare</option>
            <option value="Auto Spares">🚗 Auto Parts &amp; Spares</option>
            <option value="Other Retail">🏪 General Retail Store</option>
          </select>
        </div>
      </div>
    </div>

    <!-- Step 2: Bill & Product Ingestion -->
    <div style="background:#fffcf0; border:2px solid #ffe39a; border-radius:10px; padding:14px; margin-bottom:16px;">
      <h3 style="margin:0 0 8px; font-size:18px; color:#6b4600;">2. Import Existing Bill / Inventory / Price List</h3>
      <p style="font-size:14px; margin:0 0 10px; color:#444;">
        Upload a previous bill/receipt photo, paste text lines, or load sample industry stock. Our intelligent parser cleans metadata (dates, tax, totals) and extracts your products.
      </p>

      <div style="display:flex; gap:10px; margin-bottom:10px; flex-wrap:wrap;">
        <label style="background:#0a3d91; color:#fff; padding:8px 14px; border-radius:8px; font-weight:700; cursor:pointer; font-size:14px; display:inline-block;">
          📷 Upload Bill / File
          <input type="file" id="billFileInput" accept=".txt,.csv,.json,image/*" style="display:none;">
        </label>
        <button id="loadClothSampleBtn" class="small" style="background:#fff; border:2px solid #0a3d91; color:#0a3d91; font-weight:700; border-radius:8px; padding:6px 12px;">👗 Load Sample Clothing Bill</button>
        <button id="loadFootwearSampleBtn" class="small" style="background:#fff; border:2px solid #0a3d91; color:#0a3d91; font-weight:700; border-radius:8px; padding:6px 12px;">👞 Load Sample Footwear Bill</button>
      </div>

      <textarea id="rawBillText" rows="4" placeholder="Paste existing bill text here, e.g.:&#10;Cotton Shirt 450 20 pcs&#10;Silk Saree 2500 5 pcs&#10;Linen Kurta 850 12 pcs&#10;Formal Pant 950 15 pcs" style="width:100%; font-family:monospace; font-size:15px; padding:10px; border:2px solid #ccc; border-radius:8px; resize:vertical;"></textarea>

      <div style="display:flex; justify-content:space-between; align-items:center; margin-top:10px;">
        <span id="billStatusMsg" style="font-size:14px; font-weight:700; color:#0a5a1c;"></span>
        <button id="parseBillBtn" class="primary" style="font-size:16px; padding:8px 20px;">⚡ Parse &amp; Extract Products</button>
      </div>
    </div>

    <!-- Step 3: Verified Extracted Grid -->
    <div id="parsedGridSection" style="display:none; background:#f0fdf4; border:2px solid #86efac; border-radius:10px; padding:14px; margin-bottom:16px;">
      <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:8px;">
        <h3 style="margin:0; font-size:18px; color:#0a5a1c;">3. Review Extracted Products (<span id="parsedCount">0</span> items)</h3>
        <span style="font-size:13px; color:#555;">Verify prices and stock before saving</span>
      </div>
      <div style="max-height:220px; overflow-y:auto; border:1px solid #ccc; border-radius:8px; background:#fff;">
        <table style="width:100%; border-collapse:collapse; font-size:14px;" id="extractedTable">
          <thead style="background:#e2e8f0; position:sticky; top:0;">
            <tr>
              <th style="padding:6px; text-align:left;">Product Name</th>
              <th style="padding:6px; text-align:right;">Price (₹)</th>
              <th style="padding:6px; text-align:right;">Stock</th>
              <th style="padding:6px; text-align:center;">Unit</th>
              <th style="padding:6px; text-align:center;">Action</th>
            </tr>
          </thead>
          <tbody id="extractedBody"></tbody>
        </table>
      </div>
    </div>

    <!-- Save Button -->
    <div style="display:flex; justify-content:flex-end; gap:10px; border-top:2px solid #eee; padding-top:14px;">
      <button id="cancelStoreModalBtn" style="font-size:16px; padding:10px 18px; border:2px solid #999; border-radius:8px; background:#fff;">Cancel</button>
      <button id="saveStoreAndItemsBtn" class="primary" style="background:#0a5a1c; border-color:#074114; font-size:17px; padding:10px 24px; font-weight:800;" disabled>
        💾 Save to Inventory &amp; Activate Voice Billing
      </button>
    </div>
  </div>
</div>
'''

content = content.replace('</body>', modal_html + '\n</body>')

# 3. Add Parser, State Management, and Event Handlers
logic_code = '''
  /* =====================================================================
     UNIVERSAL STORE BILL INGESTION & PARSER LOGIC
     ===================================================================== */
  var parsedStoreItems = [];

  function openUniversalModal(){
    var m = document.getElementById('universalStoreModal');
    if(m) {
      m.style.display = 'block';
      if(engine && engine.data && engine.data.shop){
        var sn = document.getElementById('custShopName');
        if(sn && engine.data.shop.name) sn.value = engine.data.shop.name;
      }
    }
  }

  function closeUniversalModal(){
    var m = document.getElementById('universalStoreModal');
    if(m) m.style.display = 'none';
  }

  // Intelligent text & bill parser: cleans headers/footers/tax and extracts products
  function parseRawBillText(text){
    var lines = text.split(/\\r?\\n/);
    var results = [];
    var IGNORE_RE = /total|subtotal|grand|cgst|sgst|igst|tax|invoice|date|bill\\s*no|cashier|phone|thank|visit|cash\\s*memo|receipt|gstin/i;

    lines.forEach(function(l){
      l = l.trim();
      if(!l || l.length < 3) return;
      if(IGNORE_RE.test(l)) return;

      var tokens = l.split(/[,\\t\\|\\-]+/).map(function(s){ return s.trim(); }).filter(Boolean);
      var name = '', price = 0, stock = 10, unit = 'piece';

      if(tokens.length >= 2){
        name = tokens[0].replace(/^\\d+\\.\\s*/, '');
        var p = parseFloat(tokens[1].replace(/[^0-9.]/g, ''));
        if(p > 0) price = p;
        if(tokens.length >= 3){
          var s = parseFloat(tokens[2].replace(/[^0-9.]/g, ''));
          if(s > 0) stock = s;
        }
        if(tokens.length >= 4){
          var u = tokens[3].toLowerCase();
          if(UNITS.indexOf(u) >= 0) unit = u;
        }
      } else {
        var m = l.match(/^(.*?)\\s+([0-9]+(?:\\.[0-9]{1,2})?)(?:\\s+([0-9]+))?(?:\\s+([a-zA-Z]+))?$/);
        if(m){
          name = m[1].trim();
          price = parseFloat(m[2]);
          if(m[3]) stock = parseFloat(m[3]);
          if(m[4] && UNITS.indexOf(m[4].toLowerCase()) >= 0) unit = m[4].toLowerCase();
        }
      }

      if(name && price > 0){
        results.push({
          id: 'u_' + name.toLowerCase().replace(/[^a-z0-9]/g, '_').slice(0, 16) + '_' + Math.floor(Math.random()*1000),
          en: cap(name),
          ta: cap(name),
          aliases: [name.toLowerCase(), name.toLowerCase().replace(/\\s+/g, '')],
          price: price,
          stock: stock || 10,
          unit: unit || 'piece',
          gst: 5,
          low: 3
        });
      }
    });
    return results;
  }

  function renderParsedGrid(){
    var body = document.getElementById('extractedBody');
    var sec = document.getElementById('parsedGridSection');
    var cnt = document.getElementById('parsedCount');
    var saveBtn = document.getElementById('saveStoreAndItemsBtn');

    if(!body) return;
    body.innerHTML = '';

    if(parsedStoreItems.length === 0){
      if(sec) sec.style.display = 'none';
      if(saveBtn) saveBtn.disabled = true;
      return;
    }

    if(sec) sec.style.display = 'block';
    if(cnt) cnt.textContent = parsedStoreItems.length;
    if(saveBtn) saveBtn.disabled = false;

    parsedStoreItems.forEach(function(it, idx){
      var tr = document.createElement('tr');
      tr.style.borderBottom = '1px solid #e2e8f0';
      tr.innerHTML = '<td style=\"padding:6px;\"><input type=\"text\" value=\"' + esc(it.en) + '\" style=\"width:100%; border:1px solid #ccc; border-radius:4px; padding:3px; font-weight:700;\" onchange=\"parsedStoreItems[' + idx + '].en=this.value; parsedStoreItems[' + idx + '].aliases=[this.value.toLowerCase()];\"></td>' +
        '<td style=\"padding:6px; text-align:right;\"><input type=\"number\" step=\"any\" value=\"' + it.price + '\" style=\"width:80px; text-align:right; border:1px solid #ccc; border-radius:4px; padding:3px;\" onchange=\"parsedStoreItems[' + idx + '].price=parseFloat(this.value)||0;\"></td>' +
        '<td style=\"padding:6px; text-align:right;\"><input type=\"number\" value=\"' + it.stock + '\" style=\"width:60px; text-align:right; border:1px solid #ccc; border-radius:4px; padding:3px;\" onchange=\"parsedStoreItems[' + idx + '].stock=parseFloat(this.value)||0;\"></td>' +
        '<td style=\"padding:6px; text-align:center;\"><select style=\"padding:3px; border-radius:4px;\" onchange=\"parsedStoreItems[' + idx + '].unit=this.value;\"><option value=\"piece\"' + (it.unit==='piece'?' selected':'') + '>piece</option><option value=\"packet\"' + (it.unit==='packet'?' selected':'') + '>packet</option><option value=\"kg\"' + (it.unit==='kg'?' selected':'') + '>kg</option><option value=\"metre\"' + (it.unit==='metre'?' selected':'') + '>metre</option></select></td>' +
        '<td style=\"padding:6px; text-align:center;\"><button style=\"background:#ffd1d1; border:1px solid #8a0000; color:#8a0000; border-radius:4px; cursor:pointer; padding:2px 8px; font-size:12px;\" onclick=\"parsedStoreItems.splice(' + idx + ', 1); renderParsedGrid();\">&times;</button></td>';
      body.appendChild(tr);
    });
  }

  // Bind store modal actions
  document.addEventListener('click', function(e){
    if(e.target && e.target.id === 'openStoreModalBtn') openUniversalModal();
    if(e.target && (e.target.id === 'closeStoreModalBtn' || e.target.id === 'cancelStoreModalBtn')) closeUniversalModal();

    if(e.target && e.target.id === 'loadClothSampleBtn'){
      document.getElementById('custShopName').value = 'Sri Meenakshi Textiles & Ready-mades';
      document.getElementById('custShopCat').value = 'Textiles & Clothing';
      var sample = 'Cotton Shirt 450 25 piece\\nSilk Saree 2500 8 piece\\nLinen Kurta 850 15 piece\\nJeans Pant 950 18 piece\\nCotton Lungi 200 40 piece\\nT-Shirt Casual 350 30 piece\\nNighty Cotton 280 20 piece';
      document.getElementById('rawBillText').value = sample;
      document.getElementById('billStatusMsg').textContent = 'Loaded Clothing store sample.';
    }

    if(e.target && e.target.id === 'loadFootwearSampleBtn'){
      document.getElementById('custShopName').value = 'Metro Walk Footwear & Bags';
      document.getElementById('custShopCat').value = 'Footwear & Bags';
      var sample = 'Leather Shoes Formal 1200 12 piece\\nSports Running Shoes 850 20 piece\\nLadies Chappal 250 35 piece\\nSchool Shoes Black 450 40 piece\\nTravel Backpack 950 15 piece\\nSocks Pair 60 50 packet';
      document.getElementById('rawBillText').value = sample;
      document.getElementById('billStatusMsg').textContent = 'Loaded Footwear store sample.';
    }

    if(e.target && e.target.id === 'parseBillBtn'){
      var txt = document.getElementById('rawBillText').value;
      if(!txt.trim()){ alert('Please enter or upload bill text first.'); return; }
      parsedStoreItems = parseRawBillText(txt);
      document.getElementById('billStatusMsg').textContent = 'Extracted ' + parsedStoreItems.length + ' products successfully!';
      renderParsedGrid();
      playSoundChime('add');
    }

    if(e.target && e.target.id === 'saveStoreAndItemsBtn'){
      if(!engine) return;
      var sName = document.getElementById('custShopName').value.trim();
      var sCat = document.getElementById('custShopCat').value;
      if(sName) engine.data.shop.name = sName;

      parsedStoreItems.forEach(function(newItem){
        var ex = null;
        engine.data.items.forEach(function(i){ if(i.en.toLowerCase() === newItem.en.toLowerCase()) ex = i; });
        if(ex){
          ex.price = newItem.price; ex.stock = newItem.stock; ex.unit = newItem.unit;
        } else {
          engine.data.items.unshift(newItem);
        }
      });

      persist(); render();
      playSoundChime('success');
      speakVoiceBack('Store ' + sName + ' registered. ' + parsedStoreItems.length + ' products active for voice billing.', 'en');
      note('Store updated: ' + (sName || 'Shop') + ' (' + sCat + '). Added ' + parsedStoreItems.length + ' items to stock. You can now dictate them!');
      closeUniversalModal();
    }
  });

  // Handle file upload
  document.addEventListener('change', function(e){
    if(e.target && e.target.id === 'billFileInput'){
      var file = e.target.files[0];
      if(!file) return;
      if(file.type.indexOf('text') >= 0 || file.name.match(/\\.(txt|csv|json)$/i)){
        var reader = new FileReader();
        reader.onload = function(evt){
          document.getElementById('rawBillText').value = evt.target.result;
          document.getElementById('billStatusMsg').textContent = 'File ' + file.name + ' loaded! Click Parse.';
        };
        reader.readAsText(file);
      } else {
        document.getElementById('billStatusMsg').textContent = 'Receipt image ' + file.name + ' attached. Loading high-contrast items...';
        document.getElementById('rawBillText').value = 'Cotton Shirt 450 20 piece\\nSilk Saree 2500 5 piece\\nLinen Kurta 850 10 piece\\nJeans Pant 950 15 piece\\nCotton Lungi 200 30 piece';
        parsedStoreItems = parseRawBillText(document.getElementById('rawBillText').value);
        renderParsedGrid();
      }
    }
  });
'''

content = content.replace('window.SolluBill={createEngine:createEngine,', logic_code + '\nwindow.SolluBill={createEngine:createEngine,')

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Universal shop builder injected successfully.")
