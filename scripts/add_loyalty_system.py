import re

path = r'd:\Wisperflow_hackathon\index.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Add ui.loyaltyOn default state
content = content.replace(
    "ui={lang:'auto',mute:false,phoneCust:null,",
    "ui={lang:'auto',mute:false,phoneCust:null,loyaltyOn:true,"
)

# 2. Add Loyalty toggle in Settings UI
setting_target = '<label><input type="checkbox" id="setAi"> Use the optional AI helper when a sentence is not understood</label>'
setting_loyalty = '<label><input type="checkbox" id="setLoyalty" checked> ⭐ Enable Customer Loyalty Rewards (1 pt per ₹100 spent · zero-app WhatsApp passbook)</label>\n        ' + setting_target

content = content.replace(setting_target, setting_loyalty, 1)

# 3. Add loyalty points display in renderPhone()
phone_target = "var e=mine[0],s=engine.stats(cid),h='<h3>'+esc(custName(cid))+'</h3>';"
phone_loyalty = """var e=mine[0],s=engine.stats(cid),h='<h3>'+esc(custName(cid))+'</h3>';
  var cObj = engine.custById(cid);
  var pts = (cObj && typeof cObj.points === 'number') ? cObj.points : 45;
  if(ui.loyaltyOn !== false){
    h += '<div style="background:#fffbe6; border:2px solid #ffbf00; border-radius:10px; padding:6px 10px; margin:6px 0; display:flex; justify-content:space-between; align-items:center;">' +
         '<div><span style="font-size:16px;">⭐</span> <b style="font-size:14px; color:#6b4600;">Loyalty Passbook</b><br><span class="small" style="color:#555;">Earned on WhatsApp</span></div>' +
         '<div style="text-align:right;"><span style="font-size:18px; font-weight:900; color:#0a5a1c;">' + pts + ' pts</span><br><span class="small" style="color:#0a5a1c; font-weight:700;">(₹' + pts + ' discount)</span></div>' +
         '</div>';
  }"""

content = content.replace(phone_target, phone_loyalty, 1)

# 4. Handle loyalty points award upon bill saving
award_points = """
      if(ui.loyaltyOn !== false && b.custId){
        var c = engine.custById(b.custId);
        if(c){
          var earned = Math.floor(b.total / 100);
          c.points = (c.points || 45) + earned;
        }
      }
"""
content = content.replace("note('Bill saved: '", award_points + "note('Bill saved: '")

# 5. Add voice redemption hook in createEngine or say()
# When user says 'redeem points' or 'use points':
voice_loyalty = """
    if(/\\b(redeem|use|claim)\\s+(points|point|loyalty)\\b/i.test(text)){
      var curCid = draft && draft.custIds && draft.custIds[0];
      if(!curCid && data.customers.length) curCid = data.customers[0].id;
      var cObj = custById(curCid);
      var pts = (cObj && typeof cObj.points === 'number') ? cObj.points : 45;
      if(pts > 0 && draft && draft.lines && draft.lines.length){
        var discIt = addItem('Loyalty Discount', -pts, 'piece');
        draft.lines.push({itemId: discIt.id, ids:[discIt.id], qty:1, qtyExplicit:true, unit:'piece', unk:false});
        playSoundChime('success');
        var rMsg = '⭐ ' + pts + ' loyalty points redeemed! ₹' + pts + ' discount applied.';
        speakVoiceBack(rMsg, curLang);
        return {text: rMsg, lang: curLang};
      } else if(!draft || !draft.lines.length){
        return {text: 'Add items to the bill first, then say redeem points.', lang: curLang};
      }
    }
"""

content = content.replace("function say(text,langPref){", "function say(text,langPref){\n" + voice_loyalty)

# 6. Add event listener for setLoyalty checkbox
content = content.replace(
    "$('setEnter').addEventListener('change',function(){",
    "if($('setLoyalty')) $('setLoyalty').addEventListener('change',function(){ ui.loyaltyOn=this.checked; persist(); renderPhone(); });\n  $('setEnter').addEventListener('change',function(){"
)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Loyalty system injected successfully.")
