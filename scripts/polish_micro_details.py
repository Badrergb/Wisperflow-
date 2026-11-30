import re

path = r'd:\Wisperflow_hackathon\index.html'
with open(path, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. Fix catalog tile height uniformity
content = content.replace(
    ".pos-item-name {\n  font-size: 13.5px;\n  font-weight: 800;\n  color: #0f172a;\n  line-height: 1.25;\n}",
    """.pos-item-name {
  font-size: 13px;
  font-weight: 800;
  color: #0f172a;
  line-height: 1.25;
  height: 34px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}"""
)

# 2. Eliminate outer scrollbar at 1440x900
content = content.replace(
    "height: calc(100vh - 120px);",
    "height: calc(100vh - 105px); overflow: hidden;"
)

# 3. Enhance secondary voice controls contrast
content = content.replace(
    'style="background:rgba(255,255,255,0.12); border:1px solid rgba(255,255,255,0.2); color:#fff; font-size:12px; padding:5px 10px; border-radius:6px; cursor:pointer;"',
    'style="background:rgba(255,255,255,0.22); border:1px solid rgba(255,255,255,0.4); color:#fff; font-size:12px; font-weight:700; padding:5px 12px; border-radius:6px; cursor:pointer;"'
)
content = content.replace(
    'style="background:rgba(255,255,255,0.12); border:1px solid rgba(255,255,255,0.2); color:#fff; font-size:12px; padding:5px 8px; border-radius:6px;"',
    'style="background:rgba(255,255,255,0.22); border:1px solid rgba(255,255,255,0.4); color:#fff; font-size:12px; font-weight:700; padding:5px 10px; border-radius:6px;"'
)

with open(path, 'w', encoding='utf-8') as f:
    f.write(content)

print("Micro-details polished successfully.")
