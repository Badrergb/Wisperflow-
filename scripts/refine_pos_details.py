import re

def update_file(path):
    with open(path, 'r', encoding='utf-8') as f:
        content = f.read()

    # 1. Update CSS for pos-item-tile, pos-item-title, pos-item-ta, pos-item-price
    old_css_target = """.pos-item-tile {
  background: #ffffff;
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 10px 12px;
  cursor: pointer;
  text-align: left;
  transition: all 0.15s ease;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-height: 74px;
}
.pos-item-tile:hover {
  border-color: #2563eb;
  background: #f8faff;
  box-shadow: 0 2px 4px rgba(37, 99, 235, 0.08);
}
.pos-item-tile:active {
  transform: translateY(1px);
}
.pos-item-name {
  font-size: 13px;
  font-weight: 600;
  color: var(--text-main);
  line-height: 1.25;
  height: 32px;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}
.pos-item-price {
  font-size: 13px;
  font-weight: 700;
  color: var(--state-success);
  margin-top: 4px;
}"""

    new_css = """.pos-item-tile {
  background: #ffffff;
  border: 1px solid var(--border-color);
  border-radius: var(--radius-md);
  padding: 10px 12px;
  cursor: pointer;
  text-align: left;
  transition: all 0.15s ease;
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  min-height: 80px;
}
.pos-item-tile:hover {
  border-color: #2563eb;
  background: #f8faff;
  box-shadow: 0 2px 4px rgba(37, 99, 235, 0.08);
}
.pos-item-tile:active {
  transform: translateY(1px);
}
.pos-item-title {
  font-size: 13px;
  font-weight: 600;
  color: var(--text-main);
  line-height: 1.2;
}
.pos-item-ta {
  font-size: 11px;
  color: #64748b;
  margin-top: 2px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}
.pos-item-price {
  font-size: 13px;
  font-weight: 700;
  color: var(--state-success);
  margin-top: 6px;
}"""

    if old_css_target in content:
        content = content.replace(old_css_target, new_css)
    else:
        print("Note: old_css_target not directly matched, trying regex replace for pos-item-tile")

    # 2. Update renderQuickCatalog to use pos-item-title and pos-item-ta
    old_js = """      div.innerHTML = '<div class="pos-item-name">' + esc(it.en) + (it.ta ? ' <span style="font-size:11px; font-weight:400; color:#64748b;">(' + esc(it.ta) + ')</span>' : '') + '</div>' +
                      '<div class="pos-item-price">' + money(it.price) + ' <span style="font-size:11px; font-weight:400; color:#64748b;">/' + esc(it.unit) + '</span></div>';"""

    new_js = """      div.innerHTML = '<div class="pos-item-title">' + esc(it.en) + '</div>' +
                      (it.ta ? '<div class="pos-item-ta">' + esc(it.ta) + '</div>' : '<div class="pos-item-ta" style="visibility:hidden;">-</div>') +
                      '<div class="pos-item-price">' + money(it.price) + ' <span style="font-size:11px; font-weight:400; color:#64748b;">/' + esc(it.unit) + '</span></div>';"""

    if old_js in content:
        content = content.replace(old_js, new_js)

    # 3. Add direct 1-tap store name & logo customizer event handlers
    customizer_hook = """
  // 1-Tap Store Name & Logo Customizer
  var topShopNameEl = document.getElementById('topShopName');
  if (topShopNameEl) {
    topShopNameEl.title = 'Click to edit Store Name';
    topShopNameEl.onclick = function() {
      var cur = (engine && engine.data && engine.data.shop && engine.data.shop.name) || topShopNameEl.textContent;
      var neu = prompt('Enter your Store / Business Name:', cur);
      if (neu && neu.trim()) {
        if (!engine.data.shop) engine.data.shop = {};
        engine.data.shop.name = neu.trim();
        topShopNameEl.textContent = neu.trim();
        persist();
        if (typeof render === 'function') render();
      }
    };
  }
  var storeLogoBadgeEl = document.getElementById('storeLogoBadge');
  if (storeLogoBadgeEl) {
    storeLogoBadgeEl.title = 'Click to customize Store Icon/Emoji';
    storeLogoBadgeEl.onclick = function() {
      var neu = prompt('Enter emoji icon or paste image URL for Store Logo:', storeLogoBadgeEl.textContent.trim());
      if (neu && neu.trim()) {
        var val = neu.trim();
        if (val.startsWith('http://') || val.startsWith('https://') || val.startsWith('data:image')) {
          storeLogoBadgeEl.innerHTML = '<img src="' + val + '" style="width:100%;height:100%;object-fit:cover;border-radius:4px;">';
        } else {
          storeLogoBadgeEl.textContent = val;
        }
      }
    };
  }
"""
    if "1-Tap Store Name & Logo Customizer" not in content:
        content = content.replace("renderQuickCatalog();\n  setTimeout(renderQuickCatalog, 100);",
                                  "renderQuickCatalog();\n  setTimeout(renderQuickCatalog, 100);\n" + customizer_hook)

    with open(path, 'w', encoding='utf-8') as f:
        f.write(content)
    print(f"Updated {path}")

update_file(r'd:\Wisperflow_hackathon\index.html')
update_file(r'd:\Wisperflow_hackathon\src\index.html')
