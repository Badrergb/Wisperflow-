import re

def clean_mic_error(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    old_block = """    var err = ev.error || 'unknown';
    var msg = 'Mic: ' + err;
    if(err === 'not-allowed'){
      msg = '⚠️ Microphone access blocked. Click the lock / tune icon in your browser address bar to <b>Allow Microphone</b>.';
    } else if(err === 'network'){
      msg = '⚠️ Chrome speech recognition requires an internet connection. <a href="javascript:void(0)" onclick="$(\\'exBtn\\').click(); $(\\'sendBtn\\').click();" style="color:#2563eb; font-weight:bold; text-decoration:underline;">Click here to simulate voice order</a> or tap product tiles below.';
    } else if(err === 'no-speech'){
      msg = 'No voice heard. Speak clearly into your mic or click <b>"✨ Try Example"</b>.';
    }
    note(msg);
    if($('voiceNote')) $('voiceNote').innerHTML = msg;"""

    new_block = """    var err = ev.error || 'unknown';
    var plainMsg = 'Mic: ' + err;
    var htmlMsg = plainMsg;
    if(err === 'not-allowed'){
      plainMsg = '⚠️ Microphone access blocked. Please allow microphone in browser address bar.';
      htmlMsg = plainMsg;
    } else if(err === 'network'){
      plainMsg = '⚠️ Speech recognition requires internet connection. Tap product tiles below or click "Try Example".';
      htmlMsg = '⚠️ Speech recognition requires internet connection. <a href="javascript:void(0)" onclick="$(\\'exBtn\\').click(); $(\\'sendBtn\\').click();" style="color:#60a5fa; font-weight:bold; text-decoration:underline;">Click here to simulate voice order</a> or tap product tiles below.';
    } else if(err === 'no-speech'){
      plainMsg = 'No voice heard. Speak clearly into your mic or click "Try Example".';
      htmlMsg = plainMsg;
    }
    note(plainMsg);
    if($('voiceNote')) $('voiceNote').innerHTML = htmlMsg;"""

    if old_block in content:
        content = content.replace(old_block, new_block)
        with open(file_path, 'w', encoding='utf-8') as f:
            f.write(content)
        print("Updated clean_mic_error in", file_path)
    else:
        print("old_block not found in", file_path)

clean_mic_error(r'd:\Wisperflow_hackathon\index.html')
clean_mic_error(r'd:\Wisperflow_hackathon\src\index.html')
