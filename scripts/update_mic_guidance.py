import re

def update_mic_guidance(path):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    old_block = """  rec.onerror=function(ev){
    var err = ev.error || 'unknown';
    var msg = 'Mic: ' + err;
    if(err === 'not-allowed'){
      msg = '⚠️ Microphone blocked. Click the lock icon in your browser URL bar to Allow Microphone.';
    } else if(err === 'no-speech'){
      msg = 'No speech detected. Speak clearly into the microphone or press "✨ Try Example".';
    }
    note(msg);
    if($('voiceNote')) $('voiceNote').textContent = msg;
  };"""

    new_block = """  rec.onerror=function(ev){
    var err = ev.error || 'unknown';
    var msg = 'Mic: ' + err;
    if(err === 'not-allowed'){
      msg = '⚠️ Microphone access blocked. Click the lock / tune icon in your browser address bar to <b>Allow Microphone</b>.';
    } else if(err === 'network'){
      msg = '⚠️ Chrome speech recognition requires an internet connection. <a href="javascript:void(0)" onclick="$(\\'exBtn\\').click(); $(\\'sendBtn\\').click();" style="color:#2563eb; font-weight:bold; text-decoration:underline;">Click here to simulate voice order</a> or tap product tiles below.';
    } else if(err === 'no-speech'){
      msg = 'No voice heard. Speak clearly into your mic or click <b>"✨ Try Example"</b>.';
    }
    note(msg);
    if($('voiceNote')) $('voiceNote').innerHTML = msg;
  };"""

    if old_block in content:
        content = content.replace(old_block, new_block)
        with open(path, 'w', encoding='utf-8') as f:
            f.write(content)
        print(f"Updated mic error handling in {path}")
    else:
        print("Note: old_block not found in", path)

update_mic_guidance(r'd:\Wisperflow_hackathon\index.html')
update_mic_guidance(r'd:\Wisperflow_hackathon\src\index.html')
