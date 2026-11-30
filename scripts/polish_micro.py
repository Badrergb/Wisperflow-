import re

def polish_micro_details(path):
    with open(path, 'r', encoding='utf-8') as f:
        html = f.read()

    # 1. Update .pos-tab and .pos-cta-btn to prevent awkward wrapping
    old_tab_css = """.pos-tab {
  background: transparent;
  border: none;
  font-size: 13px;
  font-weight: 600;
  color: #64748b;
  padding: 6px 14px;
  border-radius: var(--radius-full);
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 6px;
  transition: all 0.15s ease;
}"""

    new_tab_css = """.pos-tab {
  background: transparent;
  border: none;
  font-size: 12.5px;
  font-weight: 600;
  color: #64748b;
  padding: 6px 12px;
  border-radius: var(--radius-full);
  cursor: pointer;
  display: flex;
  align-items: center;
  gap: 5px;
  white-space: nowrap;
  transition: all 0.15s ease;
}
.pos-cta-btn {
  white-space: nowrap;
}
.pos-store-pill {
  white-space: nowrap;
}"""

    if old_tab_css in html:
        html = html.replace(old_tab_css, new_tab_css)

    # 2. Add draft summary flex styling and WhatsApp button styling
    ticket_css = """/* Order Ticket Draft & WhatsApp Polish */
#draft table {
  width: 100%;
  border-collapse: collapse;
  font-size: 13px;
}
#draft table th {
  color: #64748b;
  font-weight: 600;
  border-bottom: 1px solid #e2e8f0;
  padding: 6px 4px;
}
#draft table td {
  padding: 6px 4px;
  border-bottom: 1px solid #f1f5f9;
}
#draft div {
  line-height: 1.6;
}
#draft button[data-act="wa-draft"] {
  background: #25d366 !important;
  color: #ffffff !important;
  border: none !important;
  padding: 7px 14px !important;
  border-radius: 6px !important;
  font-weight: 700 !important;
  font-size: 12.5px !important;
  cursor: pointer !important;
  display: inline-flex !important;
  align-items: center !important;
  gap: 6px !important;
  margin-top: 8px !important;
  box-shadow: 0 2px 5px rgba(37, 211, 102, 0.25) !important;
}
#draft button[data-act="wa-draft"]:hover {
  background: #20ba5a !important;
}
"""
    if "/* Order Ticket Draft & WhatsApp Polish */" not in html:
        html = html.replace("</style>", ticket_css + "\n</style>")

    with open(path, 'w', encoding='utf-8') as f:
        f.write(html)
    print("Updated", path)

polish_micro_details(r'd:\Wisperflow_hackathon\index.html')
polish_micro_details(r'd:\Wisperflow_hackathon\src\index.html')
