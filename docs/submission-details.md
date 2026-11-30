# Hackathon Submission Details Form

Use this document to copy and paste directly into the official hackathon submission form.

---

### Basic Details

* **This build is**:
  - `[X] A new idea` *(or check `An extension of my Round 1 idea` if continuing Round 1)*
* **Project name**:
  `Wisperflow - Sollu Bill Pro`
* **Theme**:
  `MSME Digitization & Financial Inclusion (Voice AI for Bharat Retail)`
  *(Addresses the challenge of manual khata bookkeeping, billing delays, and credit disputes for local kirana merchants)*
* **State**:
  `Tamil Nadu` *(or enter your home state)*

---

### Required Submission Items

#### 1 · Code on GitHub
* **Repository URL**:
  `https://github.com/<YOUR_GITHUB_USERNAME>/Wisperflow_hackathon`
* **Docker Verification**:
  - `Dockerfile` and `docker-compose.yml` are included in the root folder.
  - One-command startup command:
    ```bash
    docker run -d -p 8080:80 <your-docker-image-or-build>
    ```
  - **Zero Secret Keys**: Operates 100% client-side without any paid API keys or external database required.

#### 2 · YouTube Demo (3 Minutes or Less)
* **Video URL**:
  `https://youtu.be/<YOUR_VIDEO_ID>`
* **Status**: Public or Unlisted
* **Coverage**: Shows live voice billing in Tamil/English, automatic bill calculation, udhaar (credit khata) entry, customer verification links, and thermal receipt print.
* *(See `docs/demo-video-script.md` for the exact 3-minute recording walkthrough).*

#### 3 · Pitch Deck (PDF - Under 10 MB)
* **File to Upload**: Export `docs/pitch-deck-content.md` to PDF using PowerPoint, Google Slides, or Canva.
* **Core Topics Covered**:
  1. **The Problem**: Kirana merchants lose 2–3 hours daily to manual paper khatas, suffer revenue leaks from forgotten udhaar, and struggle with complex English POS software.
  2. **Our Users**: 13+ million micro-retailers (kirana shops, small grocery vendors, pharmacies) in Bharat.
  3. **Dependencies**: Zero runtime cloud dependencies; runs 100% offline in browser (HTML5, IndexedDB, Web Speech API).
  4. **Launch Plan**: Open-source grassroots distribution via merchant WhatsApp groups, local merchant association pilots in Tamil Nadu, and optional low-cost thermal printer bundle.

#### 4 · Live Link (Optional Bonus)
* **Live Demo URL**:
  `https://<YOUR_GITHUB_USERNAME>.github.io/Wisperflow_hackathon/`
  *(or `https://wisperflow.vercel.app`)*
* **Verification**: Open directly in any mobile or desktop browser (Chrome/Edge recommended).

---

### Pre-Submission Checklist

- [x] **GitHub Project is Public**: Repository visibility set to Public.
- [x] **Zero Secret Keys**: App starts immediately without entering any API tokens or credentials.
- [x] **Docker Tested**: Starts with 1 single command.
- [x] **YouTube Demo is Public or Unlisted**: Tested link in incognito mode.
- [x] **Pitch Deck is in PDF Format**: Under 10 MB with clear, readable text.
- [x] **Everything Remains Working Until Dec 2**: Do not delete or make the repo/links private before evaluation concludes.
