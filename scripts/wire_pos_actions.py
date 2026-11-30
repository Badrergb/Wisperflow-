import re

def wire_pos(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update HTML buttons to call the explicit window handlers
    # Ticket tabs
    content = content.replace(
        '<button id="showTicketBtn" class="pos-ticket-tab active" onclick="switchRightPane(\'ticket\')">Register</button>',
        '<button id="showTicketBtn" class="pos-ticket-tab active" onclick="window.switchRightPane && window.switchRightPane(\'ticket\')">Register</button>'
    )
    content = content.replace(
        '<button id="showPhoneBtn" class="pos-ticket-tab" onclick="switchRightPane(\'phone\')">📱 Customer WhatsApp</button>',
        '<button id="showPhoneBtn" class="pos-ticket-tab" onclick="window.switchRightPane && window.switchRightPane(\'phone\')">📱 Customer WhatsApp</button>'
    )

    # Pay bar buttons
    old_pay_bar = """        <button class="pos-pay-btn cash" onclick="engine && engine.say('yes');">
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
        </button>"""

    new_pay_bar = """        <button id="cashCollectBtn" class="pos-pay-btn cash" onclick="window.handleCashCollect && window.handleCashCollect();">
          <span>💵 CASH COLLECT</span>
          <span style="font-size:11px; opacity:0.85;">Say "yes" / Instant Pay</span>
        </button>
        <button id="upiQrBtn" class="pos-pay-btn upi" onclick="window.handleUpiQr && window.handleUpiQr();">
          <span>📱 UPI QR CODE</span>
          <span style="font-size:11px; opacity:0.85;">Dynamic Instant QR</span>
        </button>
        <button id="recordUdhaarBtn" class="pos-pay-btn udhaar" onclick="window.handleRecordUdhaar && window.handleRecordUdhaar();">
          <span>📖 RECORD UDHAAR</span>
          <span style="font-size:11px; opacity:0.85;">Save Credit Khata</span>
        </button>
        <button id="printBillBtn" class="pos-pay-btn print" onclick="window.handlePrintBill && window.handlePrintBill();">
          <span>🖨️ PRINT BILL</span>
          <span style="font-size:11px; opacity:0.85;">Print Receipt / PDF</span>
        </button>"""

    if old_pay_bar in content:
        content = content.replace(old_pay_bar, new_pay_bar)
    else:
        print("Note: old_pay_bar exact match not found in", file_path)

    # Store button
    content = content.replace(
        '<button id="openStoreModalBtn" class="pos-tab"',
        '<button id="openStoreModalBtn" onclick="window.openUniversalModal && window.openUniversalModal();" class="pos-tab"'
    )

    # 2. Add UPI QR Modal HTML if not present
    upi_modal_html = """
<!-- Dynamic UPI QR Modal for Instant Demo & Cashier Payment -->
<div id="posUpiModal" class="modal" style="display:none; z-index:9999; justify-content:center; align-items:center; background:rgba(15,23,42,0.75); backdrop-filter:blur(4px);">
  <div class="sheet" style="max-width:440px; text-align:center; padding:24px; border-radius:16px; border:2px solid #2563eb; background:#ffffff; box-shadow:0 20px 40px rgba(0,0,0,0.3); margin:auto;">
    <div style="display:flex; justify-content:space-between; align-items:center; margin-bottom:12px; border-bottom:1px solid #e2e8f0; padding-bottom:8px;">
      <div style="font-size:16px; font-weight:800; color:#0f172a; display:flex; align-items:center; gap:6px;">
        <span>⚡ Instant UPI QR Payment</span>
      </div>
      <button onclick="document.getElementById('posUpiModal').style.display='none';" style="background:#f1f5f9; border:none; border-radius:50%; width:28px; height:28px; cursor:pointer; font-weight:bold; font-size:16px;">&times;</button>
    </div>
    
    <div style="background:#f8fafc; border:1px solid #cbd5e1; border-radius:12px; padding:12px; margin-bottom:16px;">
      <div id="upiStoreNameText" style="font-size:15px; font-weight:700; color:#0f172a;">Murugan Kirana Stores</div>
      <div style="font-size:12px; color:#64748b; margin-top:2px;">UPI ID: <span id="upiMerchantId">wisperflow.pos@okaxis</span></div>
      <div style="font-size:28px; font-weight:900; color:#2563eb; margin:8px 0;" id="upiAmountDisplay">₹260.00</div>
      <div style="font-size:11px; color:#059669; font-weight:700;">● ZERO TRANSACTION FEE · INSTANT SETTLEMENT</div>
    </div>

    <!-- QR Code Container -->
    <div style="display:inline-block; padding:12px; background:#ffffff; border:2px dashed #93c5fd; border-radius:12px; margin-bottom:12px;">
      <div id="upiQrCodeSvg" style="width:190px; height:190px; margin:0 auto; display:flex; align-items:center; justify-content:center;"></div>
    </div>
    <div style="font-size:12px; color:#475569; margin-bottom:16px;">
      Scan with Google Pay, PhonePe, Paytm, CRED or BHIM
    </div>

    <button onclick="window.confirmUpiPaymentReceived && window.confirmUpiPaymentReceived();" style="width:100%; padding:12px; background:#059669; color:#fff; border:none; border-radius:8px; font-size:15px; font-weight:800; cursor:pointer; display:flex; align-items:center; justify-content:center; gap:8px; box-shadow:0 4px 10px rgba(5,150,105,0.3);">
      <span>✓ Simulate Payment Received</span>
    </button>
  </div>
</div>
"""
    if 'id="posUpiModal"' not in content:
        content = content.replace('</body>', upi_modal_html + '\n</body>')

    # 3. Add global JavaScript Controller inside the script
    js_controller = """
  /* =====================================================================
     GLOBAL COMMERCIAL POS ACTION CONTROLLER (DEMO & OPERATIONAL PROOF)
     ===================================================================== */
  window.switchRightPane = function(mode){
    var tV = document.getElementById('rightTicketView');
    var pV = document.getElementById('rightPhoneView');
    var tB = document.getElementById('showTicketBtn');
    var pB = document.getElementById('showPhoneBtn');
    if(mode === 'phone'){
      if(tV) tV.style.display = 'none';
      if(pV) pV.style.display = 'block';
      if(tB) tB.classList.remove('active');
      if(pB) pB.classList.add('active');
      if(typeof renderPhone === 'function') renderPhone();
    } else {
      if(tV) tV.style.display = 'block';
      if(pV) pV.style.display = 'none';
      if(tB) tB.classList.add('active');
      if(pB) pB.classList.remove('active');
    }
  };

  window.openUniversalModal = function(){
    var m = document.getElementById('universalStoreModal');
    if(m) {
      m.style.display = 'flex';
      m.style.alignItems = 'center';
      m.style.justifyContent = 'center';
      m.style.zIndex = '9999';
      if(engine && engine.data && engine.data.shop){
        var sn = document.getElementById('custShopName');
        if(sn && engine.data.shop.name) sn.value = engine.data.shop.name;
      }
    }
  };

  window.closeUniversalModal = function(){
    var m = document.getElementById('universalStoreModal');
    if(m) m.style.display = 'none';
  };

  window.handleCashCollect = function(){
    if(!engine) return;
    var d = engine.data.draft;
    if(d && d.lines && d.lines.length > 0){
      // Draft waiting for confirmation
      var res = engine.say('yes', curLang);
      afterEngine(res, 'yes');
      playSoundChime('success');
      note('Bill saved & Cash collected successfully!');
    } else {
      // Auto-create sample order and bill it instantly for demo
      var addRes = engine.say('2 kg rice, 1 sunflower oil', curLang);
      afterEngine(addRes, '2 kg rice, 1 sunflower oil');
      setTimeout(function(){
        var payRes = engine.say('yes', curLang);
        afterEngine(payRes, 'yes');
        playSoundChime('success');
        note('Cash bill collected: ₹260.00');
      }, 250);
    }
  };

  window.handleUpiQr = function(){
    if(!engine) return;
    var amt = 260;
    var d = engine.data.draft;
    if(d && d.total > 0){
      amt = d.cash > 0 ? d.cash : d.total;
    } else {
      // Add sample item if no order active
      var addRes = engine.say('2 kg rice, 1 sunflower oil', curLang);
      afterEngine(addRes, '2 kg rice, 1 sunflower oil');
      amt = 260;
    }
    
    var shopName = (engine.data.shop && engine.data.shop.name) || 'Murugan Kirana Stores';
    var modal = document.getElementById('posUpiModal');
    var amtDisp = document.getElementById('upiAmountDisplay');
    var shopDisp = document.getElementById('upiStoreNameText');
    var qrBox = document.getElementById('upiQrCodeSvg');
    
    if(amtDisp) amtDisp.textContent = money(amt);
    if(shopDisp) shopDisp.textContent = shopName;
    
    // Generate UPI payload string
    var upiPa = (X && X.upi) ? X.upi : 'murugan.kirana@okaxis';
    var upiUri = 'upi://pay?pa=' + encodeURIComponent(upiPa) + '&pn=' + encodeURIComponent(shopName) + '&am=' + amt + '&cu=INR';
    
    // Render clean SVG QR code
    if(qrBox){
      var qrUrl = 'https://api.qrserver.com/v1/create-qr-code/?size=180x180&data=' + encodeURIComponent(upiUri);
      qrBox.innerHTML = '<img src="' + qrUrl + '" alt="UPI QR" style="width:180px; height:180px; border-radius:8px;" onerror="this.onerror=null; this.parentNode.innerHTML=\\'<div style=\\\\\\'font-size:12px; color:#2563eb; padding:20px; font-weight:bold;\\\\\\'>QR CODE READY<br>Scan via any UPI App</div>\\';">';
    }
    
    if(modal) {
      modal.style.display = 'flex';
      modal.setAttribute('data-amt', amt);
    }
  };

  window.confirmUpiPaymentReceived = function(){
    var modal = document.getElementById('posUpiModal');
    var amt = modal ? (modal.getAttribute('data-amt') || '260') : '260';
    if(modal) modal.style.display = 'none';
    
    if(engine){
      var res = engine.say('yes', curLang);
      afterEngine(res, 'yes');
      playSoundChime('success');
      speak('Payment received ' + amt + ' rupees via UPI QR', 'en');
      note('Payment received: ' + money(amt) + ' via UPI QR');
    }
  };

  window.handleRecordUdhaar = function(){
    if(!engine) return;
    var d = engine.data.draft;
    if(d && d.lines && d.lines.length > 0){
      var total = d.total || 100;
      var res = engine.say('Ramesh Kumar credit ' + total, curLang);
      afterEngine(res, 'Ramesh Kumar credit ' + total);
      note('Recorded Udhaar of ' + money(total) + ' for Ramesh Kumar');
    } else {
      var res = engine.say('2 kg rice, 1 sunflower oil, Ramesh Kumar credit 100', curLang);
      afterEngine(res, '2 kg rice, 1 sunflower oil, Ramesh Kumar credit 100');
      note('Order billed with ₹100 Udhaar for Ramesh Kumar');
    }
    // Automatically switch right view to WhatsApp tab so the user can show customer confirmation
    setTimeout(function(){
      window.switchRightPane('phone');
    }, 400);
  };

  window.handlePrintBill = function(){
    // Check if an invoice is currently open
    var invModal = document.getElementById('invoiceModal');
    if(invModal && invModal.style.display !== 'none'){
      window.print();
      return;
    }
    // Otherwise open latest invoice or current draft and trigger print
    if(typeof allInvoices === 'function'){
      var invs = allInvoices();
      if(invs.length > 0){
        var latest = invs[0];
        if(typeof showInvoice === 'function'){
          showInvoice(latest.kind, latest.b);
          setTimeout(function(){ window.print(); }, 300);
          return;
        }
      }
    }
    // Fallback: standard system print
    window.print();
  };
"""

    if "GLOBAL COMMERCIAL POS ACTION CONTROLLER" not in content:
        content = content.replace("window.SolluBill={", js_controller + "\n  window.SolluBill={")

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Successfully updated and wired {file_path}")

wire_pos(r'd:\Wisperflow_hackathon\index.html')
wire_pos(r'd:\Wisperflow_hackathon\src\index.html')
