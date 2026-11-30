import re

path = r'd:\Wisperflow_hackathon\index.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# Replace the old CSS with modern anti-slop retail design system
old_css_match = re.search(r'<style>([\s\S]*?)</style>', content)
if not old_css_match:
    print("Could not find <style> block.")
    exit(1)

modern_css = """<style>
:root{
  --ink:#0f172a; --bg:#f8fafc; --card:#ffffff; --line:#e2e8f0; --muted:#64748b;
  --blue:#1d4ed8; --blue2:#1e40af; --blue-bg:#eff6ff;
  --green:#059669; --green-bg:#ecfdf5;
  --amber:#d97706; --amber-bg:#fffbeb;
  --red:#dc2626; --red-bg:#fef2f2;
  --radius:12px;
}
*{box-sizing:border-box}
html,body{margin:0}
body{background:var(--bg);color:var(--ink);font:16px/1.5 "Inter",-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans Tamil","Latha","Nirmala UI",system-ui,sans-serif;-webkit-font-smoothing:antialiased}
header{background:linear-gradient(135deg, #0a2558 0%, #0d3880 100%);color:#fff;padding:12px 18px;border-bottom:3px solid #ffbf00;box-shadow:0 4px 12px rgba(0,0,0,0.1)}
header h1{margin:0;font-size:24px;display:flex;align-items:center;gap:8px}
header h1 span{font-weight:400;font-size:18px;opacity:0.9}
header p{margin:2px 0 0;font-size:14px;opacity:.9}
main.grid{display:grid;grid-template-columns:minmax(0,1.38fr) minmax(0,.82fr);gap:18px;padding:16px;max-width:1440px;margin:0 auto}
@media (max-width:960px){main.grid{grid-template-columns:minmax(0,1fr)}}
.card{background:var(--card);border:1px solid var(--line);border-radius:var(--radius);padding:16px;margin-bottom:16px;box-shadow:0 1px 3px 0 rgba(0,0,0,0.05),0 1px 2px -1px rgba(0,0,0,0.05);transition:box-shadow .2s ease}
.card:hover{box-shadow:0 4px 6px -1px rgba(0,0,0,0.07),0 2px 4px -2px rgba(0,0,0,0.07)}
.card h2{margin:0 0 10px;font-size:18px;font-weight:700;color:#1e293b}
label.big{display:block;font-weight:700;margin-bottom:6px;color:#334155;font-size:15px}
textarea#cmd{width:100%;font:inherit;font-size:20px;line-height:1.4;padding:12px 14px;border:2px solid #3b82f6;border-radius:10px;min-height:85px;resize:vertical;color:var(--ink);background:#fff;box-shadow:0 2px 8px rgba(59,130,246,0.08)}
textarea#cmd:focus{outline:3px solid rgba(59,130,246,0.3);border-color:#2563eb}
.row{display:flex;flex-wrap:wrap;gap:8px;margin-top:10px;align-items:center}
button,select{font:inherit;font-size:16px;padding:9px 16px;border-radius:8px;border:1px solid #cbd5e1;background:#fff;color:var(--ink);cursor:pointer;font-weight:600;transition:all .15s ease}
button:hover{background:#f1f5f9;border-color:#94a3b8}
button.primary{background:#2563eb;color:#fff;border-color:#1d4ed8;font-weight:700;font-size:17px;padding:10px 22px;box-shadow:0 2px 4px rgba(37,99,235,0.2)}
button.primary:hover{background:#1d4ed8}
button.good{background:var(--green-bg);border-color:var(--green);color:var(--green);font-weight:700}
button.good:hover{background:#d1fae5}
button.bad{background:var(--red-bg);border-color:var(--red);color:var(--red);font-weight:700}
button.bad:hover{background:#fee2e2}
button.small{font-size:14px;padding:5px 12px;border-radius:6px}
button:disabled{opacity:.45;cursor:not-allowed}
.small{font-size:14px;color:var(--muted)}
.muted{color:var(--muted)}
#reply{font-size:20px;font-weight:600;line-height:1.45;white-space:pre-wrap;min-height:30px;color:#1e293b}
#reply.alert{color:var(--red)}
#youSaid{min-height:20px;color:#64748b}
.badge{display:inline-block;padding:2px 10px;border-radius:999px;font-weight:700;font-size:13px;letter-spacing:.3px;border:1px solid}
.badge.pending{background:var(--amber-bg);color:var(--amber);border-color:var(--amber)}
.badge.confirmed{background:var(--green-bg);color:var(--green);border-color:var(--green)}
.badge.disputed{background:var(--red-bg);color:var(--red);border-color:var(--red)}
table.bill{width:100%;border-collapse:collapse;font-size:16px}
table.bill th{background:#f8fafc;padding:8px 6px;border-bottom:2px solid #cbd5e1;color:#475569;font-size:13px;text-transform:uppercase;letter-spacing:.5px;text-align:left}
table.bill td{border-bottom:1px solid #e2e8f0;padding:8px 6px;text-align:left}
table.bill td.n,table.bill th.n{text-align:right;white-space:nowrap;font-variant-numeric:tabular-nums}
table.bill tr.unres td{background:var(--amber-bg);color:var(--amber);font-style:italic}
.totals{margin-top:10px;font-size:18px}
.totals div{display:flex;justify-content:space-between;padding:3px 0}
.totals .grand{font-weight:900;font-size:24px;border-top:2px solid #0f172a;margin-top:6px;padding-top:6px;color:#059669}
.state{margin-top:8px;font-weight:700}
.state.wait{color:var(--amber)}
.state.ready{color:var(--green)}
.alertbox{background:var(--red-bg);border:2px solid var(--red);color:var(--red);border-radius:10px;padding:10px 14px;margin-bottom:14px;font-weight:700;animation:pulse 1.6s ease-in-out infinite}
@keyframes pulse{50%{background:#ffe8e8}}
.alertbox .arow{display:flex;gap:10px;align-items:center;justify-content:space-between;flex-wrap:wrap;margin:4px 0}
.cust{border:1px solid #cbd5e1;border-radius:10px;padding:10px 12px;margin-bottom:10px;background:#fff;transition:border-color .15s}
.cust:hover{border-color:#3b82f6}
.cust .nm{font-weight:800;font-size:18px;color:#1e293b}
.cust .amts{display:flex;flex-wrap:wrap;gap:6px;margin-top:4px}
.cust .bal{font-size:18px;font-weight:800;margin-top:4px;color:#0f172a}
.entry{border-top:1px dashed #cbd5e1;padding:8px 0}
.entry .top{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;align-items:center}
.phoneCol{position:sticky;top:14px;align-self:start}
@media (max-width:960px){.phoneCol{position:static}}
.phone{background:#0f172a;border-radius:36px;padding:14px 10px;border:4px solid #1e293b;max-width:410px;margin:0 auto;box-shadow:0 20px 25px -5px rgba(0,0,0,0.25),0 8px 10px -6px rgba(0,0,0,0.25)}
.phone .tag{background:#ffbf00;color:#000;font-weight:800;text-align:center;border-radius:8px;padding:3px 8px;margin-bottom:10px;font-size:13px;letter-spacing:.5px}
.screen{background:#fff;border-radius:26px;padding:16px;min-height:430px}
.screen h3{margin:0 0 6px;font-size:20px;color:#0f172a}
.screen .amount{font-size:36px;font-weight:900;margin:4px 0;color:#0f172a}
.screen .items{font-size:15px;border-top:1px solid #e2e8f0;border-bottom:1px solid #e2e8f0;padding:8px 0;margin:8px 0}
.screen .items div{display:flex;justify-content:space-between;gap:8px;padding:2px 0}
.screen .btns{display:flex;gap:10px;margin-top:12px}
.screen .btns button{flex:1;font-size:18px;padding:12px 6px;border-radius:8px}
.screen .bal{margin-top:12px;border-top:2px solid #0f172a;padding-top:8px}
.screen .bal .big{font-size:24px;font-weight:900}
.tests ul{list-style:none;padding:0;margin:8px 0}
.tests li{padding:6px 8px;border-radius:8px;margin-bottom:5px;border:1px solid}
.tests li.pass{background:var(--green-bg);border-color:var(--green);color:#063d12}
.tests li.fail{background:var(--red-bg);border-color:var(--red);color:var(--red)}
.tests li .d{font-size:13px;font-weight:400;color:#222;white-space:pre-wrap}
.tests .sum{font-weight:900;font-size:20px}
.hint{background:#fffbeb;border:1px solid #fde68a;border-radius:10px;padding:10px 14px;margin-top:10px;font-size:14px;color:#92400e}
.banner{background:#fffbeb;border:2px solid #f59e0b;color:#78350f;border-radius:10px;padding:10px 14px;margin-bottom:14px;font-weight:600}
.sumgrid{display:grid;grid-template-columns:repeat(auto-fit,minmax(140px,1fr));gap:8px}
.sumgrid>div{border:1px solid #cbd5e1;border-radius:8px;padding:8px 12px;background:#fff}
.sumgrid .v{font-size:22px;font-weight:900;color:#0f172a}
input.pin,input.npin,input.txt,select.uin{font:inherit;font-size:16px;padding:8px 10px;border:1px solid #cbd5e1;border-radius:8px;background:#fff;color:var(--ink)}
input.txt:focus{border-color:#3b82f6;outline:none;box-shadow:0 0 0 3px rgba(59,130,246,0.15)}
input.pin,input.npin{width:100px;text-align:right}
.set label{display:block;margin:10px 0;font-size:15px;color:#334155}
.set input.txt{width:100%;max-width:440px}
.cv{max-width:520px;margin:14px auto}
.cv .amount{font-size:40px;font-weight:900}
.cv .items div{display:flex;justify-content:space-between;gap:8px;border-bottom:1px solid #e2e8f0;padding:4px 0}
.cv textarea{width:100%;font:inherit;font-size:18px;padding:8px;border:2px solid var(--blue);border-radius:8px}
.cv .btns{display:flex;gap:10px;margin:12px 0}
.cv .btns button{flex:1;font-size:20px;padding:14px 6px}
.modal{position:fixed;top:0;left:0;right:0;bottom:0;background:rgba(15,23,42,0.65);z-index:50;overflow:auto;padding:14px;backdrop-filter:blur(3px)}
.sheet{background:#fff;color:#0f172a;max-width:820px;margin:0 auto;border-radius:14px;padding:20px;box-shadow:0 25px 50px -12px rgba(0,0,0,0.25)}
.inv table{width:100%;border-collapse:collapse;margin:8px 0}
.inv th,.inv td{border:1px solid #cbd5e1;padding:6px 8px;font-size:14px;text-align:left}
.inv h2{margin:0}
.inv .r{text-align:right}
.inv .tot td{font-weight:700}
.dchart{display:flex;align-items:flex-end;gap:6px;height:130px;margin:6px 0}
.dchart .col{flex:1;display:flex;flex-direction:column;justify-content:flex-end;align-items:center;height:100%}
.dchart .b{width:100%;background:var(--blue);border-radius:4px 4px 0 0;min-height:2px}
.dchart .l{font-size:12px;color:var(--muted)}
.dchart .v{font-size:12px;font-weight:700}
.hbar{background:#dfe6f5;border-radius:4px;height:10px;margin-top:2px}
.hbar i{display:block;height:10px;background:var(--blue);border-radius:4px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
@media (max-width:700px){.two{grid-template-columns:1fr}}
.owe{display:flex;justify-content:space-between;gap:8px;flex-wrap:wrap;align-items:center;border-top:1px dashed #cbd5e1;padding:8px 0}
@media print{
  body>*:not(#invoiceModal){display:none!important}
  .noprint{display:none!important}
  .modal{position:static!important;background:#fff!important;padding:0!important;overflow:visible!important}
  .sheet{max-width:none!important;border-radius:0!important;padding:0!important}
}
</style>"""

content = content[:old_css_match.start()] + modern_css + content[old_css_match.end():]

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Modern anti-slop CSS applied successfully.")
