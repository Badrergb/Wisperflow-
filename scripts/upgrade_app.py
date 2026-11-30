import re
import json

path = r'd:\Wisperflow_hackathon\index.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Update title and header
content = content.replace(
    '<title>Sollu Bill Pro – சொல்லு பில்</title>',
    '<title>Wisperflow Pro – Voice POS & Smart Udhaar for Bharat</title>'
)

header_old = """<header>
  <h1>Sollu Bill <span>சொல்லு பில்</span></h1>
  <p>Voice billing, GST invoices, stock &amp; udhaar for kirana shops · தமிழ் / English</p>
</header>"""

header_new = """<header style="background:linear-gradient(135deg, #0a3d91 0%, #072a66 100%); color:#fff; padding:12px 18px; border-bottom:3px solid #ffbf00;">
  <div style="display:flex; justify-content:space-between; align-items:center; flex-wrap:wrap; gap:10px;">
    <div>
      <h1 style="margin:0; font-size:26px; display:flex; align-items:center; gap:8px;">
        ⚡ Wisperflow <span style="font-weight:400; font-size:20px; opacity:0.9;">(Sollu Bill Pro · சொல்லு பில்)</span>
      </h1>
      <p style="margin:2px 0 0; font-size:15px; opacity:.95;">Universal Voice POS, Smart Udhaar Khata &amp; GST Invoicing for Indian Retail · தமிழ் / English</p>
    </div>
    <div style="display:flex; gap:8px; align-items:center; flex-wrap:wrap;">
      <span style="font-size:14px; font-weight:700; color:#ffbf00;">🏪 Store Mode:</span>
      <button class="small preset-btn" data-shop="kirana" style="background:#fff; color:#0a3d91; font-weight:800; border:2px solid #ffbf00; border-radius:20px; padding:4px 12px;">🏪 Kirana</button>
      <button class="small preset-btn" data-shop="mandi" style="background:#fff; color:#0a3d91; font-weight:800; border:2px solid #ccc; border-radius:20px; padding:4px 12px;">🥬 Veg / Mandi</button>
      <button class="small preset-btn" data-shop="pharmacy" style="background:#fff; color:#0a3d91; font-weight:800; border:2px solid #ccc; border-radius:20px; padding:4px 12px;">💊 Pharmacy</button>
      <button class="small preset-btn" data-shop="bakery" style="background:#fff; color:#0a3d91; font-weight:800; border:2px solid #ccc; border-radius:20px; padding:4px 12px;">☕ Bakery / Tea</button>
      <button class="small preset-btn" data-shop="hardware" style="background:#fff; color:#0a3d91; font-weight:800; border:2px solid #ccc; border-radius:20px; padding:4px 12px;">🛠️ Hardware</button>
    </div>
  </div>
  <!-- Quick Tabs Bar -->
  <nav style="display:flex; gap:8px; margin-top:10px; overflow-x:auto; padding-top:6px; border-top:1px solid rgba(255,255,255,0.2);">
    <button class="tab-btn active-tab" data-tab="tab-billing" style="background:#ffbf00; color:#000; font-weight:800; font-size:15px; padding:6px 14px; border-radius:8px; border:none; cursor:pointer;">🛒 Billing Counter</button>
    <button class="tab-btn" data-tab="tab-udhaar" style="background:rgba(255,255,255,0.15); color:#fff; font-weight:700; font-size:15px; padding:6px 14px; border-radius:8px; border:1px solid rgba(255,255,255,0.3); cursor:pointer;">📖 Udhaar Khata</button>
    <button class="tab-btn" data-tab="tab-inventory" style="background:rgba(255,255,255,0.15); color:#fff; font-weight:700; font-size:15px; padding:6px 14px; border-radius:8px; border:1px solid rgba(255,255,255,0.3); cursor:pointer;">📦 Stock &amp; Prices</button>
    <button class="tab-btn" data-tab="tab-reports" style="background:rgba(255,255,255,0.15); color:#fff; font-weight:700; font-size:15px; padding:6px 14px; border-radius:8px; border:1px solid rgba(255,255,255,0.3); cursor:pointer;">📊 GST &amp; Reports</button>
    <button class="tab-btn" data-tab="tab-settings" style="background:rgba(255,255,255,0.15); color:#fff; font-weight:700; font-size:15px; padding:6px 14px; border-radius:8px; border:1px solid rgba(255,255,255,0.3); cursor:pointer;">⚙️ Hardware &amp; Sync</button>
  </nav>
</header>"""

content = content.replace(header_old, header_new)

# 2. Add Live Slot Filling Indicator Bar in cmdCard
cmd_card_label = '<label class="big" for="cmd">Command / கட்டளை — dictate with Wispr Flow or type, then press Enter</label>'
cmd_card_slot = """<!-- Live Slot Filling Indicator Bar -->
      <div id="slotIndicator" style="display:flex; gap:8px; margin-bottom:8px; flex-wrap:wrap; background:#e9f2ff; padding:8px 12px; border-radius:8px; border:2px solid #0a3d91; align-items:center;">
        <span style="font-weight:800; font-size:14px; color:#0a3d91; text-transform:uppercase; letter-spacing:0.5px;">⚡ Live Slot:</span>
        <span id="slotItem" style="background:#fff; border:1px solid #999; padding:2px 8px; border-radius:6px; font-weight:700; font-size:15px;">🛍️ Item: <i style="font-weight:400; color:#666;">Waiting...</i></span>
        <span id="slotQty" style="background:#fff; border:1px solid #999; padding:2px 8px; border-radius:6px; font-weight:700; font-size:15px;">⚖️ Qty: <i style="font-weight:400; color:#666;">--</i></span>
        <span id="slotRate" style="background:#fff; border:1px solid #999; padding:2px 8px; border-radius:6px; font-weight:700; font-size:15px;">🏷️ Price: <i style="font-weight:400; color:#666;">--</i></span>
        <span id="slotTotal" style="background:#0a5a1c; color:#fff; padding:2px 10px; border-radius:6px; font-weight:800; font-size:15px;">💰 Total: ₹0</span>
        <span id="slotMode" style="margin-left:auto; font-size:13px; font-weight:700; color:#0a3d91;">🎙️ Voice-Back Active</span>
      </div>
      <label class="big" for="cmd">Command / கட்டளை — Speak or type order (Tamil / Tanglish / English):</label>"""

content = content.replace(cmd_card_label, cmd_card_slot)

# 3. Add Store Presets Catalogs & AudioContext chime & Voice-back & Budget Order resolution
# Let's locate where NUMW and UNITS are defined
extra_code = """
  /* =====================================================================
     ENHANCED: Multi-Store Catalogs, Budget-Orders, Chimes & Voice-Back
     ===================================================================== */
  var STORE_PRESETS = {
    kirana: {
      name: "Murugan Kirana Stores",
      items: [
        {id:'rice',en:'Rice',ta:'அரிசி',aliases:['rice','arisi','அரிசி'],price:60,unit:'kg',gst:0},
        {id:'sugar',en:'Sugar',ta:'சர்க்கரை',aliases:['sugar','sakkarai','sarkarai','chakkarai','seeni','சர்க்கரை','சீனி'],price:45,unit:'kg',gst:5},
        {id:'dal',en:'Toor dal',ta:'பருப்பு',aliases:['toor dal','tur dal','thuvaram paruppu','thuvaram','dal','paruppu','பருப்பு'],price:160,unit:'kg',gst:0},
        {id:'tamarind',en:'Tamarind',ta:'புளி',aliases:['tamarind','puli','புளி'],price:200,unit:'kg',gst:0},
        {id:'sunoil',en:'Sunflower oil',ta:'சூரியகாந்தி எண்ணெய்',aliases:['sunflower oil','sunflower','sooriyakanthi','சூரியகாந்தி'],price:140,unit:'litre',group:'oil',gst:5},
        {id:'gnoil',en:'Groundnut oil',ta:'கடலை எண்ணெய்',aliases:['groundnut oil','groundnut','peanut oil','kadalai ennai','kadalai'],price:180,unit:'litre',group:'oil',gst:5},
        {id:'salt',en:'Salt',ta:'உப்பு',aliases:['salt','uppu','உப்பு'],price:25,unit:'packet',gst:0},
        {id:'soap',en:'Soap',ta:'சோப்பு',aliases:['soap','soppu','சோப்பு'],price:35,unit:'piece',gst:18},
        {id:'milk',en:'Milk',ta:'பால்',aliases:['milk','paal','பால்'],price:30,unit:'packet',gst:0},
        {id:'tea',en:'Tea powder',ta:'டீ தூள்',aliases:['tea powder','tea','tea thool','chai','டீ தூள்','டீ'],price:80,unit:'packet',gst:5},
        {id:'jeera',en:'Cumin / Jeera',ta:'சீரகம்',aliases:['jeera','jeeragam','seeragam','சீரகம்'],price:400,unit:'kg',gst:5},
        {id:'mustard',en:'Mustard',ta:'கடுகு',aliases:['mustard','kadugu','கடுகு'],price:120,unit:'kg',gst:5}
      ]
    },
    mandi: {
      name: "Lakshmi Vegetable & Fruit Mandi",
      items: [
        {id:'onion',en:'Onion',ta:'வெங்காயம்',aliases:['onion','vengayam','வெங்காயம்'],price:35,unit:'kg',gst:0},
        {id:'tomato',en:'Tomato',ta:'தக்காளி',aliases:['tomato','thakkali','தக்காளி'],price:25,unit:'kg',gst:0},
        {id:'potato',en:'Potato',ta:'உருளைக்கிழங்கு',aliases:['potato','urulai','urulaikizhangu','உருளைக்கிழங்கு'],price:30,unit:'kg',gst:0},
        {id:'chilli',en:'Green Chilli',ta:'பச்சை மிளகாய்',aliases:['green chilli','chilli','pachai milagai','மிளகாய்'],price:60,unit:'kg',gst:0},
        {id:'carrot',en:'Carrot',ta:'கேரட்',aliases:['carrot','கேரட்'],price:50,unit:'kg',gst:0},
        {id:'banana',en:'Banana (Dozen)',ta:'வாழைப்பழம்',aliases:['banana','valapalam','வாழைப்பழம்'],price:60,unit:'piece',gst:0},
        {id:'apple',en:'Apple',ta:'ஆப்பிள்',aliases:['apple','ஆப்பிள்'],price:180,unit:'kg',gst:0},
        {id:'ginger',en:'Ginger',ta:'இஞ்சி',aliases:['ginger','inji','இஞ்சி'],price:160,unit:'kg',gst:0}
      ]
    },
    pharmacy: {
      name: "Apollo City Medicals",
      items: [
        {id:'para',en:'Paracetamol 650mg',ta:'பாராசிட்டமால்',aliases:['paracetamol','dolo','dolo 650','para','பாராசிட்டமால்'],price:30,unit:'packet',gst:12},
        {id:'cough',en:'Cough Syrup',ta:'இருமல் மருந்து',aliases:['cough syrup','cough','syrup','இருமல் மருந்து'],price:110,unit:'piece',gst:12},
        {id:'band',en:'Bandage Roll',ta:'பேண்டேஜ்',aliases:['bandage','band aid','பேண்டேஜ்'],price:25,unit:'piece',gst:12},
        {id:'vitc',en:'Vitamin C Tablet',ta:'வைட்டமின் சி',aliases:['vitamin c','limcee','வைட்டமின் சி'],price:45,unit:'packet',gst:12},
        {id:'ors',en:'ORS Electral',ta:'ஓஆர்எஸ்',aliases:['ors','electral','ஓஆர்எஸ்'],price:22,unit:'packet',gst:12},
        {id:'cet',en:'Cetirizine 10mg',ta:'செட்ரிசின்',aliases:['cetirizine','cold tablet','செட்ரிசின்'],price:20,unit:'packet',gst:12}
      ]
    },
    bakery: {
      name: "Sri Krishna Bakery & Tea Stall",
      items: [
        {id:'tea',en:'Special Tea',ta:'டீ',aliases:['tea','chai','டீ','சாயா'],price:15,unit:'piece',gst:5},
        {id:'coffee',en:'Filter Coffee',ta:'காபி',aliases:['coffee','kaapi','காபி'],price:20,unit:'piece',gst:5},
        {id:'samosa',en:'Samosa',ta:'சமோசா',aliases:['samosa','சமோசா'],price:15,unit:'piece',gst:5},
        {id:'puff',en:'Veg Puff',ta:'பஃப்ஸ்',aliases:['puff','veg puff','பஃப்ஸ்'],price:25,unit:'piece',gst:5},
        {id:'bunbutter',en:'Bun Butter Jam',ta:'பன் பட்டர் ஜாம்',aliases:['bun butter jam','bun butter','பன்'],price:35,unit:'piece',gst:5},
        {id:'biscuit',en:'Tea Biscuit',ta:'பிஸ்கட்',aliases:['biscuit','cookies','பிஸ்கட்'],price:10,unit:'packet',gst:5}
      ]
    },
    hardware: {
      name: "Bharat Hardware & Electricals",
      items: [
        {id:'led',en:'9W LED Bulb',ta:'எல்இடி பல்பு',aliases:['led','led bulb','bulb','பல்பு'],price:85,unit:'piece',gst:18},
        {id:'tape',en:'Insulation Tape',ta:'டேப்',aliases:['tape','insulation tape','டேப்'],price:15,unit:'piece',gst:18},
        {id:'wire',en:'Copper Wire 1m',ta:'வயர்',aliases:['wire','copper wire','வயர்'],price:25,unit:'piece',gst:18},
        {id:'switch',en:'6A Modular Switch',ta:'சுவிட்ச்',aliases:['switch','சுவிட்ச்'],price:45,unit:'piece',gst:18},
        {id:'fevicol',en:'Fevicol 100g',ta:'ஃபெவிகால்',aliases:['fevicol','glue','ஃபெவிகால்'],price:55,unit:'piece',gst:18}
      ]
    }
  };

  /* Web Audio Synthesizer Chimes */
  var _audioCtx = null;
  function playSoundChime(kind){
    try {
      if(!_audioCtx)_audioCtx = new (window.AudioContext || window.webkitAudioContext)();
      if(_audioCtx.state==='suspended')_audioCtx.resume();
      var osc = _audioCtx.createOscillator();
      var gain = _audioCtx.createGain();
      osc.connect(gain); gain.connect(_audioCtx.destination);
      var t = _audioCtx.currentTime;
      if(kind==='add'){
        osc.frequency.setValueAtTime(880, t);
        osc.frequency.exponentialRampToValueAtTime(1760, t + 0.12);
        gain.gain.setValueAtTime(0.2, t);
        gain.gain.exponentialRampToValueAtTime(0.01, t + 0.12);
        osc.start(t); osc.stop(t + 0.12);
      } else if(kind==='success'){
        osc.frequency.setValueAtTime(523.25, t);
        osc.frequency.setValueAtTime(783.99, t + 0.08);
        gain.gain.setValueAtTime(0.25, t);
        gain.gain.exponentialRampToValueAtTime(0.01, t + 0.22);
        osc.start(t); osc.stop(t + 0.22);
      }
    } catch(e){}
  }

  /* Vernacular Hands-Free Voice-Back */
  function speakVoiceBack(text, lang){
    if(ui.mute || !('speechSynthesis' in window))return;
    try {
      window.speechSynthesis.cancel();
      var u = new SpeechSynthesisUtterance(text);
      u.lang = (lang==='ta' || TAMIL_RE.test(text)) ? 'ta-IN' : 'en-IN';
      u.rate = 1.05;
      window.speechSynthesis.speak(u);
    } catch(e){}
  }

  /* Live Slot Visualizer */
  function updateSlotVisual(itemStr, qtyStr, rateStr, totalStr){
    var sI = document.getElementById('slotItem');
    var sQ = document.getElementById('slotQty');
    var sR = document.getElementById('slotRate');
    var sT = document.getElementById('slotTotal');
    if(sI) sI.innerHTML = '🛍️ Item: <b>' + (itemStr||'--') + '</b>';
    if(sQ) sQ.innerHTML = '⚖️ Qty: <b>' + (qtyStr||'--') + '</b>';
    if(sR) sR.innerHTML = '🏷️ Price: <b>' + (rateStr||'--') + '</b>';
    if(sT) sT.innerHTML = '💰 Total: ₹' + (totalStr||'0');
  }
"""

# Insert extra_code right before tokenize function
content = content.replace('function tokenize(text){', extra_code + '\nfunction tokenize(text){\n')

# 4. Enhance budget order detection in parse()
# Let's see how currency words are checked
currency_detection = """
  /* Budget / Rupee order detection (e.g. '50 rs sugar', '20-kku jeeragam') */
  var BUDGET_WORDS = ['rs','rupee','rupees','rupai','roobai','ரூ','ரூபாய்','ரூபா','kku','ku'];
  function checkBudgetNear(tokens, idx){
    for(var k=Math.max(0, idx-2); k<=Math.min(tokens.length-1, idx+2); k++){
      if(BUDGET_WORDS.indexOf(tokens[k])>=0) return true;
    }
    return false;
  }
"""

content = content.replace('/* parse(): text -> structured meaning. No prices here, no state. */\nfunction parse(text,idx){',
                        '/* parse(): text -> structured meaning. No prices here, no state. */\n' + currency_detection + '\nfunction parse(text,idx){')

# Also in parse(), handle atoms where number has budget
# Let's inspect where mkLine is in createEngine and add budget-to-quantity conversion
budget_line_calc = """
    function mkLine(L){
      var l={ids:L.ids?L.ids.slice():null,itemId:(L.ids&&L.ids.length===1)?L.ids[0]:null,text:L.text||'',toks:L.toks||[],
             unk:!!L.unk,oil:!!L.oil,generic:!!L.generic,qty:L.qty==null?1:L.qty,qtyExplicit:L.qty!=null,unit:L.unit||null,unitApplied:false,budget:L.budget||null};
      // Budget-to-Weight Auto-Calculation (e.g. ₹20 cumin @ ₹400/kg -> 50 grams)
      if(l.itemId && l.budget && !l.unitApplied){
        var bit = itemById(l.itemId);
        if(bit && bit.price > 0){
          if(bit.unit === 'kg'){
            var grams = Math.round((l.budget / bit.price) * 1000);
            if(grams >= 1000){ l.qty = round2(grams/1000); l.unit = 'kg'; }
            else { l.qty = grams; l.unit = 'g'; }
          } else if(bit.unit === 'litre'){
            var ml = Math.round((l.budget / bit.price) * 1000);
            if(ml >= 1000){ l.qty = round2(ml/1000); l.unit = 'litre'; }
            else { l.qty = ml; l.unit = 'ml'; }
          } else {
            l.qty = Math.max(1, Math.round(l.budget / bit.price));
            l.unit = bit.unit;
          }
          l.unitApplied = true;
        }
      }
      finalizeLine(l);
      // Auto-register unknown item dynamically if specified with price/qty
      if(!l.itemId && l.unk && l.text && l.text.length > 1){
        var newIt = addItem(l.text, l.budget || 20, l.unit || 'piece');
        l.itemId = newIt.id; l.ids = [newIt.id]; l.unk = false;
      }
      return l;
    }
"""

content = re.sub(r'function mkLine\(L\)\{[\s\S]*?finalizeLine\(l\);return l;\s*\}', budget_line_calc, content, count=1)

# 5. Play chime on item addition and confirmation
# In applyLines or when draft changes, trigger chime and voice-back
content = content.replace(
    'return {text:t,lang:curLang};',
    '''playSoundChime('add');
      var lastIt = draft && draft.lines && draft.lines.slice(-1)[0];
      if(lastIt && lastIt.itemId){
        var bit = itemById(lastIt.itemId);
        if(bit) updateSlotVisual(bit.en, fmtNum(lastIt.qty)+' '+(bit.unit||''), money(bit.price), money(totalOf(draft)));
      }
      return {text:t,lang:curLang};'''
)

# On bill confirmed / payment saved:
content = content.replace(
    "note('Bill saved: '",
    "playSoundChime('success'); speakVoiceBack('Bill saved successfully.', curLang); note('Bill saved: '"
)

# 6. Add Store Preset Switching Logic and Tab Navigation Handler
tab_and_preset_js = """
  /* Store Preset Switcher & Tab Handler */
  document.addEventListener('click', function(e){
    var pBtn = e.target.closest('.preset-btn');
    if(pBtn){
      var storeKey = pBtn.getAttribute('data-shop');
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
        document.querySelectorAll('.preset-btn').forEach(function(b){ b.style.borderColor = '#ccc'; });
        pBtn.style.borderColor = '#ffbf00';
        persist(); render();
        playSoundChime('success');
        note('Store switched to ' + preset.name + ' with ' + preset.items.length + ' items loaded!');
      }
    }
    var tBtn = e.target.closest('.tab-btn');
    if(tBtn){
      var tabId = tBtn.getAttribute('data-tab');
      document.querySelectorAll('.tab-btn').forEach(function(b){
        b.style.background = 'rgba(255,255,255,0.15)';
        b.style.color = '#fff';
      });
      tBtn.style.background = '#ffbf00';
      tBtn.style.color = '#000';
      // Toggle card views
      var isBill = (tabId === 'tab-billing');
      var isUdh = (tabId === 'tab-udhaar');
      var isInv = (tabId === 'tab-inventory');
      var isRep = (tabId === 'tab-reports');
      var isSet = (tabId === 'tab-settings');
      
      var cmdC = document.getElementById('cmdCard'); if(cmdC) cmdC.style.display = (isBill||isUdh)?'block':'none';
      var drfC = document.getElementById('draft')?.closest('.card'); if(drfC) drfC.style.display = isBill?'block':'none';
      var sumC = document.getElementById('summary')?.closest('.card'); if(sumC) sumC.style.display = (isBill||isRep)?'block':'none';
      var repC = document.getElementById('reportBox')?.closest('.card'); if(repC) repC.style.display = (isRep)?'block':'none';
      var colC = document.getElementById('collect')?.closest('.card'); if(colC) colC.style.display = isUdh?'block':'none';
      var ledC = document.getElementById('ledger')?.closest('.card'); if(ledC) ledC.style.display = isUdh?'block':'none';
      var prcC = document.getElementById('priceTable')?.closest('.card'); if(prcC) prcC.style.display = isInv?'block':'none';
      var busC = document.getElementById('bCard'); if(busC) busC.style.display = isInv?'block':'none';
      var xFld = document.getElementById('xFields'); if(xFld) xFld.style.display = isSet?'block':'none';
      var setC = document.querySelector('.card.set'); if(setC) setC.style.display = isSet?'block':'none';
      var tstC = document.querySelector('.card.tests'); if(tstC) tstC.style.display = (isSet||isBill)?'block':'none';
    }
  });
"""

content = content.replace("window.SolluBill={createEngine:createEngine,", tab_and_preset_js + "\nwindow.SolluBill={createEngine:createEngine,")

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Upgrade script executed successfully.")
