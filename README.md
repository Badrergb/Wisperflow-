# Wisperflow (Sollu Bill Pro · சொல்லு பில்)

> **Zero-Friction Offline-First Voice Billing & Digital Khata for Bharat's Kirana Stores**  
> *Tamil & English Voice Recognition · Automatic GST Invoicing · Tamper-Evident Udhaar · ESC/POS Thermal Printing*

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?logo=docker&logoColor=white)](Dockerfile)
[![Zero-Secrets](https://img.shields.io/badge/Zero--Secrets-Verified-brightgreen.svg)](#zero-secrets-guarantee)
[![Offline-First](https://img.shields.io/badge/Offline--First-100%25-orange.svg)](#architecture)

---

## ⚡ 1-Command Startup (Docker)

To run the complete application with one single command (no API keys, configuration, or environment setup required):

```bash
docker run -d --name wisperflow -p 8080:80 $(docker build -q .)
```

Open your browser at: **[http://localhost:8080](http://localhost:8080)**

Alternatively, using Docker Compose:
```bash
docker compose up -d
```

---

## 🏃 Quick Local Run (Without Docker)

You can also run Wisperflow using any standard web server or Python:

```bash
# Using Python
python -m http.server 8080

# Or open index.html directly in Google Chrome / Edge
```

---

## 🔒 Zero-Secrets Guarantee

In strict accordance with the hackathon submission requirements:
- **No secret keys or API tokens are needed** to run this project.
- Operates 100% locally on client-side HTML5, Web Speech API, and IndexedDB storage.
- Optional cloud sync and Whisper endpoints can be configured by the user via the in-app settings UI if desired, but are entirely optional.

---

## 🎯 Key Features

### 1. Bilingual Voice Billing (Tamil & English)
- Speak naturally: *"2 kg arisi, 1 sunflower oil, Ramesh credit 100"*.
- Understands colloquial Tamil number words (*oru, rendu, moonu...*), metric units (*kg, litre, packet*), and kirana terminology.
- Instantly calculates line items, taxes, and grand totals with zero keyboard typing.

### 2. Dispute-Free Digital Udhaar (Credit Khata)
- Track customer dues with automated balance calculations.
- Generate tamper-evident customer verification links for WhatsApp/SMS.
- Customers confirm or dispute entries using 1-character reply codes (`SOLLU-REPLY C`), eliminating end-of-month payment arguments.

### 3. Inventory & Expiry Tracking
- Automatic stock deduction upon billing.
- Real-time low-stock alerts, supplier purchase logs, and batch/expiry tracking.

### 4. Hardware & Payments Ready
- **Thermal Printer**: Direct ESC-POS receipt printing via Web Bluetooth and Web USB (58mm / 80mm).
- **Barcode Scanning**: Built-in camera barcode scanning via Web BarcodeDetector API.
- **UPI QR**: Instant dynamic UPI QR codes for seamless merchant payments.

### 5. GST Invoicing & GSTR-1 JSON Export
- Compliant B2B / B2C tax invoice generation with CGST and SGST splits.
- One-click export into standard **GSTR-1 JSON** for hassle-free tax filing.

---

## 📁 Project Structure

```text
Wisperflow_hackathon/
├── Dockerfile                  # Lightweight Nginx container for 1-command startup
├── docker-compose.yml          # Compose specification
├── index.html                  # Standalone production web application
├── AGENTS.md                   # Agent system guidelines
├── CLAUDE.md                   # Developer guidance pointer
├── .gitignore                  # Git ignore rules
├── .env.example                # Sample environment variables
├── docs/                       # Project documentation & submission kit
│   ├── submission-details.md   # Exact form fields for hackathon portal
│   ├── pitch-deck-content.md   # Comprehensive pitch deck narrative
│   ├── demo-video-script.md    # 3-minute YouTube recording script
│   └── elephant-goldfish-critique.md # Architectural stress-test report
├── src/                        # Source web application files
│   └── index.html
├── scripts/                    # Helper startup scripts
│   └── start-local.ps1
└── tests/                      # Built-in verification test suite
```

---

## 🧪 Built-in Test Suite

Wisperflow includes an automated in-browser unit and stress testing suite.
To run the automated tests:
1. Open the application in your browser.
2. Scroll to the **Tools** section.
3. Click **"Run all tests"** to verify:
   - Voice tokenization and regex parsing.
   - Tamil numeral and unit conversions.
   - Udhaar reconciliation and cryptographic state transitions.
   - GSTIN checksum validation algorithms.

---

## 👥 Hackathon Submission Info

- **Project**: Wisperflow - Sollu Bill Pro
- **Theme**: MSME Digitization & Financial Inclusion
- **Category**: Bharat Tech / Voice AI
- **Repository Visibility**: Public
- **Verification Deadline**: Working continuously until 2 December.
