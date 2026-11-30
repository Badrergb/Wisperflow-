import re

def add_wisperflow_wave(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Add CSS for Wisperflow Wave component
    wave_css = """/* =====================================================================
   WISPERFLOW SIGNATURE AUDIO WAVE LOGO & ANIMATION
   ===================================================================== */
.wisperflow-voice-btn {
  background: #2563eb;
  color: #ffffff;
  font-weight: 800;
  font-size: 14px;
  padding: 10px 20px;
  height: 42px;
  border-radius: 8px;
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
  height: 20px;
}
.wisperflow-wave-icon span {
  display: block;
  width: 3.5px;
  background: #ffffff;
  border-radius: 2px;
}
.wisperflow-wave-icon span:nth-child(1) { height: 7px; }
.wisperflow-wave-icon span:nth-child(2) { height: 14px; }
.wisperflow-wave-icon span:nth-child(3) { height: 20px; }
.wisperflow-wave-icon span:nth-child(4) { height: 14px; }
.wisperflow-wave-icon span:nth-child(5) { height: 7px; }

.wisperflow-wave-live span {
  display: block;
  width: 3.5px;
  background: #ffffff;
  border-radius: 2px;
  animation: wisper-wave-pulse 0.9s ease-in-out infinite alternate;
}
.wisperflow-wave-live span:nth-child(1) { height: 6px; animation-delay: 0.15s; }
.wisperflow-wave-live span:nth-child(2) { height: 16px; animation-delay: 0.35s; }
.wisperflow-wave-live span:nth-child(3) { height: 22px; animation-delay: 0.0s; }
.wisperflow-wave-live span:nth-child(4) { height: 15px; animation-delay: 0.45s; }
.wisperflow-wave-live span:nth-child(5) { height: 8px; animation-delay: 0.2s; }

@keyframes wisper-wave-pulse {
  0% { transform: scaleY(0.35); opacity: 0.65; }
  100% { transform: scaleY(1.3); opacity: 1; }
}
"""
    if "WISPERFLOW SIGNATURE AUDIO WAVE LOGO" not in content:
        content = content.replace("</style>", wave_css + "\n</style>")

    # 2. Update micBtn in HTML with the wave icon
    old_btn_pattern = r'<button id="micBtn"[\s\S]*?>\s*🎤 Speak\s*</button>'
    new_btn = """<button id="micBtn" onclick="window.micStart && window.micStart();" class="wisperflow-voice-btn">
          <div class="wisperflow-wave-icon">
            <span></span><span></span><span></span><span></span><span></span>
          </div>
          <span>Speak Order</span>
        </button>"""

    content = re.sub(old_btn_pattern, new_btn, content)

    # 3. Update the Powered by badge in header to include the mini wave icon
    content = content.replace(
        '<span class="powered-badge">⚡ Powered by Wisperflow AI</span>',
        '<span class="powered-badge"><span class="wisperflow-wave-icon" style="height:12px; gap:2px; display:inline-flex; align-items:center; vertical-align:middle; margin-right:4px;"><span style="width:2px; height:4px; background:#60a5fa;"></span><span style="width:2px; height:9px; background:#60a5fa;"></span><span style="width:2px; height:13px; background:#60a5fa;"></span><span style="width:2px; height:9px; background:#60a5fa;"></span><span style="width:2px; height:4px; background:#60a5fa;"></span></span> Powered by Wisperflow AI</span>'
    )

    # 4. Update micStart() in JavaScript to switch to wisperflow-wave-live on listening
    old_listen_html = "btn.innerHTML = '<span style=\"display:inline-block; width:10px; height:10px; background:#ef4444; border-radius:50%; margin-right:4px; animation:mic-blink 1s infinite;\"></span> ⏹ Listening…';"
    new_listen_html = "btn.classList.add('listening'); btn.innerHTML = '<div class=\"wisperflow-wave-live\"><span></span><span></span><span></span><span></span><span></span></div> <span>Listening...</span>';"

    if old_listen_html in content:
        content = content.replace(old_listen_html, new_listen_html)

    # Reset button on end / error
    old_reset_html = "b.innerHTML = '🎤 Speak';\n      b.style.background = '#2563eb';"
    new_reset_html = "b.classList.remove('listening'); b.innerHTML = '<div class=\"wisperflow-wave-icon\"><span></span><span></span><span></span><span></span><span></span></div> <span>Speak Order</span>'; b.style.background = '';"

    if old_reset_html in content:
        content = content.replace(old_reset_html, new_reset_html)

    # Replace any other b.innerHTML = '🎤 Speak'
    content = content.replace(
        "b.innerHTML = '🎤 Speak';",
        "b.classList.remove('listening'); b.innerHTML = '<div class=\"wisperflow-wave-icon\"><span></span><span></span><span></span><span></span><span></span></div> <span>Speak Order</span>'; b.style.background = '';"
    )

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print("Successfully added Wisperflow wave logo & animation to", file_path)

add_wisperflow_wave(r'd:\Wisperflow_hackathon\index.html')
add_wisperflow_wave(r'd:\Wisperflow_hackathon\src\index.html')
