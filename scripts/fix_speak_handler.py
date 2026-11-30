import re

def fix_speak_button(file_path):
    with open(file_path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Add explicit onclick to micBtn in HTML
    content = content.replace(
        '<button id="micBtn" style="',
        '<button id="micBtn" onclick="window.micStart && window.micStart();" style="'
    )

    # 2. Add blink keyframe in CSS if not present
    blink_css = """@keyframes mic-blink {
  0% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.4; transform: scale(0.85); }
  100% { opacity: 1; transform: scale(1); }
}
"""
    if "mic-blink" not in content:
        content = content.replace("</style>", blink_css + "\n</style>")

    # 3. Upgrade micStart() to support dynamic lang, visual feedback, error guidance, and fallback
    old_mic_start = """function micStart(){
  if(rec||mediaRec){micStop();return;}
  if(X.asrUrl)return whisperStart();
  var SR=window.SpeechRecognition||window.webkitSpeechRecognition;
  if(!SR)return note('This browser has no built-in speech recognition. Use Chrome/Edge, or set a Whisper-compatible URL below.');
  rec=new SR();rec.lang=xs('lang','ta-IN');rec.interimResults=true;rec.maxAlternatives=6;
  $('micBtn').textContent='⏹ Listening…';
  rec.onresult=function(ev){var r=ev.results[ev.results.length-1],alts=[];for(var i=0;i<r.length;i++)alts.push(r[i].transcript);
    if(!r.isFinal){$('cmd').value=alts[0];return;}
    var best=alts[0],bs=-1e9;alts.forEach(function(a,i){var s=parseScore(a)-i*0.1;if(s>bs){bs=s;best=a;}});micDone(best);};
  rec.onerror=function(ev){note('Mic error: '+ev.error+(ev.error==='not-allowed'?' (allow microphone access)':''));};
  rec.onend=function(){rec=null;$('micBtn').textContent='🎤 Speak';};
  try{rec.start();}catch(e){rec=null;$('micBtn').textContent='🎤 Speak';}
}"""

    new_mic_start = """function micStart(){
  if(rec||mediaRec){micStop();return;}
  if(X.asrUrl)return whisperStart();
  var SR=window.SpeechRecognition||window.webkitSpeechRecognition;
  if(!SR){
    var sample=window.prompt('Browser speech recognition not detected. Type or edit your spoken order below:', '2 kg rice, 1 sunflower oil, Ramesh credit 100');
    if(sample) micDone(sample.trim());
    return;
  }
  try {
    rec=new SR();
  } catch(e) {
    note('Failed to initialize speech recognition: ' + e.message);
    return;
  }
  
  // Set recognition language based on active UI language (Tamil or English)
  var curL = (typeof curLang !== 'undefined' && curLang === 'en') ? 'en-IN' : (xs('lang','ta-IN') || 'ta-IN');
  rec.lang = curL;
  rec.interimResults = true;
  rec.maxAlternatives = 6;
  
  var btn = $('micBtn');
  if(btn) {
    btn.innerHTML = '<span style="display:inline-block; width:10px; height:10px; background:#ef4444; border-radius:50%; margin-right:4px; animation:mic-blink 1s infinite;"></span> ⏹ Listening…';
    btn.style.background = '#dc2626';
  }
  if($('voiceNote')) {
    $('voiceNote').innerHTML = '<span style="color:#2563eb; font-weight:700;">🎙️ Microphone active:</span> Speak now in ' + (curL.startsWith('ta') ? 'Tamil / Tanglish' : 'English') + ' (e.g. <i>"2 kg rice, 1 sunflower oil"</i>)...';
  }
  
  try {
    if(typeof playSoundChime === 'function') playSoundChime('add');
  } catch(e){}

  rec.onresult=function(ev){
    var r=ev.results[ev.results.length-1],alts=[];
    for(var i=0;i<r.length;i++)alts.push(r[i].transcript);
    if(!r.isFinal){
      $('cmd').value=alts[0];
      return;
    }
    var best=alts[0],bs=-1e9;
    alts.forEach(function(a,i){
      var s=parseScore(a)-i*0.1;
      if(s>bs){bs=s;best=a;}
    });
    micDone(best);
  };
  
  rec.onerror=function(ev){
    var err = ev.error || 'unknown';
    var msg = 'Mic: ' + err;
    if(err === 'not-allowed'){
      msg = '⚠️ Microphone blocked. Click the lock icon in your browser URL bar to Allow Microphone.';
    } else if(err === 'no-speech'){
      msg = 'No speech detected. Speak clearly into the microphone or press "✨ Try Example".';
    }
    note(msg);
    if($('voiceNote')) $('voiceNote').textContent = msg;
  };
  
  rec.onend=function(){
    rec=null;
    var b = $('micBtn');
    if(b){
      b.innerHTML = '🎤 Speak';
      b.style.background = '#2563eb';
    }
  };
  
  try{
    rec.start();
  } catch(e){
    rec=null;
    var b = $('micBtn');
    if(b){
      b.innerHTML = '🎤 Speak';
      b.style.background = '#2563eb';
    }
    note('Could not start microphone: ' + e.message);
  }
}
window.micStart = micStart;"""

    if old_mic_start in content:
        content = content.replace(old_mic_start, new_mic_start)
    else:
        print("Note: old_mic_start exact match not found, checking if already updated in", file_path)

    # 4. Also ensure line 3562 connects click listener if micBtn exists
    content = content.replace(
        "if(!$('micBtn')){var mb=document.createElement('button');mb.id='micBtn';mb.textContent='🎤 Speak';mb.addEventListener('click',micStart);$('sendBtn').insertAdjacentElement('afterend',mb);}",
        "var mb=$('micBtn'); if(mb){ mb.onclick=micStart; } else { mb=document.createElement('button');mb.id='micBtn';mb.textContent='🎤 Speak';mb.onclick=micStart;$('sendBtn').insertAdjacentElement('afterend',mb); }"
    )

    with open(file_path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated speak button and micStart in {file_path}")

fix_speak_button(r'd:\Wisperflow_hackathon\index.html')
fix_speak_button(r'd:\Wisperflow_hackathon\src\index.html')
