# Zero-to-Shipped in 30 Minutes: My Multi-Stage AI Agent Pipeline for Building, Visually Auditing, and Shipping Digital Products

> Submitted for **Superteam Ukraine — AI in Action: Share Your Workflows, Strategies & Setups** (`@SuperteamUA`).

![Cover](assets/cover_ai_in_action.png)

## Why Most AI Workflows Stall at "80% Done"

Most builders still use AI as a single-turn chat interface: ask for a document, copy-paste it, notice broken formatting or stale data, and burn an hour fixing it by hand.

Over the past months—culminating in a live end-to-end production run on **December 30, 2026**—I replaced ad-hoc prompting with a **5-stage deterministic AI Agent pipeline** that runs locally for **$0/month in extra SaaS tooling** (Python + Headless Chrome + GitHub CLI + Multimodal Vision QA).

In roughly **30 minutes**, this pipeline went from an empty directory to:
- **3 zero-dependency offline HTML micro-apps** (with a built-in visual customizer and self-exporting clean HTML generator)
- **A 5-sheet live Excel workbook** with **324 verified dynamic formulas**, dropdown data validations, conditional heatmaps, and native charts
- **An 18-page hyperlinked GoodNotes/iPad PDF planner** printed via Headless Chrome with working internal `#anchor` tab navigation
- **6 storefront posters & social covers** rendered from real live product captures
- **An open-source bounty pre-flight scanner** (`scripts/bounty_preflight_audit.py`) that audits GitHub merge health and ranks live Superteam Earn bounties by Reward-to-Competition EV

---

## The 5-Stage Pipeline Architecture

![Pipeline Architecture](assets/architecture_diagram.png)

1. **Stage 1 — Ground-Truth Verification (Never Trust LLM Memory):** Before generating any deliverable, run web lookups and a Python assertion script to lock down time-sensitive facts (exact calendar weekdays, official 2027 holidays, live API counts).
2. **Stage 2 — Code-as-Artifact Generation:** Never ask an LLM to manually format binary files. Have it emit deterministic Python (`openpyxl`) and HTML/CSS/SVG compilers so every layout and formula is reproducible and diffable.
3. **Stage 3 — Real Browser Rendering (`Google Chrome --headless=new`):**
   - Print multi-page interactive PDFs (`--print-to-pdf`) that preserve internal `<a href="#m1">` hyperlinks for iPad/GoodNotes.
   - Capture live canvas animations and product screenshots (`--screenshot`) and composite them into 1200×1200 and 1080×1440 storefront visuals.
4. **Stage 4 — Multimodal Visual & Programmatic Self-Audit (The 10× Multiplier):**
   - Force the agent to **inspect its own rendered PNGs and PDF pages using vision**, plus run programmatic assertions on every Excel formula and ZIP archive.
5. **Stage 5 — Cross-Platform Packaging & Compliance Check:** Repack archives with explicit UTF-8 flags and run platform compliance checks on storefront copy.

---

## 3 Real Production Bugs This Loop Caught Automatically

| # | Defect Observed in Live Run | How the Pipeline Caught It | Automated Fix |
|---|---|---|---|
| **1** | **Blank iPad Mockups in Store Posters** (`file://planner.html#year` didn't scroll in headless screenshot mode) | Multimodal vision read the generated PNG and spotted empty cream screens inside the iPad frames | Injected single-page CSS isolation (`.page { display:none } #year { display:flex }`) and re-rendered + re-verified visually |
| **2** | **Garbled CJK Filenames in macOS `zip`** (`τñ╝τ¢Æσåàσ«╣/` on Windows) | Post-build Python `zipfile` assertion inspected archive member names | Repacked with Python `zipfile.ZipFile` to enforce clean UTF-8 bitflags across macOS/Windows/mobile |
| **3** | **"Phantom" GitHub Crypto Bounties** (0% external merge rate on recent bounty PRs & 256-comment spam pools) | Pre-flight `gh api` audit checked `merged_at` on the last 15 closed PRs | Skipped saturated repos and surfaced live high-EV Superteam Earn pools instead |

---

## Replicate It Yourself: Open-Source Bounty Pre-Flight Scanner

Run the included zero-dependency Python script right now to rank live **Superteam Earn** bounties by expected value (`Prize Pool / Submissions`) and audit any GitHub repo's real external merge rate before writing code:

```bash
# 1. Scan live Superteam Earn listings by Reward-to-Competition ratio
python3 scripts/bounty_preflight_audit.py

# 2. Also audit a GitHub repository's recent external PR merge rate
python3 scripts/bounty_preflight_audit.py --repo bad-antics/lateralus-lang
```

---

## 4 Copy-Paste System Rules I Keep Active in Every Project

1. **Ground-Truth Gate:** *"Verify every date, API schema, and external metric via script before generating artifacts. Exit non-zero on mismatch."*
2. **Code-as-Artifact:** *"Generate `.xlsx` via `openpyxl` and `.pdf` via HTML + Headless Chrome; never hand-craft fragile layouts."*
3. **Visual Self-QA:** *"After rendering any UI or marketing PNG/PDF, visually inspect every output image and fix any overflow, blank capture, or orphan wrap before reporting done."*
4. **Pre-Flight EV Check:** *"Before spending hours on any open-source bounty, check the last 15 closed external PRs for actual merges (`merged_at != null`) and check live submission count."*

---

## Live Interactive Walkthrough

Open [`index.html`](./index.html) (or the GitHub Pages URL) for the full interactive case study with copyable prompts and architecture diagrams.

*Built with local Python, Headless Chrome, GitHub CLI, and an agentic workflow · MIT License · Tagging `@SuperteamUA`.*
