#!/usr/bin/env python3
"""
Terroir 2.1 Reusable Builder (used now & automatically on the 1st of every month):
- Reads live calibrated prices from prices.json (Big Market, SPAR, Conad, Pazari Lokal)
- Extracts verified TRADITIONS, COUNTRIES, INGREDIENTS, RECIPES cleanly from existing index.html
- Builds index.html (with live ./prices.json fetch + embedded fallback) and standalone artifact HTML
- Features:
  * Multi-supermarket selection (select 1, 2, 3, or ALL 4 markets!)
  * Itemized Digital Receipts ("Faturat") for EVERY selected supermarket (Full Receipt per Market + Smart Split Cheapest mode)
  * Live monthly auto-update indicator ("Çmime: <Month> · Përditësimi i radhës: 1 <NextMonth>")
  * Consolidated Master Grocery List (e.g. x kg Mish Pule for ALL selected days)
  * New Tech Spatial Bento UI (Obsidian Dark default + crisp Light Mode)
"""

import json
import os
import re

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(ROOT_DIR, "prices.json"), "r", encoding="utf-8") as f:
    PRICES = json.load(f)

src = open(os.path.join(ROOT_DIR, "index.html"), encoding="utf-8").read()
lines = src.splitlines()

def extract_block(start_marker, end_marker):
    s = next(i for i, l in enumerate(lines) if start_marker in l)
    e = next(i for i in range(s + 1, len(lines)) if end_marker in lines[i])
    return "\n".join(lines[s:e])

trad_block = extract_block("const TRADITIONS = {", "const COUNTRIES = [")
countries_block = extract_block("const COUNTRIES = [", "const CITIES = [")
ing_block = extract_block("const INGREDIENTS = {", "const RECIPES = [")
recipes_block = extract_block("const RECIPES = [", "const RECIPE_MAP =")

PRICES_JSON_STR = json.dumps(PRICES, ensure_ascii=False, separators=(",", ":"))

TEMPLATE = r"""<!DOCTYPE html>
<html lang="sq" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <title>Terroir — Planifikuesi i Vakteve &amp; Faturat e Supermarketeve (Shqipëri)</title>
  <meta name="description" content="Zgjidh 1 ose të gjitha supermarketet (Big Market, SPAR, Conad, Pazari), merr faturën e plotë për çdo market dhe listën e përmbledhur në kg. Çmimet përditësohen automatikisht çdo datë 1 të muajit." />
  <meta name="theme-color" content="#080C12" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
  <meta name="apple-mobile-web-app-title" content="Terroir" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://terroir-plani-ushqimor.vercel.app/" />
  <meta property="og:title" content="Terroir — Fatura për çdo Supermarket &amp; Pazar i Përmbledhur" />
  <meta property="og:description" content="Krahasoni Big Market, SPAR, Conad &amp; Pazarin Lokal në Tiranë, Vlorë e gjithë Shqipërinë — me fatura të ndara për çdo market dhe përditësim automatik çdo datë 1!" />
  <meta property="og:image" content="https://terroir-plani-ushqimor.vercel.app/og-cover.jpg" />
  <meta property="og:image:width" content="1100" />
  <meta property="og:image:height" content="619" />
  <meta name="twitter:card" content="summary_large_image" />
  __MANIFEST_LINK__
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Cdefs%3E%3ClinearGradient id='g' x1='0' y1='0' x2='1' y2='1'%3E%3Cstop offset='0%25' stop-color='%2310B981'/%3E%3Cstop offset='100%25' stop-color='%230EA5E9'/%3E%3C/linearGradient%3E%3C/defs%3E%3Crect width='64' height='64' rx='18' fill='url(%23g)'/%3E%3Ctext x='32' y='44' text-anchor='middle' font-family='system-ui,sans-serif' font-size='34' font-weight='800' fill='%2306131A'%3ET%3C/text%3E%3C/svg%3E" />
  <style>
    :root, [data-theme="dark"] {
      --bg: #080C12;
      --bg-glow: radial-gradient(ellipse 80% 45% at 50% -10%, rgba(16, 185, 129, 0.16), transparent 70%), radial-gradient(ellipse 60% 35% at 88% 12%, rgba(56, 189, 248, 0.10), transparent 65%);
      --surface: rgba(16, 23, 35, 0.88);
      --surface-solid: #101723;
      --subtle: rgba(30, 41, 59, 0.58);
      --border: rgba(148, 163, 184, 0.15);
      --border-strong: rgba(148, 163, 184, 0.30);
      --ink: #F1F5F9;
      --ink-2: #CBD5E1;
      --muted: #8B9BB4;
      --primary: #10B981;
      --primary-hover: #34D399;
      --primary-soft: rgba(16, 185, 129, 0.15);
      --primary-ink: #6EE7B7;
      --cyan: #38BDF8;
      --cyan-soft: rgba(56, 189, 248, 0.14);
      --amber: #F59E0B;
      --amber-soft: rgba(245, 158, 11, 0.14);
      --danger: #F43F5E;
      --danger-soft: rgba(244, 63, 94, 0.15);
      --wa: #16A34A;
      --shadow-sm: 0 8px 26px rgba(0, 0, 0, 0.36);
      --shadow-lg: 0 24px 64px rgba(0, 0, 0, 0.65);
      --font-sans: "Inter", -apple-system, BlinkMacSystemFont, "SF Pro Display", "Segoe UI", Roboto, sans-serif;
      --font-mono: ui-monospace, "SF Mono", SFMono-Regular, Menlo, Monaco, Consolas, monospace;
      --safe-bottom: env(safe-area-inset-bottom, 0px);
    }

    [data-theme="light"] {
      --bg: #F3F6FA;
      --bg-glow: radial-gradient(ellipse 80% 45% at 50% -10%, rgba(16, 185, 129, 0.12), transparent 65%), radial-gradient(ellipse 60% 35% at 90% 8%, rgba(14, 165, 233, 0.10), transparent 65%);
      --surface: rgba(255, 255, 255, 0.94);
      --surface-solid: #FFFFFF;
      --subtle: #EDF2F8;
      --border: rgba(15, 23, 42, 0.09);
      --border-strong: rgba(15, 23, 42, 0.18);
      --ink: #0B1220;
      --ink-2: #334155;
      --muted: #64748B;
      --primary: #059669;
      --primary-hover: #047857;
      --primary-soft: rgba(5, 150, 105, 0.11);
      --primary-ink: #047857;
      --cyan: #0284C7;
      --cyan-soft: rgba(2, 132, 199, 0.10);
      --amber: #D97706;
      --amber-soft: rgba(217, 119, 6, 0.11);
      --danger: #E11D48;
      --danger-soft: rgba(225, 29, 72, 0.10);
      --wa: #16A34A;
      --shadow-sm: 0 6px 22px rgba(15, 23, 42, 0.06);
      --shadow-lg: 0 24px 60px rgba(15, 23, 42, 0.16);
    }

    *, *::before, *::after { box-sizing: border-box; -webkit-tap-highlight-color: transparent; }
    html { font-size: 16px; scroll-behavior: smooth; }
    body {
      margin: 0; font-family: var(--font-sans);
      background-color: var(--bg); background-image: var(--bg-glow); background-attachment: fixed;
      color: var(--ink); line-height: 1.5; min-height: 100dvh;
      -webkit-font-smoothing: antialiased; letter-spacing: -0.01em;
    }
    button, input, select { font-family: inherit; color: inherit; }
    button { cursor: pointer; border: none; background: none; }
    .mono { font-family: var(--font-mono); font-variant-numeric: tabular-nums; letter-spacing: -0.02em; }
    .app-wrap { min-height: 100dvh; display: flex; flex-direction: column; }

    .live-badge {
      display: inline-flex; align-items: center; gap: 6px;
      font-size: 0.69rem; font-weight: 750; letter-spacing: 0.01em;
      padding: 4px 10px; border-radius: 999px;
      background: var(--primary-soft); color: var(--primary-ink);
      border: 1px solid color-mix(in srgb, var(--primary) 30%, transparent);
    }
    .live-dot {
      width: 7px; height: 7px; border-radius: 50%; background: var(--primary);
      animation: pulseLive 1.9s infinite;
    }
    @keyframes pulseLive {
      0% { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0.65); }
      70% { box-shadow: 0 0 0 7px rgba(16, 185, 129, 0); }
      100% { box-shadow: 0 0 0 0 rgba(16, 185, 129, 0); }
    }

    .top-bar {
      position: sticky; top: 0; z-index: 30;
      background: color-mix(in srgb, var(--bg) 84%, transparent);
      backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px);
      border-bottom: 1px solid var(--border); padding: 10px 14px;
    }
    .top-bar-inner { max-width: 1080px; margin: 0 auto; display: flex; flex-direction: column; gap: 10px; }
    .top-row { display: flex; align-items: center; justify-content: space-between; gap: 8px; }
    .brand { display: flex; align-items: center; gap: 9px; min-width: 0; }
    .brand-icon {
      width: 35px; height: 35px; border-radius: 12px; flex-shrink: 0;
      background: linear-gradient(135deg, #10B981 0%, #0EA5E9 100%);
      color: #041319; display: grid; place-items: center; font-weight: 900; font-size: 1.05rem;
      box-shadow: 0 6px 18px rgba(16, 185, 129, 0.28);
    }
    .brand-title { font-weight: 800; font-size: 1rem; line-height: 1.1; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .brand-sub { font-size: 0.71rem; color: var(--muted); white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .top-actions { display: flex; align-items: center; gap: 6px; flex-shrink: 0; }

    .step-progress { display: grid; grid-template-columns: repeat(4, 1fr); gap: 7px; }
    .step-seg { text-align: left; padding: 0; }
    .step-bar { height: 4px; border-radius: 99px; background: var(--border-strong); transition: all 240ms ease; }
    .step-bar.active { background: linear-gradient(90deg, #10B981, #38BDF8); box-shadow: 0 0 10px rgba(16, 185, 129, 0.45); }
    .step-bar.done { background: var(--primary); }
    .step-lbl { font-size: 0.69rem; font-weight: 700; color: var(--muted); margin-top: 5px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
    .step-lbl.active { color: var(--ink); }

    .btn {
      display: inline-flex; align-items: center; justify-content: center; gap: 6px;
      font-weight: 750; border-radius: 13px; transition: transform 120ms ease, filter 150ms ease;
      white-space: nowrap;
    }
    .btn:active { transform: scale(0.97); }
    .btn-primary {
      background: linear-gradient(135deg, #10B981 0%, #059669 100%);
      color: #03150E; height: 46px; padding: 0 18px; font-size: 0.9rem;
      box-shadow: 0 8px 22px rgba(16, 185, 129, 0.28);
    }
    [data-theme="light"] .btn-primary { color: #FFFFFF; }
    .btn-sec { background: var(--subtle); color: var(--ink); border: 1px solid var(--border); height: 42px; padding: 0 14px; font-size: 0.84rem; }
    .btn-wa { background: linear-gradient(135deg, #22C55E 0%, #16A34A 100%); color: #FFFFFF; height: 42px; padding: 0 14px; font-size: 0.84rem; }
    .btn-sm { height: 34px; padding: 0 11px; font-size: 0.77rem; border-radius: 10px; }
    .btn-icon { width: 35px; height: 35px; padding: 0; border-radius: 11px; background: var(--subtle); border: 1px solid var(--border); display: grid; place-items: center; font-size: 0.92rem; }

    .wizard-main {
      flex: 1; display: flex; flex-direction: column; justify-content: center;
      width: 100%; max-width: 580px; margin: 0 auto;
      padding: 16px 14px calc(92px + var(--safe-bottom));
      animation: fadeStep 240ms cubic-bezier(0.22, 1, 0.36, 1);
    }
    @keyframes fadeStep { from { opacity: 0; transform: translateY(8px); } to { opacity: 1; transform: translateY(0); } }

    .card {
      background: var(--surface); backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px);
      border: 1px solid var(--border); border-radius: 24px; padding: 20px 18px; box-shadow: var(--shadow-sm);
    }
    @media (min-width: 640px) { .card { padding: 25px 24px; } }
    .eyebrow { display: inline-flex; align-items: center; gap: 6px; font-size: 0.72rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.08em; color: var(--primary-ink); }
    .step-h1 { font-size: clamp(1.4rem, 5vw, 1.88rem); font-weight: 850; letter-spacing: -0.03em; line-height: 1.15; margin: 8px 0 8px; }
    .step-desc { font-size: 0.86rem; color: var(--muted); margin: 0 0 16px; }

    .field-lbl { display: block; font-size: 0.72rem; font-weight: 700; text-transform: uppercase; letter-spacing: 0.06em; color: var(--muted); margin-bottom: 8px; }
    .input-row { display: flex; gap: 8px; }
    .input-box { width: 100%; height: 50px; padding: 0 14px; border-radius: 14px; border: 1px solid var(--border-strong); background: var(--subtle); font-size: 1rem; color: var(--ink); }
    .input-box:focus { outline: none; border-color: var(--primary); box-shadow: 0 0 0 3px var(--primary-soft); }
    .budget-big-wrap { position: relative; flex: 1; min-width: 0; }
    .budget-sym { position: absolute; left: 15px; top: 50%; transform: translateY(-50%); font-family: var(--font-mono); font-weight: 800; color: var(--primary-ink); font-size: 1.05rem; pointer-events: none; }
    .budget-big { height: 58px; padding-left: 46px; font-family: var(--font-mono); font-size: 1.55rem; font-weight: 800; }
    .cur-select { height: 58px; padding: 0 12px; border-radius: 14px; border: 1px solid var(--border-strong); background: var(--subtle); font-family: var(--font-mono); font-weight: 800; font-size: 0.88rem; flex-shrink: 0; }

    .grid-2 { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
    .grid-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
    .grid-5 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; }
    @media (min-width: 520px) { .grid-5 { grid-template-columns: repeat(5, 1fr); } }

    .preset-card { padding: 12px 10px; border-radius: 15px; border: 1px solid var(--border); background: var(--subtle); text-align: left; transition: all 150ms; }
    .preset-card.active { background: var(--primary-soft); border-color: var(--primary); box-shadow: inset 0 0 0 1px var(--primary); }
    .preset-card .sub { font-size: 0.7rem; color: var(--muted); font-weight: 600; }
    .preset-card.active .sub { color: var(--primary-ink); }
    .preset-card .val { font-family: var(--font-mono); font-weight: 800; font-size: 0.94rem; margin-top: 2px; }

    /* Multi-select Store Cards */
    .store-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
    .store-card {
      padding: 11px 12px; border-radius: 15px; border: 1px solid var(--border);
      background: var(--subtle); text-align: left; transition: all 150ms;
      display: flex; flex-direction: column; gap: 3px;
    }
    .store-card.active { background: var(--primary-soft); border-color: var(--primary); box-shadow: inset 0 0 0 1px var(--primary); }
    .store-top { display: flex; align-items: center; justify-content: space-between; gap: 6px; width: 100%; }
    .store-dot { width: 8px; height: 8px; border-radius: 50%; display: inline-block; margin-right: 5px; flex-shrink: 0; }
    .store-name { font-weight: 800; font-size: 0.85rem; display: inline-flex; align-items: center; }
    .store-chk {
      width: 19px; height: 19px; border-radius: 6px; flex-shrink: 0;
      border: 1.5px solid var(--border-strong); display: grid; place-items: center;
      font-size: 0.72rem; font-weight: 900; color: transparent;
    }
    .store-card.active .store-chk, .cmp-tile.active .store-chk { background: var(--primary); border-color: var(--primary); color: #04150E; }
    [data-theme="light"] .store-card.active .store-chk, [data-theme="light"] .cmp-tile.active .store-chk { color: #FFFFFF; }
    .store-tag { font-size: 0.68rem; color: var(--muted); }

    .chips { display: flex; flex-wrap: wrap; gap: 7px; }
    .chip { padding: 7px 12px; border-radius: 999px; font-size: 0.78rem; font-weight: 700; border: 1px solid var(--border); background: var(--subtle); color: var(--ink-2); }
    .chip.active { background: var(--primary); border-color: var(--primary); color: #04150E; }
    [data-theme="light"] .chip.active { color: #FFFFFF; }
    .chip.cyan { background: var(--cyan-soft); border-color: var(--cyan); color: var(--cyan); }
    .chip.danger { background: var(--danger); border-color: var(--danger); color: #FFFFFF; }

    .city-list { margin-top: 10px; border: 1px solid var(--border); border-radius: 14px; background: var(--surface-solid); max-height: 175px; overflow-y: auto; }
    .city-row { width: 100%; display: flex; align-items: center; justify-content: space-between; padding: 10px 13px; border-bottom: 1px solid var(--border); font-size: 0.85rem; text-align: left; }
    .city-row:last-child { border-bottom: none; }
    .info-box { margin-top: 12px; padding: 12px 14px; border-radius: 15px; background: var(--subtle); border: 1px solid var(--border); font-size: 0.79rem; color: var(--ink-2); }

    .stepper-card { display: flex; align-items: center; justify-content: space-between; gap: 10px; padding: 13px 14px; border-radius: 15px; background: var(--subtle); border: 1px solid var(--border); }
    .step-btn-sq { width: 38px; height: 38px; border-radius: 11px; background: var(--surface-solid); border: 1px solid var(--border-strong); font-size: 1.2rem; font-weight: 800; }

    .bottom-bar {
      position: fixed; left: 0; right: 0; bottom: 0; z-index: 35;
      background: color-mix(in srgb, var(--surface-solid) 94%, transparent);
      backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px);
      border-top: 1px solid var(--border); padding: 10px 14px calc(10px + var(--safe-bottom));
    }
    .bottom-bar-inner { max-width: 580px; margin: 0 auto; display: flex; align-items: center; justify-content: space-between; gap: 10px; }

    .plan-main {
      flex: 1; width: 100%; max-width: 1080px; margin: 0 auto;
      padding: 13px 14px calc(88px + var(--safe-bottom));
      display: flex; flex-direction: column; gap: 12px;
      animation: fadeStep 240ms ease-out;
    }
    @media (min-width: 640px) { .plan-main { padding-bottom: 36px; } }

    .step-pills { display: flex; gap: 6px; overflow-x: auto; padding-bottom: 2px; scrollbar-width: none; }
    .step-pills::-webkit-scrollbar { display: none; }
    .pill-mini { padding: 6px 11px; border-radius: 999px; font-size: 0.75rem; font-weight: 700; background: var(--surface); border: 1px solid var(--border); white-space: nowrap; color: var(--ink-2); }

    .summary-grid { display: grid; grid-template-columns: 1fr; gap: 12px; }
    @media (min-width: 780px) { .summary-grid { grid-template-columns: 5fr 7fr; } }

    .progress-track { height: 8px; border-radius: 99px; background: var(--subtle); overflow: hidden; margin: 10px 0; }
    .progress-fill { height: 100%; border-radius: 99px; transition: width 320ms ease; }
    .status-badge { font-size: 0.71rem; font-weight: 800; padding: 4px 10px; border-radius: 99px; color: #04150E; }
    [data-theme="light"] .status-badge { color: #FFFFFF; }
    .metrics-3 { display: grid; grid-template-columns: repeat(3, 1fr); gap: 8px; padding-top: 10px; border-top: 1px solid var(--border); font-size: 0.76rem; }

    /* Multi-Store Selector & Comparator Bento */
    .compare-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
    @media (min-width: 560px) { .compare-grid { grid-template-columns: repeat(4, 1fr); } }
    .cmp-tile {
      padding: 10px 11px; border-radius: 15px; border: 1px solid var(--border);
      background: var(--subtle); text-align: left; transition: all 150ms;
      display: flex; flex-direction: column; gap: 4px;
    }
    .cmp-tile.active { background: var(--primary-soft); border-color: var(--primary); box-shadow: inset 0 0 0 1px var(--primary); }
    .cmp-head { display: flex; align-items: center; justify-content: space-between; gap: 4px; width: 100%; }
    .cmp-best { font-size: 0.59rem; font-weight: 800; text-transform: uppercase; padding: 2px 6px; border-radius: 99px; background: var(--primary); color: #04150E; flex-shrink: 0; }
    [data-theme="light"] .cmp-best { color: #FFFFFF; }

    /* Digital Store Receipts ("Faturat") */
    .receipts-grid { display: grid; grid-template-columns: 1fr; gap: 14px; }
    @media (min-width: 760px) { .receipts-grid { grid-template-columns: repeat(2, 1fr); align-items: start; } }
    .receipt-card {
      background: var(--surface); border: 1px solid var(--border-strong);
      border-radius: 22px; overflow: hidden; box-shadow: var(--shadow-sm);
      display: flex; flex-direction: column;
    }
    .receipt-accent { height: 5px; width: 100%; }
    .receipt-head {
      padding: 14px 16px 12px; border-bottom: 1px dashed var(--border-strong);
      display: flex; justify-content: space-between; align-items: flex-start; gap: 10px;
    }
    .receipt-meta { font-size: 0.72rem; color: var(--muted); margin-top: 2px; }
    .receipt-body { padding: 8px 16px; display: flex; flex-direction: column; }
    .receipt-line {
      display: flex; justify-content: space-between; align-items: baseline; gap: 8px;
      padding: 7px 0; border-bottom: 1px dashed var(--border); font-size: 0.82rem;
    }
    .receipt-line:last-child { border-bottom: none; }
    .receipt-foot {
      padding: 13px 16px; background: var(--subtle);
      border-top: 1px dashed var(--border-strong);
      display: flex; flex-direction: column; gap: 10px;
    }
    .receipt-total-row { display: flex; justify-content: space-between; align-items: baseline; font-weight: 850; font-size: 1.04rem; }

    .desktop-tabs { display: none; gap: 5px; background: var(--subtle); padding: 4px; border-radius: 14px; border: 1px solid var(--border); }
    @media (min-width: 640px) { .desktop-tabs { display: inline-flex; } }
    .d-tab { padding: 8px 14px; border-radius: 10px; font-size: 0.83rem; font-weight: 750; color: var(--muted); }
    .d-tab.active { background: var(--surface-solid); color: var(--ink); box-shadow: var(--shadow-sm); }

    .mobile-nav {
      position: fixed; left: 0; right: 0; bottom: 0; z-index: 35;
      background: color-mix(in srgb, var(--surface-solid) 95%, transparent);
      backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px);
      border-top: 1px solid var(--border);
      display: grid; grid-template-columns: repeat(4, 1fr);
      padding: 6px 6px calc(6px + var(--safe-bottom));
    }
    @media (min-width: 640px) { .mobile-nav { display: none; } }
    .m-nav-btn { display: flex; flex-direction: column; align-items: center; gap: 2px; padding: 6px 4px; border-radius: 12px; font-size: 0.67rem; font-weight: 750; color: var(--muted); }
    .m-nav-btn.active { color: var(--primary-ink); background: var(--primary-soft); }
    .m-nav-ico { font-size: 1.1rem; line-height: 1; }

    .days-grid { display: grid; grid-template-columns: 1fr; gap: 12px; }
    @media (min-width: 700px) { .days-grid { grid-template-columns: repeat(2, 1fr); } }
    @media (min-width: 1000px) { .days-grid { grid-template-columns: repeat(3, 1fr); } }
    .day-card { background: var(--surface); border: 1px solid var(--border); border-radius: 20px; overflow: hidden; box-shadow: var(--shadow-sm); }
    .day-head { padding: 11px 15px; background: var(--subtle); border-bottom: 1px solid var(--border); display: flex; justify-content: space-between; align-items: center; }
    .day-head.sun { background: var(--primary-soft); }
    .meal-item { padding: 13px 15px; border-bottom: 1px solid var(--border); display: flex; flex-direction: column; gap: 5px; }
    .meal-item:last-child { border-bottom: none; }
    .meal-top { display: flex; justify-content: space-between; align-items: center; gap: 6px; }
    .meal-tag { font-size: 0.67rem; font-weight: 800; text-transform: uppercase; letter-spacing: 0.08em; color: var(--cyan); }
    .meal-name { font-size: 0.95rem; font-weight: 750; text-align: left; color: var(--ink); padding: 0; line-height: 1.28; }
    .meal-foot { display: flex; justify-content: space-between; align-items: center; font-size: 0.76rem; color: var(--muted); }

    .groc-layout { display: grid; grid-template-columns: 1fr; gap: 14px; }
    @media (min-width: 860px) { .groc-layout { grid-template-columns: 1fr 320px; align-items: start; } }
    .aisle-card { background: var(--surface); border: 1px solid var(--border); border-radius: 20px; overflow: hidden; margin-bottom: 12px; }
    .aisle-head { padding: 12px 15px; background: var(--subtle); border-bottom: 1px solid var(--border); display: flex; justify-content: space-between; align-items: center; }
    .groc-row { padding: 12px 14px; border-bottom: 1px solid var(--border); display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 9px; }
    .groc-row:last-child { border-bottom: none; }
    .groc-row.done { opacity: 0.48; }
    .groc-row.done .groc-title { text-decoration: line-through; }
    .qty-pill { font-family: var(--font-mono); font-size: 0.8rem; font-weight: 800; padding: 4px 10px; border-radius: 999px; background: var(--primary-soft); color: var(--primary-ink); border: 1px solid color-mix(in srgb, var(--primary) 28%, transparent); }
    .unit-tag { font-family: var(--font-mono); font-size: 0.69rem; color: var(--muted); }
    .sub-breakdown { display: inline-block; margin-top: 3px; font-size: 0.71rem; font-weight: 600; padding: 2px 8px; border-radius: 8px; background: var(--cyan-soft); color: var(--cyan); }

    .ins-grid { display: grid; grid-template-columns: 1fr; gap: 14px; }
    @media (min-width: 768px) { .ins-grid { grid-template-columns: repeat(2, 1fr); } }
    .daily-chart { display: flex; align-items: flex-end; gap: 6px; height: 155px; padding-top: 18px; overflow-x: auto; }
    .bar-col { flex: 1; min-width: 32px; height: 100%; display: flex; flex-direction: column; align-items: center; justify-content: flex-end; gap: 4px; }
    .bar-stick { width: 100%; max-width: 30px; border-radius: 7px 7px 2px 2px; min-height: 8px; }

    .modal-bg { position: fixed; inset: 0; z-index: 80; background: rgba(3, 7, 15, 0.72); backdrop-filter: blur(8px); display: flex; align-items: flex-end; justify-content: center; }
    @media (min-width: 640px) { .modal-bg { align-items: center; padding: 18px; } }
    .modal-box { width: 100%; max-width: 580px; max-height: 88dvh; background: var(--surface-solid); border: 1px solid var(--border-strong); border-radius: 26px 26px 0 0; box-shadow: var(--shadow-lg); display: flex; flex-direction: column; overflow: hidden; }
    @media (min-width: 640px) { .modal-box { border-radius: 22px; } }
    .modal-head { padding: 16px 18px; border-bottom: 1px solid var(--border); display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; }
    .modal-body { padding: 16px 18px; overflow-y: auto; display: flex; flex-direction: column; gap: 14px; }
    .modal-foot { padding: 12px 18px calc(12px + var(--safe-bottom)); border-top: 1px solid var(--border); background: var(--subtle); display: flex; flex-wrap: wrap; justify-content: space-between; gap: 8px; }

    .toast { position: fixed; bottom: calc(78px + var(--safe-bottom)); left: 50%; transform: translateX(-50%); z-index: 90; background: var(--ink); color: var(--bg); padding: 10px 18px; border-radius: 99px; font-size: 0.8rem; font-weight: 750; box-shadow: var(--shadow-lg); white-space: nowrap; }
    @media (min-width: 640px) { .toast { bottom: 24px; } }
    @media print { .no-print { display: none !important; } }
  </style>
</head>
<body>
  <div id="app" class="app-wrap"></div>

  <script>
  (function () {
    'use strict';

    const STORAGE_KEY = 'terroir_newtech_v21';

    // ==================== 1. KURSET & KATALOGU LIVE I ÇMIMEVE (PËRDITËSOHET ÇDO DATË 1) ====================
    const CURRENCIES = {
      ALL: { code: 'ALL', symbol: 'L', rate: 89.2, dec: 0 },
      EUR: { code: 'EUR', symbol: '€', rate: 0.912, dec: 2 },
      USD: { code: 'USD', symbol: '$', rate: 1, dec: 2 },
      GBP: { code: 'GBP', symbol: '£', rate: 0.768, dec: 2 },
      CHF: { code: 'CHF', symbol: 'CHF ', rate: 0.835, dec: 2 },
      TRY: { code: 'TRY', symbol: '₺', rate: 50.6, dec: 0 },
      MKD: { code: 'MKD', symbol: 'MKD ', rate: 56.1, dec: 0 },
      RSD: { code: 'RSD', symbol: 'RSD ', rate: 106.8, dec: 0 },
      BAM: { code: 'BAM', symbol: 'KM ', rate: 1.784, dec: 2 },
      RON: { code: 'RON', symbol: 'lei ', rate: 4.54, dec: 2 },
      PLN: { code: 'PLN', symbol: 'zł ', rate: 3.92, dec: 2 },
      CZK: { code: 'CZK', symbol: 'Kč ', rate: 22.29, dec: 0 },
      HUF: { code: 'HUF', symbol: 'Ft ', rate: 337.4, dec: 0 },
      SEK: { code: 'SEK', symbol: 'kr ', rate: 10.35, dec: 0 },
      NOK: { code: 'NOK', symbol: 'kr ', rate: 9.95, dec: 0 },
      CAD: { code: 'CAD', symbol: 'C$', rate: 1.424, dec: 2 },
      AUD: { code: 'AUD', symbol: 'A$', rate: 1.499, dec: 2 },
      JPY: { code: 'JPY', symbol: '¥', rate: 159.5, dec: 0 },
      KRW: { code: 'KRW', symbol: '₩', rate: 1335, dec: 0 },
      INR: { code: 'INR', symbol: '₹', rate: 92.98, dec: 0 },
      THB: { code: 'THB', symbol: '฿', rate: 33.9, dec: 0 },
      AED: { code: 'AED', symbol: 'AED ', rate: 3.673, dec: 2 },
      MXN: { code: 'MXN', symbol: 'MX$', rate: 19.51, dec: 0 },
      BRL: { code: 'BRL', symbol: 'R$', rate: 5.50, dec: 2 },
      EGP: { code: 'EGP', symbol: 'E£', rate: 54.77, dec: 0 },
      MAD: { code: 'MAD', symbol: 'MAD ', rate: 9.75, dec: 2 },
    };

    const SQ_MONTHS = ['Janar', 'Shkurt', 'Mars', 'Prill', 'Maj', 'Qershor', 'Korrik', 'Gusht', 'Shtator', 'Tetor', 'Nëntor', 'Dhjetor'];
    function getNextFirstOfMonthLabel() {
      const now = new Date();
      let y = now.getFullYear(), m = now.getMonth() + 1;
      if (m > 11) { m = 0; y += 1; }
      return `1 ${SQ_MONTHS[m]} ${y}`;
    }

    // Embedded fallback (përditësohet automatikisht nga prices.json në çdo datë 1 të muajit!)
    let LIVE_PRICES = __PRICES_JSON__;

    const AL_STORES = {
      big_market: { id: 'big_market', name: 'Big Market', short: 'Big Market', color: '#EF4444', tag: 'Çmime ekonomike · Wolt AL' },
      spar:       { id: 'spar',       name: 'SPAR Albania', short: 'SPAR', color: '#10B981', tag: 'Cilësi & Despar · Wolt AL' },
      conad:      { id: 'conad',      name: 'Conad Albania', short: 'Conad', color: '#F59E0B', tag: 'Produkte italiane · Wolt AL' },
      local:      { id: 'local',      name: 'Pazari & Market Lokal', short: 'Pazari', color: '#38BDF8', tag: 'Fruta/perime & bulmet fshati' },
    };
    const AL_STORE_ORDER = ['big_market', 'spar', 'conad', 'local'];

    const WOLT_CITY_URLS = {
      'tirana-al': 'https://wolt.com/sq/alb/tirana/category/supermarkets',
      'vlore-al': 'https://wolt.com/sq/alb/vlora/category/supermarkets',
      'durres-al': 'https://wolt.com/sq/alb/durres/category/supermarkets',
      'shkoder-al': 'https://wolt.com/sq/alb/shkoder/category/supermarkets',
      'elbasan-al': 'https://wolt.com/sq/alb/elbasan/category/supermarkets',
      'fier-al': 'https://wolt.com/sq/alb/fier/category/supermarkets'
    };

    // ==================== 2. TRADITAT, SHTETET & QYTETET ====================
__TRADITIONS_BLOCK__

__COUNTRIES_BLOCK__

    const CITIES = [
      { id: 'tirana-al', name: 'Tiranë', alt: 'tirana tirane', cc: 'AL', idx: 52.1 },
      { id: 'vlore-al', name: 'Vlorë', alt: 'vlora vlore', cc: 'AL', idx: 46.2 },
      { id: 'durres-al', name: 'Durrës', alt: 'durres', cc: 'AL', idx: 44.8 },
      { id: 'shkoder-al', name: 'Shkodër', alt: 'shkodra shkoder', cc: 'AL', idx: 43.5 },
      { id: 'elbasan-al', name: 'Elbasan', alt: 'elbasan', cc: 'AL', idx: 42.0 },
      { id: 'korce-al', name: 'Korçë', alt: 'korca korce', cc: 'AL', idx: 42.8 },
      { id: 'fier-al', name: 'Fier', alt: 'fier', cc: 'AL', idx: 41.5 },
      { id: 'berat-al', name: 'Berat', alt: 'berati berat', cc: 'AL', idx: 41.8 },
      { id: 'sarande-al', name: 'Sarandë', alt: 'saranda sarande', cc: 'AL', idx: 48.0 },
      { id: 'gjirokaster-al', name: 'Gjirokastër', alt: 'gjirokastra gjirokaster', cc: 'AL', idx: 42.6 },
      { id: 'prishtine-xk', name: 'Prishtinë', alt: 'pristina prishtina', cc: 'XK', idx: 36.6 },
      { id: 'prizren-xk', name: 'Prizren', alt: 'prizren', cc: 'XK', idx: 34.0 },
      { id: 'shkup-mk', name: 'Shkup', alt: 'skopje', cc: 'MK', idx: 39.0 },
      { id: 'podgorice-me', name: 'Podgoricë', alt: 'podgorica', cc: 'ME', idx: 43.4 },
      { id: 'rome-it', name: 'Romë', alt: 'rome roma', cc: 'IT', idx: 66.3 },
      { id: 'milano-it', name: 'Milano', alt: 'milan', cc: 'IT', idx: 73.6 },
      { id: 'athine-gr', name: 'Athinë', alt: 'athens', cc: 'GR', idx: 56.0 },
      { id: 'berlin-de', name: 'Berlin', alt: 'berlin', cc: 'DE', idx: 67.2 },
      { id: 'zyrih-ch', name: 'Zyrih', alt: 'zurich', cc: 'CH', idx: 120.8 },
      { id: 'londer-gb', name: 'Londër', alt: 'london', cc: 'GB', idx: 72.3 },
      { id: 'paris-fr', name: 'Paris', alt: 'paris', cc: 'FR', idx: 76.3 },
      { id: 'nyc-us', name: 'Nju Jork', alt: 'new york nyc', cc: 'US', idx: 100.0 }
    ];
    const QUICK_CITIES = ['tirana-al', 'vlore-al', 'durres-al', 'shkoder-al', 'korce-al', 'elbasan-al', 'fier-al', 'berat-al', 'sarande-al', 'prishtine-xk'];

    // ==================== 3. PËRBËRËSIT & PËRMBLEDHJA ====================
    const AISLES = {
      protein:        { label: '🥩 Mish, Pulë & Peshk', order: 1, color: '#F43F5E' },
      dairy_eggs:     { label: '🥛 Bulmet & Vezë', order: 2, color: '#F59E0B' },
      produce:        { label: '🥬 Perime & Fruta të Freskëta', order: 3, color: '#10B981' },
      grains_legumes: { label: '🌾 Drithëra, Bukë & Bishtajore', order: 4, color: '#38BDF8' },
      pantry:         { label: '🫒 Vajra, Qilar & Erëza', order: 5, color: '#8B5CF6' },
    };

    const CONSOLIDATION_GROUPS = {
      chicken_breast: { group: 'grp_chicken', label: 'Mish Pule (Fileto & Kofshë)', subLabel: 'fileto', aisle: 'protein', unit: 'g' },
      chicken_thigh:  { group: 'grp_chicken', label: 'Mish Pule (Fileto & Kofshë)', subLabel: 'kofshë', aisle: 'protein', unit: 'g' },
      rice:           { group: 'grp_rice',    label: 'Oriz (Gjithsej)', subLabel: 'kokërrgjatë', aisle: 'grains_legumes', unit: 'g' },
      short_rice:     { group: 'grp_rice',    label: 'Oriz (Gjithsej)', subLabel: 'për tavë', aisle: 'grains_legumes', unit: 'g' },
      red_lentils:    { group: 'grp_lentils', label: 'Thjerrëza (Gjithsej)', subLabel: 'të kuqe', aisle: 'grains_legumes', unit: 'g' },
      brown_lentils:  { group: 'grp_lentils', label: 'Thjerrëza (Gjithsej)', subLabel: 'jeshile/kafe', aisle: 'grains_legumes', unit: 'g' },
      white_beans:    { group: 'grp_beans',   label: 'Fasule (Gjithsej)', subLabel: 'të bardha', aisle: 'grains_legumes', unit: 'g' },
      black_beans:    { group: 'grp_beans',   label: 'Fasule (Gjithsej)', subLabel: 'të zeza', aisle: 'grains_legumes', unit: 'g' },
      bread:          { group: 'grp_bread',   label: 'Bukë (Gjithsej)', subLabel: 'furre', aisle: 'grains_legumes', unit: 'g' },
      flatbread:      { group: 'grp_bread',   label: 'Bukë (Gjithsej)', subLabel: 'pite', aisle: 'grains_legumes', unit: 'g' },
    };

__INGREDIENTS_BLOCK__

    // ==================== 4. RECETAT ====================
__RECIPES_BLOCK__
    const RECIPE_MAP = Object.fromEntries(RECIPES.map(r => [r.id, r]));

    const ALLERGENS = [
      ['dairy', 'Bulmet'], ['eggs', 'Vezë'], ['gluten', 'Gluten'], ['peanuts', 'Kikirikë'],
      ['tree_nuts', 'Arra/Bajame'], ['soy', 'Sojë'], ['fish', 'Peshk'], ['sesame', 'Susam'],
      ['red_meat', 'Mish i kuq'], ['allium', 'Qepë/Hudhër']
    ];
    const DIETS = [
      ['omnivore', 'Tradicionale'], ['halal', 'Hallall'],
      ['pescatarian', 'Peshk & Perime'], ['vegetarian', 'Vegjetariane'], ['vegan', 'Vegane']
    ];
    const DISLIKE_SUGG = ['Kërpudha', 'Ullinj', 'Patëllxhanë', 'Spinaq', 'Speca', 'Domate', 'Lakër', 'Fasule'];
    const DAY_NAMES = ['Hën', 'Mar', 'Mër', 'Enj', 'Pre', 'Sht', 'Die'];
    const MEAL_NAMES = { breakfast: 'Mëngjesi', lunch: 'Dreka', dinner: 'Darka', snack: 'Meze' };

    // ==================== 5. MOTORI I ÇMIMEVE & FATURAVE SIPAS MARKETIT ====================
    const norm = s => (s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim();
    const esc = s => String(s ?? '').replace(/[&<>"']/g, m => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m]));

    function getActiveStores(cfg) {
      const list = Array.isArray(cfg.stores) ? cfg.stores.filter(s => AL_STORES[s]) : [];
      return list.length ? list : ['big_market'];
    }
    function getPrimaryStore(cfg) {
      return getActiveStores(cfg)[0];
    }

    function resolveLocation(query, cityId) {
      let city = cityId ? CITIES.find(c => c.id === cityId) : null;
      const q = norm(query);
      if (!city && q) {
        const parts = q.split(',').map(p => p.trim()).filter(Boolean);
        const p0 = parts[0] || '';
        city = CITIES.find(c => norm(c.name) === p0 || norm(c.alt).split(' ').includes(p0)) ||
               CITIES.find(c => p0.length >= 3 && (norm(c.name).startsWith(p0) || norm(c.alt).includes(p0)));
        if (!city) {
          const target = parts[1] || p0;
          const country = COUNTRIES.find(c => norm(c.name) === target || norm(c.alt).split(' ').includes(target) || (target.length >= 4 && (norm(c.name).includes(target) || norm(c.alt).includes(target))));
          if (country) {
            return { id: null, cc: country.code, city: parts[1] ? query.split(',')[0].trim() : country.name, country: country.name, flag: country.flag, idx: country.idx, cur: CURRENCIES[country.cur] || CURRENCIES.EUR, tradition: TRADITIONS[country.tr] };
          }
          return { id: null, cc: 'XX', city: query.split(',')[0].trim() || 'Qyteti juaj', country: (query.split(',')[1] || 'Mesatare').trim(), flag: '🌍', idx: 52.0, cur: CURRENCIES.EUR, tradition: TRADITIONS.balkan };
        }
      }
      if (!city) city = CITIES[0];
      const country = COUNTRY_MAP[city.cc];
      return { id: city.id, cc: city.cc, city: city.name, country: country.name, flag: country.flag, idx: city.idx, cur: CURRENCIES[country.cur] || CURRENCIES.EUR, tradition: TRADITIONS[country.tr] };
    }

    const getDisplayCurrency = (loc, code) => (!code || code === 'LOCAL') ? loc.cur : (CURRENCIES[code] || loc.cur);

    function fmtMoney(val, cur, compact) {
      const safe = Number.isFinite(val) ? val : 0;
      const abs = Math.abs(safe);
      const sign = safe < 0 ? '-' : '';
      if (compact && abs >= 10000) {
        const k = (abs / 1000).toFixed(abs >= 100000 ? 0 : 1);
        return cur.code === 'ALL' ? `${sign}${k}k L` : `${sign}${cur.symbol}${k}k`;
      }
      const num = abs.toLocaleString('en-US', { minimumFractionDigits: cur.dec, maximumFractionDigits: cur.dec });
      return cur.code === 'ALL' ? `${sign}${num} L` : `${sign}${cur.symbol}${num}`;
    }

    function roundCur(val, cur) { const f = Math.pow(10, cur.dec); return Math.round(val * f) / f; }
    function roundFriendly(val, cur) {
      if (cur.dec === 0) {
        if (val >= 50000) return Math.round(val / 1000) * 1000;
        if (val >= 5000) return Math.round(val / 500) * 500;
        if (val >= 500) return Math.round(val / 50) * 50;
        return Math.max(50, Math.round(val / 10) * 10);
      }
      if (val >= 200) return Math.round(val / 10) * 10;
      if (val >= 50) return Math.round(val / 5) * 5;
      return Math.max(5, Math.round(val));
    }

    function unitPriceInCur(ingId, loc, cur, storeId) {
      const ing = INGREDIENTS[ingId];
      if (!ing) return 0;
      const stIdx = Math.max(0, AL_STORE_ORDER.indexOf(storeId || 'big_market'));
      const priceRow = LIVE_PRICES?.unitPricesALL?.[ingId];
      if (loc.cc === 'AL' && priceRow) {
        const cityMult = LIVE_PRICES?.cityMultipliers?.[loc.id] ?? 0.94;
        const priceAll = priceRow[stIdx] * cityMult;
        if (cur.code === 'ALL') return Math.round(priceAll);
        return roundCur((priceAll / CURRENCIES.ALL.rate) * cur.rate, cur);
      }
      const storeMult = stIdx === 0 ? 1.0 : stIdx === 1 ? 1.06 : stIdx === 2 ? 1.15 : 0.90;
      const usdUnit = ing.usd * (loc.idx / 100) * (loc.tradition.mult[ing.bucket] || 1) * storeMult;
      return roundCur(usdUnit * cur.rate, cur);
    }

    function ingCostInCur(ingId, amt, loc, cur, storeId) {
      const ing = INGREDIENTS[ingId];
      if (!ing) return 0;
      const u = unitPriceInCur(ingId, loc, cur, storeId);
      return ing.unit === 'pcs' ? u * amt : u * (amt / 1000);
    }

    function recipeCost(recipe, loc, cur, servings, storeId) {
      let total = 0;
      for (const [id, amt] of recipe.ing) total += ingCostInCur(id, amt * servings, loc, cur, storeId);
      return roundCur(total, cur);
    }

    function recDailyBudgets(loc, cur, snacks, storeId) {
      if (loc.cc === 'AL') {
        const cm = LIVE_PRICES?.cityMultipliers?.[loc.id] ?? 0.94;
        const stM = storeId === 'local' ? 0.90 : storeId === 'spar' ? 1.06 : storeId === 'conad' ? 1.16 : 1.0;
        const sn = snacks ? 1.14 : 1.0;
        const toCur = v => cur.code === 'ALL' ? v : (v / CURRENCIES.ALL.rate) * cur.rate;
        return { frugal: toCur(520 * cm * stM * sn), balanced: toCur(760 * cm * stM * sn), generous: toCur(1120 * cm * stM * sn) };
      }
      const m = loc.tradition.mult;
      const avgB = (m.produce + m.grains + m.plant_protein + m.poultry + m.dairy_eggs) / 5;
      const sc = (loc.idx / 100) * avgB * (snacks ? 1.12 : 1.0);
      return { frugal: 7.0 * sc * cur.rate, balanced: 11.0 * sc * cur.rate, generous: 16.2 * sc * cur.rate };
    }

    function recipeEligible(r, cfg) {
      for (const [id] of r.ing) {
        const ing = INGREDIENTS[id];
        if (!ing) continue;
        if (cfg.diet === 'vegan' && ing.animal) return false;
        if (cfg.diet === 'vegetarian' && (ing.meat || ing.seafood)) return false;
        if (cfg.diet === 'pescatarian' && ing.meat) return false;
        if (cfg.allergies.some(a => ing.alg.includes(a))) return false;
      }
      if (cfg.dislikes.length) {
        const rName = norm(r.name);
        for (const raw of cfg.dislikes) {
          const d = norm(raw);
          if (!d) continue;
          const sing = d.length > 4 && (d.endsWith('s') || d.endsWith('t') || d.endsWith('e')) ? d.slice(0, -1) : d;
          if (rName.includes(d) || (sing.length >= 3 && rName.includes(sing))) return false;
          for (const [id] of r.ing) {
            const ing = INGREDIENTS[id];
            if (!ing) continue;
            const toks = [norm(id.replace(/_/g, ' ')), norm(ing.name), ...ing.syn.map(norm)];
            if (toks.some(t => t === d || t === sing || t.includes(d) || (sing.length >= 3 && t.includes(sing)))) return false;
          }
        }
      }
      return true;
    }

    function fmtQty(amt, unit, id) {
      if (unit === 'pcs') {
        const r = Math.ceil(amt * 2) / 2;
        const base = r === 1 ? '1 copë' : `${Number.isInteger(r) ? r : r.toFixed(1)} copë`;
        if (id === 'eggs' && r >= 6) return `${base} (${Math.ceil(r / 10)} pako×10)`;
        return base;
      }
      if (unit === 'g') {
        if (amt >= 1000) return `${(amt / 1000).toFixed(2).replace(/\.?0+$/, '')} kg`;
        return `${Math.round(amt / 10) * 10 || Math.ceil(amt)} g`;
      }
      if (amt >= 1000) return `${(amt / 1000).toFixed(2).replace(/\.?0+$/, '')} L`;
      return `${Math.round(amt / 10) * 10 || Math.ceil(amt)} ml`;
    }

    function unitLabel(unit) { return unit === 'pcs' ? '/copë' : unit === 'ml' ? '/L' : '/kg'; }
    function makeRng(seed) { let s = (seed % 2147483647) || 12345; return () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; }; }

    function buildGroceries(days, loc, cur, servings, weekIdx, pantrySet, overrides, storeId, consolidate) {
      const targetDays = weekIdx === null ? days : days.filter(d => d.weekIndex === weekIdx);
      const rawMap = new Map();
      for (const d of targetDays) {
        for (const slot of Object.values(d.meals)) {
          if (!slot) continue;
          const r = RECIPE_MAP[slot.recipeId];
          if (!r) continue;
          for (const [id, amt] of r.ing) {
            const e = rawMap.get(id) || { amt: 0, mealCount: 0, daySet: new Set(), recipes: new Set() };
            e.amt += amt * servings;
            e.mealCount += 1;
            e.daySet.add(d.dayNum);
            e.recipes.add(r.name);
            rawMap.set(id, e);
          }
        }
      }

      const grouped = new Map();
      for (const [id, e] of rawMap.entries()) {
        const ing = INGREDIENTS[id];
        if (!ing) continue;
        const gMeta = consolidate ? CONSOLIDATION_GROUPS[id] : null;
        const key = gMeta ? gMeta.group : id;
        const lineEst = ingCostInCur(id, e.amt, loc, cur, storeId);
        const uPrice = unitPriceInCur(id, loc, cur, storeId);

        if (!grouped.has(key)) {
          grouped.set(key, {
            id: key, name: gMeta ? gMeta.label : ing.name, aisle: gMeta ? gMeta.aisle : ing.aisle,
            unit: ing.unit, amt: 0, estRaw: 0, mealCount: 0, daySet: new Set(), recipes: new Set(), parts: []
          });
        }
        const g = grouped.get(key);
        g.amt += e.amt;
        g.estRaw += lineEst;
        g.mealCount += e.mealCount;
        e.daySet.forEach(dn => g.daySet.add(dn));
        e.recipes.forEach(rn => g.recipes.add(rn));
        g.parts.push({ id, subLabel: gMeta ? gMeta.subLabel : ing.name, amt: e.amt, unitPrice: uPrice });
      }

      const list = [];
      for (const g of grouped.values()) {
        const est = roundCur(g.estRaw, cur);
        const inPantry = pantrySet.has(g.id);
        const custom = overrides[g.id];
        const eff = inPantry ? 0 : (custom !== undefined ? custom : est);
        const avgUnit = g.unit === 'pcs'
          ? roundCur(g.estRaw / Math.max(0.1, g.amt), cur)
          : roundCur((g.estRaw / Math.max(1, g.amt)) * 1000, cur);
        const breakdown = g.parts.length > 1
          ? g.parts.map(p => `${fmtQty(p.amt, g.unit, p.id)} ${p.subLabel}`).join(' + ')
          : '';
        list.push({
          id: g.id, name: g.name, aisle: g.aisle, unit: g.unit, amt: g.amt,
          qty: fmtQty(g.amt, g.unit, g.id), est, eff, avgUnit, unitLbl: unitLabel(g.unit),
          inPantry, custom, mealCount: g.mealCount, dayCount: g.daySet.size, breakdown,
          parts: g.parts, recipes: Array.from(g.recipes)
        });
      }
      return list.sort((a, b) => (AISLES[a.aisle].order - AISLES[b.aisle].order) || (b.eff - a.eff));
    }

    // Gjeneron FATURËN e plotë për secilin market të zgjedhur (1, 2, 3 ose të 4!)
    function buildFullStoreReceipts(days, loc, cur, servings, weekIdx, pantrySet, overrides, selectedStores, consolidate) {
      const receipts = selectedStores.map(stId => {
        const items = buildGroceries(days, loc, cur, servings, weekIdx, pantrySet, overrides, stId, consolidate)
          .filter(it => !it.inPantry);
        const total = roundCur(items.reduce((s, i) => s + i.eff, 0), cur);
        return { storeId: stId, store: AL_STORES[stId], items, total, mode: 'full' };
      });
      const minTotal = Math.min(...receipts.map(r => r.total));
      return receipts
        .map(r => ({ ...r, isCheapest: receipts.length > 1 && r.total <= minTotal + 0.01, diffFromBest: roundCur(r.total - minTotal, cur) }))
        .sort((a, b) => a.total - b.total);
    }

    // Gjeneron FATURAT E OPTIMIZUARA (ndarja e shportës ku çdo artikull shkon te marketi më i lirë nga ata të zgjedhur)
    function buildSplitStoreReceipts(days, loc, cur, servings, weekIdx, pantrySet, overrides, selectedStores, consolidate) {
      const byStore = Object.fromEntries(selectedStores.map(id => [id, []]));
      const perStoreLists = Object.fromEntries(
        selectedStores.map(stId => [stId, buildGroceries(days, loc, cur, servings, weekIdx, pantrySet, overrides, stId, consolidate)])
      );
      const baseList = perStoreLists[selectedStores[0]] || [];
      let totalOptimized = 0;
      for (let idx = 0; idx < baseList.length; idx++) {
        const baseItem = baseList[idx];
        if (baseItem.inPantry) continue;
        let bestStore = selectedStores[0];
        let bestItem = baseItem;
        for (const stId of selectedStores) {
          const cand = perStoreLists[stId].find(x => x.id === baseItem.id);
          if (cand && cand.eff < bestItem.eff) {
            bestStore = stId;
            bestItem = cand;
          }
        }
        byStore[bestStore].push(bestItem);
        totalOptimized += bestItem.eff;
      }
      const receipts = selectedStores
        .map(stId => {
          const items = byStore[stId];
          const total = roundCur(items.reduce((s, i) => s + i.eff, 0), cur);
          return { storeId: stId, store: AL_STORES[stId], items, total, mode: 'split' };
        })
        .filter(r => r.items.length > 0)
        .sort((a, b) => b.total - a.total);
      return { receipts, totalOptimized: roundCur(totalOptimized, cur) };
    }

    function compareStoresTotals(days, loc, cur, servings, pantrySet, overrides, consolidate) {
      const results = AL_STORE_ORDER.map(stId => {
        const items = buildGroceries(days, loc, cur, servings, null, pantrySet, overrides, stId, consolidate);
        const total = roundCur(items.reduce((s, i) => s + i.eff, 0), cur);
        return { id: stId, ...AL_STORES[stId], total };
      });
      const minTotal = Math.min(...results.map(r => r.total));
      return results.map(r => ({ ...r, isCheapest: r.total <= minTotal + 0.01 }));
    }

    function makeDay(dIdx, meals, cur) {
      let cost = 0, kcal = 0, p = 0, c = 0, f = 0;
      for (const m of Object.values(meals)) {
        if (!m) continue;
        cost += m.cost;
        const r = RECIPE_MAP[m.recipeId];
        if (r) { kcal += r.kcal; p += r.p; c += r.c; f += r.f; }
      }
      return { dayIndex: dIdx, weekIndex: Math.floor(dIdx / 7), dayNum: dIdx + 1, label: DAY_NAMES[dIdx % 7], isSun: dIdx % 7 === 6, isFri: dIdx % 7 === 4, meals, cost: roundCur(cost, cur), kcal, p, c, f };
    }

    function finalizeMetrics(cfg, loc, cur, days, eligibleCount, pantrySet, overrides) {
      const activeStores = getActiveStores(cfg);
      const storeCompare = compareStoresTotals(days, loc, cur, cfg.household, pantrySet, overrides, cfg.consolidate);
      // Kostoja referencë e shportës = më e lira ndër supermarketet e zgjedhura nga përdoruesi
      const selectedCompares = storeCompare.filter(s => activeStores.includes(s.id));
      const bestSelected = selectedCompares.slice().sort((a, b) => a.total - b.total)[0] || storeCompare[0];
      const plannedTotal = roundCur(days.reduce((s, d) => s + d.cost, 0), cur);
      const shopTotal = bestSelected ? bestSelected.total : plannedTotal;
      const n = days.length || 1;
      let locMeals = 0, totalMeals = 0;
      for (const d of days) for (const m of Object.values(d.meals)) {
        if (!m) continue;
        totalMeals++;
        const r = RECIPE_MAP[m.recipeId];
        if (r && (r.reg === loc.tradition.id || loc.tradition.neighbors.includes(r.reg))) locMeals++;
      }
      return {
        loc, cur, days, totalWeeks: Math.max(1, Math.ceil(days.length / 7)), eligibleCount,
        plannedTotal, shopTotal, bestStoreId: bestSelected?.id || activeStores[0], storeCompare,
        avgKcal: Math.round(days.reduce((s, d) => s + d.kcal, 0) / n),
        avgP: Math.round(days.reduce((s, d) => s + d.p, 0) / n),
        avgC: Math.round(days.reduce((s, d) => s + d.c, 0) / n),
        avgF: Math.round(days.reduce((s, d) => s + d.f, 0) / n),
        localPct: totalMeals ? Math.round((locMeals / totalMeals) * 100) : 0,
        warning: null
      };
    }

    function generatePlan(cfg, seed, existingDays, regenWeek, pantrySet, overrides) {
      const loc = resolveLocation(cfg.location, cfg.cityId);
      const cur = getDisplayCurrency(loc, cfg.currency);
      const daysCount = Math.min(31, Math.max(1, cfg.days));
      const servings = Math.min(8, Math.max(1, cfg.household));
      const primaryStore = getPrimaryStore(cfg);
      const rand = makeRng(seed);
      const eligible = RECIPES.filter(r => recipeEligible(r, cfg));
      if (!eligible.length) {
        return { loc, cur, days: [], totalWeeks: 1, eligibleCount: 0, plannedTotal: 0, shopTotal: 0, bestStoreId: primaryStore, storeCompare: [], avgKcal: 0, avgP: 0, avgC: 0, avgF: 0, localPct: 0, warning: 'Filtrat e zgjedhur nuk lanë asnjë recetë. Hiqni një kufizim për të vazhduar.' };
      }

      const costs = Object.fromEntries(eligible.map(r => [r.id, recipeCost(r, loc, cur, servings, primaryStore)]));
      const poolFor = t => {
        const exact = eligible.filter(r => r.types.includes(t));
        if (exact.length) return exact;
        if (t === 'dinner') return eligible.filter(r => r.types.includes('lunch')).length ? eligible.filter(r => r.types.includes('lunch')) : eligible;
        if (t === 'lunch') return eligible.filter(r => r.types.includes('dinner')).length ? eligible.filter(r => r.types.includes('dinner')) : eligible;
        return eligible;
      };
      const pools = { breakfast: poolFor('breakfast'), lunch: poolFor('lunch'), dinner: poolFor('dinner'), snack: poolFor('snack') };
      const activeTypes = cfg.snacks ? ['breakfast', 'lunch', 'dinner', 'snack'] : ['breakfast', 'lunch', 'dinner'];
      const dailyBudget = cfg.budget / daysCount;
      const recD = recDailyBudgets(loc, cur, cfg.snacks, primaryStore);
      const tight = dailyBudget < recD.balanced * servings * 0.9;
      const uses = new Map();
      const recUse = (id, d) => { const a = uses.get(id) || []; a.push(d); uses.set(id, a); };
      const days = [];
      const weekPerish = new Map();

      for (let dIdx = 0; dIdx < daysCount; dIdx++) {
        const wIdx = Math.floor(dIdx / 7);
        if (!weekPerish.has(wIdx)) weekPerish.set(wIdx, new Set());
        const wp = weekPerish.get(wIdx);
        const dow = dIdx % 7;
        const isSun = dow === 6, isFri = dow === 4;
        const exDay = existingDays && existingDays[dIdx];
        const keepWeek = regenWeek !== null && regenWeek !== undefined && wIdx !== regenWeek && exDay;
        const meals = { breakfast: null, lunch: null, dinner: null, snack: null };

        for (const t of activeTypes) {
          const ex = exDay && exDay.meals[t];
          if (ex && eligible.some(r => r.id === ex.recipeId) && (ex.locked || keepWeek)) {
            meals[t] = { ...ex, cost: costs[ex.recipeId] };
            recUse(ex.recipeId, dIdx);
            continue;
          }
          const share = t === 'breakfast' ? 0.18 : t === 'snack' ? 0.10 : 0.40;
          const target = dailyBudget * share;
          let best = pools[t][0], bestSc = -1e9;
          for (const cand of pools[t]) {
            let sc = 0;
            const isLoc = cand.reg === loc.tradition.id;
            const isNb = loc.tradition.neighbors.includes(cand.reg);
            sc += cfg.mode === 'authentic' ? (isLoc ? 64 : isNb ? 28 : 4) : (isLoc ? 38 : isNb ? 22 : 14);
            if (isSun && (t === 'lunch' || t === 'dinner') && cand.sun) sc += 26;
            if (isFri && (t === 'lunch' || t === 'dinner') && cand.fri) sc += 18;
            if (tight && cand.val) sc += 16;
            const c = costs[cand.id];
            if (target > 0) sc += c <= target ? (16 - Math.abs(0.85 - c / target) * 10) : -((c / target - 1) * (tight ? 75 : 40));
            for (const [ingId] of cand.ing) if (INGREDIENTS[ingId]?.perish && wp.has(ingId)) sc += 5;
            for (const pd of (uses.get(cand.id) || [])) {
              const dist = Math.abs(dIdx - pd);
              sc -= dist === 0 ? 180 : dist === 1 ? 95 : dist === 2 ? 55 : dist <= 4 ? 26 : 8;
            }
            sc += rand() * 8;
            if (sc > bestSc) { bestSc = sc; best = cand; }
          }
          meals[t] = { dayIndex: dIdx, type: t, recipeId: best.id, locked: false, cost: costs[best.id] };
          recUse(best.id, dIdx);
          for (const [ingId] of best.ing) if (INGREDIENTS[ingId]?.perish) wp.add(ingId);
        }
        days.push(makeDay(dIdx, meals, cur));
      }

      let total = days.reduce((s, d) => s + d.cost, 0);
      for (let it = 0; it < daysCount * 3 && cfg.budget > 0 && total > cfg.budget; it++) {
        let bestSwap = null;
        for (let di = 0; di < days.length; di++) {
          const day = days[di];
          if (regenWeek !== null && regenWeek !== undefined && day.weekIndex !== regenWeek) continue;
          const sameIds = new Set(Object.values(day.meals).filter(Boolean).map(m => m.recipeId));
          for (const t of activeTypes) {
            const slot = day.meals[t];
            if (!slot || slot.locked) continue;
            for (const cand of pools[t]) {
              if (cand.id === slot.recipeId || sameIds.has(cand.id)) continue;
              const sav = slot.cost - costs[cand.id];
              if (sav <= 0.01) continue;
              const cb = cand.reg === loc.tradition.id ? 1.45 : loc.tradition.neighbors.includes(cand.reg) ? 1.15 : 0.85;
              const sc = sav * cb;
              if (!bestSwap || sc > bestSwap.sc) bestSwap = { di, t, cand, sav, sc };
            }
          }
        }
        if (!bestSwap) break;
        const d = days[bestSwap.di];
        d.meals[bestSwap.t] = { ...d.meals[bestSwap.t], recipeId: bestSwap.cand.id, cost: costs[bestSwap.cand.id] };
        days[bestSwap.di] = makeDay(bestSwap.di, d.meals, cur);
        total -= bestSwap.sav;
      }

      return finalizeMetrics(cfg, loc, cur, days, eligible.length, pantrySet, overrides);
    }

    // ==================== 6. GJENDJA & RUAJTJA ====================
    function loadSaved() {
      try { const raw = localStorage.getItem(STORAGE_KEY); return raw ? JSON.parse(raw) : null; } catch { return null; }
    }

    const saved = loadSaved();
    const state = {
      step: 1,
      theme: saved?.theme === 'light' ? 'light' : 'dark',
      cfg: {
        budget: 5500, currency: 'LOCAL',
        location: 'Tiranë, Shqipëri', cityId: 'tirana-al',
        stores: ['big_market', 'spar'], // Multi-select default: Big Market + SPAR (mund të zgjedhësh 1, 2, 3 ose të 4!)
        consolidate: true,
        days: 7, household: 1, snacks: false,
        diet: 'omnivore', allergies: [], dislikes: [], mode: 'authentic',
        ...(saved?.cfg || {})
      },
      seed: 20261212,
      tab: 'receipts', // 'receipts' | 'groceries' | 'schedule' | 'insights'
      receiptMode: 'full', // 'full' (Faturë e plotë për çdo market) | 'split' (Ndarë sipas çmimit më të lirë)
      weekIdx: 0,
      groceryScope: 'all',
      pantry: new Set(Array.isArray(saved?.pantry) ? saved.pantry : []),
      overrides: saved?.overrides || {},
      recipeModal: null,
      swapModal: null,
      editingIng: null,
      toast: null,
      plan: null,
      liveSynced: false
    };

    function persist() {
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify({
          theme: state.theme, cfg: state.cfg,
          pantry: Array.from(state.pantry), overrides: state.overrides
        }));
      } catch {}
    }

    function applyTheme() {
      document.documentElement.setAttribute('data-theme', state.theme);
      const tc = document.querySelector('meta[name="theme-color"]');
      if (tc) tc.setAttribute('content', state.theme === 'dark' ? '#080C12' : '#F3F6FA');
    }
    applyTheme();

    // Sinkronizon live /api/prices ose prices.json (përditësohet automatikisht çdo datë 1 të muajit!)
    async function syncLivePrices() {
      if (!location.href.startsWith('http')) return;
      const now = new Date();
      const ym = `${now.getFullYear()}-${String(now.getMonth() + 1).padStart(2, '0')}`;
      const isLocal = location.hostname === '127.0.0.1' || location.hostname === 'localhost';
      const urls = isLocal ? [`./prices.json?v=${ym}`] : [`/api/prices?v=${ym}`, `./prices.json?v=${ym}`];
      for (const url of urls) {
        try {
          const res = await fetch(url, { cache: 'no-cache' });
          if (!res.ok) continue;
          const data = await res.json();
          if (data && data.unitPricesALL) {
            LIVE_PRICES = data;
            state.liveSynced = true;
            if (state.plan) repriceExistingDays();
            render();
            return;
          }
        } catch {}
      }
    }

    function flash(msg) {
      state.toast = msg;
      render();
      setTimeout(() => { if (state.toast === msg) { state.toast = null; render(); } }, 2500);
    }

    function buildReceiptShareText(rec, plan, scopeLbl) {
      const modeTitle = rec.mode === 'split' ? 'Faturë e Optimizuar (Pjesa e këtij marketi)' : 'Faturë e Plotë Pazari';
      const lines = [
        `🧾 *FATURA — ${rec.store.name}*`,
        `📍 ${plan.loc.city} · ${modeTitle} (${scopeLbl})`,
        `🗓️ Çmimet: ${LIVE_PRICES.monthLabel || 'Dhjetor 2026'} · 👥 ${state.cfg.household} ${state.cfg.household === 1 ? 'person' : 'persona'}`,
        `────────────────────`
      ];
      for (const it of rec.items) {
        lines.push(`• *${it.name}* — ${it.qty} → *${fmtMoney(it.eff, plan.cur)}* (${fmtMoney(it.avgUnit, plan.cur)}${it.unitLbl})`);
      }
      lines.push(
        `────────────────────`,
        `💰 *TOTALI (${rec.store.short}): ${fmtMoney(rec.total, plan.cur)}*`
      );
      if (location.href.startsWith('http')) lines.push('', `🔗 Krijuar me Terroir: ${location.href}`);
      return lines.join('\n');
    }

    function buildShareText(plan, groceries, scopeLbl) {
      const storesLbl = getActiveStores(state.cfg).map(id => AL_STORES[id].short).join(', ');
      const lines = [
        `⚡ *Terroir — Lista e Përmbledhur & Faturat*`,
        `📍 ${plan.loc.city}, ${plan.loc.country} · 🏪 ${storesLbl}`,
        `🗓️ ${state.cfg.days} ditë · 👥 ${state.cfg.household} ${state.cfg.household === 1 ? 'person' : 'persona'}`,
        `💰 Buxheti: ${fmtMoney(state.cfg.budget, plan.cur)} | Më e lira: ${fmtMoney(plan.shopTotal, plan.cur)}`,
        '',
        `*🛒 Lista e Përmbledhur (${scopeLbl}):*`
      ];
      for (const it of groceries) {
        if (it.inPantry) continue;
        lines.push(`▫️ *${it.name}* — ${it.qty} (${fmtMoney(it.eff, plan.cur)})`);
      }
      if (location.href.startsWith('http')) lines.push('', `🔗 Provoje edhe ti: ${location.href}`);
      return lines.join('\n');
    }

    const STEPS = [
      { n: 1, lbl: 'Buxheti' },
      { n: 2, lbl: 'Marketet' },
      { n: 3, lbl: 'Ditët' },
      { n: 4, lbl: 'Alergjitë' }
    ];

    function renderWizardTop() {
      return `
        <header class="top-bar no-print">
          <div class="top-bar-inner" style="max-width:580px">
            <div class="top-row">
              <div class="brand">
                <div class="brand-icon">T</div>
                <div>
                  <div class="brand-title">Terroir <span style="font-size:0.71rem;font-weight:800;color:var(--primary-ink);margin-left:3px">2.1</span></div>
                  <div class="brand-sub">Çmimet: ${esc(LIVE_PRICES.monthLabel || 'Dhjetor 2026')} · Auto çdo datë 1</div>
                </div>
              </div>
              <div class="top-actions">
                <span class="live-badge"><span class="live-dot"></span>Wolt AL</span>
                <button data-act="toggleTheme" class="btn-icon" aria-label="Ndërro temën">${state.theme === 'dark' ? '☀️' : '🌙'}</button>
              </div>
            </div>
            <div class="step-progress">
              ${STEPS.map(s => `
                <button class="step-seg" data-goto-step="${s.n}">
                  <div class="step-bar ${state.step === s.n ? 'active' : state.step > s.n ? 'done' : ''}"></div>
                  <div class="step-lbl ${state.step === s.n ? 'active' : ''}">${s.n}. ${s.lbl}</div>
                </button>
              `).join('')}
            </div>
          </div>
        </header>
      `;
    }

    function renderStep1(loc, cur) {
      const cfg = state.cfg;
      const primary = getPrimaryStore(cfg);
      const recD = recDailyBudgets(loc, cur, cfg.snacks, primary);
      const mult = cfg.days * cfg.household;
      const pF = roundFriendly(recD.frugal * mult, cur);
      const pB = roundFriendly(recD.balanced * mult, cur);
      const pG = roundFriendly(recD.generous * mult, cur);

      return `
        <main class="wizard-main">
          <div class="card">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
              <span class="eyebrow">⚡ Hapi 1 · Buxheti</span>
              <span class="mono" style="font-size:0.71rem;color:var(--muted)">Përditësimi: ${getNextFirstOfMonthLabel()}</span>
            </div>
            <h1 class="step-h1">Sa është buxheti juaj për pazar?</h1>
            <p class="step-desc">Zgjidhni 1 ose më shumë supermarkete (Big Market, SPAR, Conad, Pazari) dhe merrni faturën e detajuar për secilin market.</p>

            <label for="inp-budget" class="field-lbl">Shuma &amp; Monedha</label>
            <div class="input-row" style="margin-bottom:16px">
              <div class="budget-big-wrap">
                <span class="budget-sym">${cur.symbol.trim()}</span>
                <input id="inp-budget" type="number" inputmode="decimal" min="1" step="any" value="${cfg.budget}" class="input-box budget-big" />
              </div>
              <select id="sel-cur" class="cur-select" aria-label="Monedha">
                <option value="LOCAL" ${cfg.currency === 'LOCAL' ? 'selected' : ''}>${loc.cur.code}</option>
                ${loc.cur.code !== 'ALL' ? `<option value="ALL" ${cfg.currency === 'ALL' ? 'selected' : ''}>ALL</option>` : ''}
                ${loc.cur.code !== 'EUR' ? `<option value="EUR" ${cfg.currency === 'EUR' ? 'selected' : ''}>EUR</option>` : ''}
                ${loc.cur.code !== 'USD' ? `<option value="USD" ${cfg.currency === 'USD' ? 'selected' : ''}>USD</option>` : ''}
              </select>
            </div>

            <span class="field-lbl">Sugjerime reale (${esc(loc.city)} · ${cfg.days} ditë)</span>
            <div class="grid-3">
              <button data-set-budget="${pF}" class="preset-card ${cfg.budget === pF ? 'active' : ''}">
                <div class="sub">Ekonomik</div>
                <div class="val">${fmtMoney(pF, cur, true)}</div>
              </button>
              <button data-set-budget="${pB}" class="preset-card ${cfg.budget === pB ? 'active' : ''}">
                <div class="sub">I balancuar</div>
                <div class="val">${fmtMoney(pB, cur, true)}</div>
              </button>
              <button data-set-budget="${pG}" class="preset-card ${cfg.budget === pG ? 'active' : ''}">
                <div class="sub">I bollshëm</div>
                <div class="val">${fmtMoney(pG, cur, true)}</div>
              </button>
            </div>

            <div class="info-box" style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
              <span>🍗 Fileto pule: <strong class="mono" style="color:var(--ink)">${fmtMoney(unitPriceInCur('chicken_breast', loc, cur, primary), cur)}/kg</strong></span>
              <span>🥚 Vezë (10): <strong class="mono" style="color:var(--ink)">${fmtMoney(unitPriceInCur('eggs', loc, cur, primary) * 10, cur)}</strong></span>
              <span>🧀 Djathë: <strong class="mono" style="color:var(--ink)">${fmtMoney(unitPriceInCur('feta', loc, cur, primary), cur)}/kg</strong></span>
            </div>
          </div>
        </main>

        <div class="bottom-bar no-print">
          <div class="bottom-bar-inner">
            <div style="font-size:0.8rem;color:var(--muted)">Buxheti: <strong id="footer-budget" class="mono" style="color:var(--ink)">${fmtMoney(cfg.budget, cur)}</strong></div>
            <button data-next-step="2" class="btn btn-primary">Qyteti &amp; Marketet →</button>
          </div>
        </div>
      `;
    }

    function renderStep2(loc, cur) {
      const cfg = state.cfg;
      const activeStores = getActiveStores(cfg);
      const allSelected = activeStores.length === AL_STORE_ORDER.length;
      const q = norm(cfg.location);
      const matches = CITIES.filter(c => {
        const co = COUNTRY_MAP[c.cc];
        return !q || norm(c.name).includes(q) || norm(c.alt).includes(q) || norm(co.name).includes(q) || norm(co.alt).includes(q);
      }).slice(0, 6);

      return `
        <main class="wizard-main">
          <div class="card">
            <span class="eyebrow">📍 Hapi 2 · Qyteti &amp; Supermarketet</span>
            <h1 class="step-h1">Ku dhe në cilat markete blini?</h1>
            <p class="step-desc">Mund të zgjidhni <strong>1 ose më shumë markete</strong> (ose të gjitha) — do të nxjerrim faturë të veçantë për secilin market!</p>

            <label for="inp-loc" class="field-lbl">Qyteti</label>
            <input id="inp-loc" type="text" value="${esc(cfg.location)}" placeholder="p.sh. Tiranë, Vlorë, Durrës, Korçë..." class="input-box" style="margin-bottom:10px" />

            <div class="chips" style="margin-bottom:14px">
              ${QUICK_CITIES.map(id => {
                const c = CITIES.find(x => x.id === id);
                return `<button data-pick-city="${id}" class="chip ${cfg.cityId === id ? 'active' : ''}" style="padding:6px 10px;font-size:0.75rem">${COUNTRY_MAP[c.cc].flag} ${esc(c.name)}</button>`;
              }).join('')}
            </div>

            ${q && matches.length && !CITIES.some(c => `${c.name}, ${COUNTRY_MAP[c.cc].name}` === cfg.location) ? `
              <div class="city-list" style="margin-bottom:12px">
                ${matches.map(c => {
                  const co = COUNTRY_MAP[c.cc];
                  return `<button data-pick-city="${c.id}" class="city-row">
                    <span>${co.flag} <strong>${esc(c.name)}</strong>, ${esc(co.name)}</span>
                    <span class="mono" style="font-size:0.74rem;color:var(--muted)">${co.cur}</span>
                  </button>`;
                }).join('')}
              </div>
            ` : ''}

            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
              <span class="field-lbl" style="margin:0">Supermarketet (${activeStores.length}/${AL_STORE_ORDER.length} zgjedhur)</span>
              <button data-act="selectAllStores" class="chip ${allSelected ? 'cyan' : ''}" style="padding:4px 10px;font-size:0.72rem">${allSelected ? '✓ Të gjitha zgjedhur' : '+ Zgjidh të gjitha'}</button>
            </div>
            <div class="store-grid">
              ${AL_STORE_ORDER.map(id => {
                const st = AL_STORES[id];
                const on = activeStores.includes(id);
                const chPrice = unitPriceInCur('chicken_breast', loc, cur, id);
                return `
                  <button data-toggle-store="${id}" class="store-card ${on ? 'active' : ''}">
                    <div class="store-top">
                      <span class="store-name"><span class="store-dot" style="background:${st.color}"></span>${st.short}</span>
                      <span class="store-chk">${on ? '✓' : ''}</span>
                    </div>
                    <div class="store-tag">${st.tag}</div>
                    <div class="mono" style="font-size:0.73rem;color:var(--primary-ink);margin-top:2px">Pulë: ${fmtMoney(chPrice, cur)}/kg</div>
                  </button>
                `;
              }).join('')}
            </div>
          </div>
        </main>

        <div class="bottom-bar no-print">
          <div class="bottom-bar-inner">
            <button data-goto-step="1" class="btn btn-sec">← Kthehu</button>
            <button data-next-step="3" class="btn btn-primary">Ditët &amp; Personat →</button>
          </div>
        </div>
      `;
    }

    function renderStep3(cur) {
      const cfg = state.cfg;
      const daily = cfg.budget / Math.max(1, cfg.days);
      return `
        <main class="wizard-main">
          <div class="card">
            <span class="eyebrow">🗓️ Hapi 3 · Kohëzgjatja &amp; Familja</span>
            <h1 class="step-h1">Për sa ditë po planifikoni?</h1>
            <p class="step-desc">Të gjitha sasitë (p.sh. x kg pulë, vezë, oriz, perime) përmblidhen bashkë për të gjithë periudhën dhe nxirren në faturë.</p>

            <div class="grid-5" style="margin-bottom:14px">
              ${[[3, '3 Ditë'], [5, '5 Ditë'], [7, '1 Javë'], [14, '2 Javë'], [30, '1 Muaj']].map(([d, sub]) => `
                <button data-set-days="${d}" class="preset-card ${cfg.days === d ? 'active' : ''}" style="text-align:center;padding:11px 6px">
                  <div class="val" style="font-size:1rem">${d}d</div>
                  <div class="sub">${sub}</div>
                </button>
              `).join('')}
            </div>

            <div class="info-box" style="margin-top:0;margin-bottom:14px">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap;font-weight:700;color:var(--ink);margin-bottom:8px">
                <span>Zgjidhni saktë (1–31 ditë)</span>
                <span class="mono" style="color:var(--primary-ink)">${cfg.days} ditë (~${fmtMoney(daily, cur)}/ditë)</span>
              </div>
              <input id="rng-days" type="range" min="1" max="31" value="${cfg.days}" style="width:100%;accent-color:var(--primary);height:8px" />
            </div>

            <div style="display:flex;flex-direction:column;gap:10px">
              <div class="stepper-card">
                <div>
                  <div style="font-weight:750;font-size:0.9rem">Numri i personave</div>
                  <div style="font-size:0.75rem;color:var(--muted)">Sasitë në faturë llogariten automatikisht</div>
                </div>
                <div style="display:flex;align-items:center;gap:10px">
                  <button data-hh="-1" class="step-btn-sq">−</button>
                  <span class="mono" style="font-weight:800;font-size:1.05rem;min-width:22px;text-align:center">${cfg.household}</span>
                  <button data-hh="1" class="step-btn-sq">+</button>
                </div>
              </div>

              <label class="stepper-card" style="cursor:pointer">
                <div>
                  <div style="font-weight:750;font-size:0.9rem">Përfshi meze ditore</div>
                  <div style="font-size:0.75rem;color:var(--muted)">Fruta, kos ose tarator pasdite</div>
                </div>
                <input id="chk-snacks" type="checkbox" ${cfg.snacks ? 'checked' : ''} style="width:22px;height:22px;accent-color:var(--primary)" />
              </label>
            </div>
          </div>
        </main>

        <div class="bottom-bar no-print">
          <div class="bottom-bar-inner">
            <button data-goto-step="2" class="btn btn-sec">← Kthehu</button>
            <button data-next-step="4" class="btn btn-primary">Alergjitë &amp; Shijet →</button>
          </div>
        </div>
      `;
    }

    function renderStep4() {
      const cfg = state.cfg;
      const safeCount = RECIPES.filter(r => recipeEligible(r, cfg)).length;
      const stCount = getActiveStores(cfg).length;
      return `
        <main class="wizard-main">
          <div class="card">
            <span class="eyebrow">🛡️ Hapi 4 · Filtrat &amp; Shijet</span>
            <h1 class="step-h1">Alergji ose ushqime që nuk i pëlqeni?</h1>
            <p class="step-desc">Çdo recetë filtrohet përbërës për përbërës. Do të gjenerohen <strong>${stCount} ${stCount === 1 ? 'faturë marketi' : 'fatura marketesh'}</strong>.</p>

            <span class="field-lbl">Stili i ushqyerjes</span>
            <div class="chips" style="margin-bottom:14px">
              ${DIETS.map(([id, lbl]) => `<button data-diet="${id}" class="chip ${cfg.diet === id ? 'active' : ''}">${lbl}</button>`).join('')}
            </div>

            <span class="field-lbl">Përjashto alergjenët</span>
            <div class="chips" style="margin-bottom:14px">
              ${ALLERGENS.map(([id, lbl]) => {
                const on = cfg.allergies.includes(id);
                return `<button data-alg="${id}" class="chip ${on ? 'danger' : ''}">${on ? '✕ ' : ''}Pa ${lbl}</button>`;
              }).join('')}
            </div>

            <span class="field-lbl">Ushqime që nuk i pëlqeni</span>
            <div class="input-row" style="margin-bottom:10px">
              <input id="inp-dislike" type="text" placeholder="p.sh. kërpudha, ullinj, patëllxhan..." class="input-box" style="height:44px;font-size:0.9rem" />
              <button data-act="addDislike" class="btn btn-sec" style="height:44px">Shto</button>
            </div>
            ${cfg.dislikes.length ? `
              <div class="chips" style="margin-bottom:10px">
                ${cfg.dislikes.map(d => `<span class="chip danger" style="display:inline-flex;align-items:center;gap:6px">Pa ${esc(d)} <button data-rm-dislike="${esc(d)}" style="color:#fff;font-weight:800;font-size:0.95rem">×</button></span>`).join('')}
              </div>
            ` : ''}
            <div class="chips" style="margin-bottom:14px">
              ${DISLIKE_SUGG.filter(s => !cfg.dislikes.some(d => norm(d) === norm(s))).slice(0, 6).map(s => `<button data-quick-dislike="${s}" class="chip" style="padding:5px 10px;font-size:0.74rem">+ ${s}</button>`).join('')}
            </div>

            <span class="field-lbl">Tradita Kulinare</span>
            <div class="grid-2">
              <button data-mode="authentic" class="preset-card ${cfg.mode === 'authentic' ? 'active' : ''}">
                <div style="font-weight:800;font-size:0.84rem">Traditë Shqiptare</div>
                <div class="sub">Fokus te kuzhina vendase</div>
              </button>
              <button data-mode="balanced" class="preset-card ${cfg.mode === 'balanced' ? 'active' : ''}">
                <div style="font-weight:800;font-size:0.84rem">Shqiptare + Botërore</div>
                <div class="sub">75% lokale · 25% larmi</div>
              </button>
            </div>
          </div>
        </main>

        <div class="bottom-bar no-print">
          <div class="bottom-bar-inner">
            <button data-goto-step="3" class="btn btn-sec">← Kthehu</button>
            <button data-act="finishWizard" class="btn btn-primary">⚡ Krijo Planin &amp; Faturat (${safeCount})</button>
          </div>
        </div>
      `;
    }

    function renderStep5() {
      const plan = state.plan;
      const { loc, cur, days } = plan;
      const cfg = state.cfg;
      const activeStores = getActiveStores(cfg);
      const bestStore = AL_STORES[plan.bestStoreId] || AL_STORES[activeStores[0]];
      const effScope = days.length <= 7 ? 'all' : state.groceryScope;
      const weekArg = effScope === 'week' ? state.weekIdx : null;
      const groceries = buildGroceries(days, loc, cur, cfg.household, weekArg, state.pantry, state.overrides, bestStore.id, cfg.consolidate);
      const fullGroceries = buildGroceries(days, loc, cur, cfg.household, null, state.pantry, state.overrides, bestStore.id, cfg.consolidate);
      const utilPct = cfg.budget > 0 ? Math.min(100, (plan.shopTotal / cfg.budget) * 100) : 100;
      const over = cfg.budget > 0 && plan.shopTotal > cfg.budget * 1.03;
      const remaining = cfg.budget - plan.shopTotal;
      const weekDays = days.filter(d => d.weekIndex === state.weekIdx);
      const weekCost = roundCur(weekDays.reduce((s, d) => s + d.cost, 0), cur);
      const scopeLbl = effScope === 'week' ? `Java ${state.weekIdx + 1}` : `${days.length} ditë`;
      const woltUrl = WOLT_CITY_URLS[loc.id] || 'https://wolt.com/sq/alb/tirana/category/supermarkets';
      const allSelected = activeStores.length === AL_STORE_ORDER.length;

      return `
        <header class="top-bar no-print">
          <div class="top-bar-inner">
            <div class="top-row">
              <div class="brand">
                <div class="brand-icon">T</div>
                <div style="min-width:0">
                  <div class="brand-title">${loc.flag} ${esc(loc.city)}</div>
                  <div class="brand-sub mono">${cfg.days}d · ${activeStores.length} ${activeStores.length === 1 ? 'market' : 'markete'} · ${fmtMoney(plan.shopTotal, cur)}</div>
                </div>
              </div>
              <div class="top-actions">
                <button data-act="shareWa" class="btn btn-wa btn-sm" style="padding:0 10px;font-size:0.76rem">📲 WA</button>
                <button data-act="regen" class="btn-icon" style="background:var(--primary-soft);border-color:var(--primary);color:var(--primary-ink);font-weight:900" aria-label="Rifresko planin" title="Rifresko planin">↻</button>
                <button data-goto-step="1" class="btn-icon" aria-label="Ndrysho parametrat" title="Ndrysho">⚙️</button>
                <button data-act="toggleTheme" class="btn-icon" aria-label="Ndërro temën">${state.theme === 'dark' ? '☀️' : '🌙'}</button>
              </div>
            </div>
          </div>
        </header>

        <main class="plan-main">
          <!-- Shiriti i parametrave & Përditësimit Mujor Automatik -->
          <div class="step-pills no-print">
            <button data-goto-step="1" class="pill-mini">💰 Buxheti: <strong class="mono">${fmtMoney(cfg.budget, cur)}</strong></button>
            <button data-goto-step="2" class="pill-mini">🏪 <strong>${activeStores.length} ${activeStores.length === 1 ? AL_STORES[activeStores[0]].short : 'markete'}</strong></button>
            <button data-goto-step="3" class="pill-mini">🗓️ <strong>${cfg.days}d · ${cfg.household}p</strong></button>
            <span class="pill-mini" style="color:var(--primary-ink)">🔄 Auto: ${getNextFirstOfMonthLabel()}</span>
          </div>

          ${plan.warning ? `<div class="card" style="border-color:var(--danger);color:var(--danger);font-size:0.88rem">${esc(plan.warning)}</div>` : ''}

          <!-- BENTO 1: Buxheti + Zgjedhja Multi-Market & Krahasimi -->
          <section class="summary-grid">
            <div class="card" style="padding:16px 18px">
              <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:8px">
                <div>
                  <div class="mono" style="font-size:1.65rem;font-weight:850;line-height:1.08">${fmtMoney(plan.shopTotal, cur)}</div>
                  <div style="font-size:0.74rem;color:var(--muted);margin-top:3px">Më e lira (${bestStore.short}) · buxheti ${fmtMoney(cfg.budget, cur)}</div>
                </div>
                <span class="status-badge" style="background:${over ? 'var(--danger)' : 'var(--primary)'}">${over ? 'Mbi buxhet' : 'Brenda buxhetit'}</span>
              </div>
              <div class="progress-track">
                <div class="progress-fill" style="width:${utilPct}%;background:${over ? 'var(--danger)' : 'linear-gradient(90deg,#10B981,#38BDF8)'}"></div>
              </div>
              <div class="metrics-3">
                <div><div style="color:var(--muted)">Mes. ditore</div><strong class="mono">${fmtMoney(plan.shopTotal / Math.max(1, days.length), cur)}</strong></div>
                <div><div style="color:var(--muted)">${remaining >= 0 ? 'Kursehet' : 'Tejkalim'}</div><strong class="mono" style="color:${remaining >= 0 ? 'var(--primary-ink)' : 'var(--danger)'}">${fmtMoney(Math.abs(remaining), cur)}</strong></div>
                <div><div style="color:var(--muted)">Energjia</div><strong class="mono">${plan.avgKcal} kcal</strong></div>
              </div>
            </div>

            <div class="card" style="padding:16px 18px;display:flex;flex-direction:column;gap:10px">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
                <div>
                  <div style="font-weight:800;font-size:0.93rem">Zgjidh 1 ose më shumë Markete · ${esc(loc.city)}</div>
                  <div style="font-size:0.71rem;color:var(--muted)">Çmimet: <strong>${esc(LIVE_PRICES.monthLabel || 'Dhjetor 2026')}</strong> · Përditësim automatik çdo datë 1</div>
                </div>
                <div style="display:flex;gap:6px;align-items:center">
                  <button data-act="selectAllStores" class="chip ${allSelected ? 'cyan' : ''}" style="padding:4px 9px;font-size:0.7rem">${allSelected ? '✓ Të 4' : '+ Të gjitha'}</button>
                  <a href="${woltUrl}" target="_blank" rel="noopener" class="live-badge" style="text-decoration:none"><span class="live-dot"></span>Wolt ↗</a>
                </div>
              </div>
              <div class="compare-grid">
                ${plan.storeCompare.map(c => {
                  const on = activeStores.includes(c.id);
                  return `
                    <button data-toggle-store="${c.id}" class="cmp-tile ${on ? 'active' : ''}">
                      <div class="cmp-head">
                        <span style="font-size:0.75rem;font-weight:800;display:inline-flex;align-items:center"><span class="store-dot" style="background:${c.color}"></span>${c.short}</span>
                        <span class="store-chk" style="width:17px;height:17px;font-size:0.65rem">${on ? '✓' : ''}</span>
                      </div>
                      <div style="display:flex;align-items:baseline;justify-content:space-between;gap:4px">
                        <span class="mono" style="font-size:0.93rem;font-weight:850">${fmtMoney(c.total, cur)}</span>
                        ${c.isCheapest ? '<span class="cmp-best">Më lirë</span>' : ''}
                      </div>
                    </button>
                  `;
                }).join('')}
              </div>
            </div>
          </section>

          <!-- Tabet Desktop -->
          <div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:10px" class="no-print">
            <div class="desktop-tabs">
              <button data-tab="receipts" class="d-tab ${state.tab === 'receipts' ? 'active' : ''}">🧾 Faturat (${activeStores.length})</button>
              <button data-tab="groceries" class="d-tab ${state.tab === 'groceries' ? 'active' : ''}">🛒 Pazari i Përmbledhur (${fullGroceries.length})</button>
              <button data-tab="schedule" class="d-tab ${state.tab === 'schedule' ? 'active' : ''}">📅 Orari (${days.length}d)</button>
              <button data-tab="insights" class="d-tab ${state.tab === 'insights' ? 'active' : ''}">📊 Analiza</button>
            </div>
            ${plan.totalWeeks > 1 && state.tab === 'schedule' ? `
              <div class="step-pills" style="flex:1;justify-content:flex-start">
                ${Array.from({ length: plan.totalWeeks }, (_, w) => {
                  const s = w * 7 + 1, e = Math.min((w + 1) * 7, days.length);
                  return `<button data-week="${w}" class="chip ${state.weekIdx === w ? 'active' : ''}" style="padding:6px 12px;font-size:0.76rem">Java ${w + 1} (D${s}–${e})</button>`;
                }).join('')}
              </div>
            ` : ''}
          </div>

          ${state.tab === 'receipts' ? renderReceiptsTab(plan, activeStores, weekArg, scopeLbl, cur) : ''}
          ${state.tab === 'groceries' ? renderGroceries(groceries, effScope, cur, plan, scopeLbl, bestStore) : ''}
          ${state.tab === 'schedule' ? renderSchedule(weekDays, weekCost, cur, fullGroceries.length) : ''}
          ${state.tab === 'insights' ? renderInsights(plan, fullGroceries, cur, bestStore) : ''}
        </main>

        <!-- SHIRITI FIKS POSHTË NË CELULAR -->
        <nav class="mobile-nav no-print" aria-label="Navigimi në celular">
          <button data-tab="receipts" class="m-nav-btn ${state.tab === 'receipts' ? 'active' : ''}">
            <span class="m-nav-ico">🧾</span><span>Faturat (${activeStores.length})</span>
          </button>
          <button data-tab="groceries" class="m-nav-btn ${state.tab === 'groceries' ? 'active' : ''}">
            <span class="m-nav-ico">🛒</span><span>Pazari (${fullGroceries.length})</span>
          </button>
          <button data-tab="schedule" class="m-nav-btn ${state.tab === 'schedule' ? 'active' : ''}">
            <span class="m-nav-ico">📅</span><span>Orari</span>
          </button>
          <button data-tab="insights" class="m-nav-btn ${state.tab === 'insights' ? 'active' : ''}">
            <span class="m-nav-ico">📊</span><span>Analiza</span>
          </button>
        </nav>
      `;
    }

    function renderReceiptsTab(plan, activeStores, weekArg, scopeLbl, cur) {
      const cfg = state.cfg;
      const multi = activeStores.length > 1;
      const mode = multi ? state.receiptMode : 'full';
      const fullReceipts = buildFullStoreReceipts(plan.days, plan.loc, cur, cfg.household, weekArg, state.pantry, state.overrides, activeStores, cfg.consolidate);
      const splitData = multi ? buildSplitStoreReceipts(plan.days, plan.loc, cur, cfg.household, weekArg, state.pantry, state.overrides, activeStores, cfg.consolidate) : null;
      const receipts = mode === 'split' && splitData ? splitData.receipts : fullReceipts;
      const cheapestSingle = fullReceipts[0]?.total || 0;
      const splitSavings = splitData ? roundCur(cheapestSingle - splitData.totalOptimized, cur) : 0;

      return `
        <div class="card" style="padding:14px 16px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px" class="no-print">
          <div>
            <div style="font-weight:850;font-size:0.95rem">🧾 Faturat e Blerjes · ${scopeLbl} (${cfg.household} ${cfg.household === 1 ? 'person' : 'persona'})</div>
            <div style="font-size:0.75rem;color:var(--muted)">
              ${multi
                ? (mode === 'full'
                    ? `Shfaqet <strong>fatura e plotë</strong> për secilin prej ${activeStores.length} marketeve të zgjedhura.`
                    : `Çdo artikull shkon te marketi më i lirë · Totali i kombinuar: <strong class="mono" style="color:var(--primary-ink)">${fmtMoney(splitData.totalOptimized, cur)}</strong>${splitSavings > 0 ? ` (kursen ${fmtMoney(splitSavings, cur)})` : ''}`)
                : `Fatura e plotë e përmbledhur në kg/L për <strong>${AL_STORES[activeStores[0]].name}</strong>.`}
            </div>
          </div>
          ${multi ? `
            <div class="chips">
              <button data-rmode="full" class="chip ${mode === 'full' ? 'active' : ''}" style="padding:6px 11px;font-size:0.75rem">🧾 Faturë e Plotë (${activeStores.length})</button>
              <button data-rmode="split" class="chip ${mode === 'split' ? 'active' : ''}" style="padding:6px 11px;font-size:0.75rem">⚡ Ndarë (Më lirë)</button>
            </div>
          ` : ''}
        </div>

        <div class="receipts-grid">
          ${receipts.map((rec, idx) => `
            <article class="receipt-card">
              <div class="receipt-accent" style="background:${rec.store.color}"></div>
              <header class="receipt-head">
                <div>
                  <div style="display:flex;align-items:center;gap:7px;flex-wrap:wrap">
                    <strong style="font-size:1.02rem;font-weight:850">${rec.store.name}</strong>
                    ${rec.isCheapest ? '<span class="cmp-best">Fatura më e lirë</span>' : ''}
                    ${rec.mode === 'split' ? `<span class="cmp-best" style="background:var(--cyan);color:#041319">Ndalesa #${idx + 1}</span>` : ''}
                  </div>
                  <div class="receipt-meta">📍 ${esc(plan.loc.city)} · ${rec.items.length} ${rec.items.length === 1 ? 'artikull' : 'artikuj'} · ${scopeLbl} · Çmimet ${esc(LIVE_PRICES.monthLabel || 'Dhjetor 2026')}</div>
                </div>
                <div style="text-align:right;flex-shrink:0">
                  <div class="mono" style="font-size:1.18rem;font-weight:900;color:var(--primary-ink)">${fmtMoney(rec.total, cur)}</div>
                  ${rec.mode === 'full' && rec.diffFromBest > 0 ? `<div class="mono" style="font-size:0.69rem;color:var(--amber)">+${fmtMoney(rec.diffFromBest, cur)}</div>` : ''}
                </div>
              </header>

              <div class="receipt-body">
                ${rec.items.map(it => `
                  <div class="receipt-line">
                    <div style="min-width:0;padding-right:6px">
                      <div style="font-weight:700;color:var(--ink)">${esc(it.name)}</div>
                      <div class="unit-tag">${it.qty} × ${fmtMoney(it.avgUnit, cur)}${it.unitLbl}${it.breakdown ? ` · ${esc(it.breakdown)}` : ''}</div>
                    </div>
                    <strong class="mono" style="font-size:0.84rem;flex-shrink:0">${fmtMoney(it.eff, cur)}</strong>
                  </div>
                `).join('')}
              </div>

              <footer class="receipt-foot">
                <div class="receipt-total-row">
                  <span>TOTALI (${rec.store.short})</span>
                  <span class="mono" style="color:var(--primary-ink)">${fmtMoney(rec.total, cur)}</span>
                </div>
                <div style="display:grid;grid-template-columns:1fr 1fr;gap:8px" class="no-print">
                  <button data-wa-receipt="${rec.storeId}:${rec.mode}" class="btn btn-wa btn-sm">📲 WhatsApp</button>
                  <button data-copy-receipt="${rec.storeId}:${rec.mode}" class="btn btn-sec btn-sm">📋 Kopjo Faturën</button>
                </div>
                <div style="font-size:0.68rem;color:var(--muted);text-align:center">
                  🔄 Përditësim automatik i çmimeve: <strong>${getNextFirstOfMonthLabel()}</strong>
                </div>
              </footer>
            </article>
          `).join('')}
        </div>
      `;
    }

    function renderSchedule(weekDays, weekCost, cur, grocCount) {
      return `
        <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;font-size:0.8rem;color:var(--muted)">
          <span><strong>Java ${state.weekIdx + 1}</strong> · <strong class="mono" style="color:var(--ink)">${fmtMoney(weekCost, cur)}</strong> · Prek gatimin për recetën</span>
          <div style="display:flex;gap:7px" class="no-print">
            <button data-tab="receipts" class="btn btn-sec btn-sm">🧾 Shiko Faturat</button>
            <button data-act="regenWeek" class="btn btn-sec btn-sm">Përziej Javën</button>
          </div>
        </div>
        <div class="days-grid">
          ${weekDays.map(d => `
            <article class="day-card">
              <header class="day-head ${d.isSun ? 'sun' : ''}">
                <div><strong>Dita ${d.dayNum}</strong> <span style="font-size:0.74rem;color:var(--muted);text-transform:uppercase;margin-left:5px">${d.label}${d.isSun ? ' · E Diel' : ''}</span></div>
                <div class="mono" style="font-size:0.82rem"><span style="color:var(--muted);margin-right:8px">${d.kcal} kcal</span><strong>${fmtMoney(d.cost, cur)}</strong></div>
              </header>
              ${['breakfast', 'lunch', 'dinner', 'snack'].map(t => {
                const slot = d.meals[t];
                if (!slot) return '';
                const r = RECIPE_MAP[slot.recipeId];
                if (!r) return '';
                return `
                  <div class="meal-item">
                    <div class="meal-top">
                      <span class="meal-tag">${MEAL_NAMES[t]}</span>
                      <div style="display:flex;gap:5px" class="no-print">
                        <button data-lock="${d.dayIndex}:${t}" class="btn btn-sm" style="height:26px;padding:0 8px;font-size:0.7rem;border:1px solid var(--border);background:${slot.locked ? 'var(--primary)' : 'var(--subtle)'};color:${slot.locked ? '#04150E' : 'var(--muted)'}">${slot.locked ? 'Fiksuar' : 'Fikso'}</button>
                        <button data-swap="${d.dayIndex}:${t}" class="btn btn-sm" style="height:26px;padding:0 8px;font-size:0.7rem;border:1px solid var(--border);background:var(--subtle);color:var(--muted)">Ndërro</button>
                      </div>
                    </div>
                    <button data-recipe="${d.dayIndex}:${t}" class="meal-name">${esc(r.name)}</button>
                    <div class="meal-foot">
                      <span>${r.min} min · ${r.p}g prot.${r.val ? ' · Ekonomike' : ''}</span>
                      <strong class="mono" style="color:var(--ink)">${fmtMoney(slot.cost, cur)}</strong>
                    </div>
                  </div>
                `;
              }).join('')}
            </article>
          `).join('')}
        </div>
      `;
    }

    function renderGroceries(groceries, effScope, cur, plan, scopeLbl, st) {
      const byAisle = new Map();
      for (const it of groceries) {
        const arr = byAisle.get(it.aisle) || [];
        arr.push(it);
        byAisle.set(it.aisle, arr);
      }
      const rawTotal = groceries.reduce((s, i) => s + i.est, 0);
      const buyTotal = groceries.reduce((s, i) => s + i.eff, 0);
      const savedAmt = groceries.filter(i => i.inPantry).reduce((s, i) => s + i.est, 0);
      const checked = groceries.filter(i => i.inPantry).length;

      return `
        <div class="card" style="padding:13px 15px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px" class="no-print">
          <div>
            <div style="font-weight:800;font-size:0.92rem">📦 Lista e Përmbledhur · ${scopeLbl}</div>
            <div style="font-size:0.75rem;color:var(--muted)">Të gjitha sasitë bashkë për <strong>${plan.days.length} ditë · ${state.cfg.household} ${state.cfg.household === 1 ? 'person' : 'persona'}</strong> (çmimet: ${st.short})</div>
          </div>
          <div class="chips">
            <button data-act="toggleConsolidate" class="chip ${state.cfg.consolidate ? 'active' : ''}" style="padding:6px 11px;font-size:0.75rem">${state.cfg.consolidate ? '✓ Grupuar (p.sh. Pulë kg)' : 'Ndarë sipas prerjes'}</button>
            ${plan.days.length > 7 ? `
              <button data-gscope="all" class="chip ${effScope === 'all' ? 'cyan' : ''}" style="padding:6px 11px;font-size:0.75rem">Gjithë ${plan.days.length}d</button>
              <button data-gscope="week" class="chip ${effScope === 'week' ? 'cyan' : ''}" style="padding:6px 11px;font-size:0.75rem">Java ${state.weekIdx + 1}</button>
            ` : ''}
          </div>
        </div>

        <div class="groc-layout">
          <div>
            ${Array.from(byAisle.entries()).map(([aisle, items]) => {
              const sub = items.reduce((s, i) => s + i.eff, 0);
              return `
                <div class="aisle-card">
                  <div class="aisle-head">
                    <strong style="font-size:0.9rem">${AISLES[aisle].label}</strong>
                    <span class="mono" style="font-size:0.76rem;color:var(--muted)">${items.length} artikuj · ${fmtMoney(sub, cur)}</span>
                  </div>
                  ${items.map(it => `
                    <div class="groc-row ${it.inPantry ? 'done' : ''}">
                      <label style="display:flex;align-items:flex-start;gap:10px;flex:1;min-width:185px;cursor:pointer">
                        <input type="checkbox" data-pantry="${it.id}" ${it.inPantry ? 'checked' : ''} style="width:19px;height:19px;margin-top:2px;accent-color:var(--primary)" />
                        <div>
                          <div class="groc-title" style="font-weight:750;font-size:0.92rem">${esc(it.name)}</div>
                          <div style="font-size:0.73rem;color:var(--muted)">
                            Përdoret në <strong>${it.mealCount} ${it.mealCount === 1 ? 'vakt' : 'vakte'}</strong> (${it.dayCount} ditë) · <span class="unit-tag">${fmtMoney(it.avgUnit, cur)}${it.unitLbl} te ${st.short}</span>
                          </div>
                          ${it.breakdown ? `<span class="sub-breakdown">${esc(it.breakdown)}</span>` : ''}
                        </div>
                      </label>
                      <div style="display:flex;align-items:center;gap:8px">
                        <span class="qty-pill">${it.qty}</span>
                        ${state.editingIng === it.id ? `
                          <input id="inp-price-edit" type="number" inputmode="decimal" min="0" step="any" value="${(it.custom ?? it.est).toFixed(cur.dec)}" style="width:74px;height:32px;padding:0 7px;border-radius:9px;border:1px solid var(--primary);background:var(--bg);font-family:var(--font-mono);font-size:0.8rem" />
                          <button data-save-price="${it.id}" class="btn btn-primary btn-sm">Ruaj</button>
                        ` : `
                          <strong class="mono" style="font-size:0.86rem;min-width:64px;text-align:right">${it.inPantry ? 'Në shtëpi' : fmtMoney(it.eff, cur)}</strong>
                          ${!it.inPantry ? `<button data-edit-price="${it.id}" class="btn btn-sec btn-sm no-print" style="height:28px;padding:0 8px;font-size:0.71rem">✎</button>` : ''}
                        `}
                      </div>
                    </div>
                  `).join('')}
                </div>
              `;
            }).join('')}
          </div>

          <aside class="card" style="padding:18px;display:flex;flex-direction:column;gap:10px">
            <div style="display:flex;justify-content:space-between;align-items:center">
              <h3 style="margin:0;font-size:1rem;font-weight:800">Shporta · ${st.short}</h3>
              ${checked || Object.keys(state.overrides).length ? `<button data-act="resetGroceries" style="font-size:0.75rem;color:var(--muted);text-decoration:underline">Rivendos</button>` : ''}
            </div>
            <div style="display:flex;justify-content:space-between;font-size:0.84rem;color:var(--ink-2)"><span>Artikuj të përmbledhur</span><span class="mono">${groceries.length}</span></div>
            <div style="display:flex;justify-content:space-between;font-size:0.84rem;color:var(--ink-2)"><span>Tashmë në shtëpi</span><span class="mono">${checked}</span></div>
            <div style="display:flex;justify-content:space-between;font-size:0.84rem;color:var(--ink-2)"><span>Vlerësimi ${st.short}</span><span class="mono">${fmtMoney(rawTotal, cur)}</span></div>
            ${savedAmt > 0 ? `<div style="display:flex;justify-content:space-between;font-size:0.84rem;color:var(--primary-ink)"><span>Kursyer nga shtëpia</span><span class="mono">-${fmtMoney(savedAmt, cur)}</span></div>` : ''}
            <div style="display:flex;justify-content:space-between;padding-top:10px;border-top:1px solid var(--border);font-weight:850;font-size:1.05rem"><span>Totali</span><span class="mono" style="color:var(--primary-ink)">${fmtMoney(buyTotal, cur)}</span></div>
            <div style="display:flex;flex-direction:column;gap:8px;margin-top:6px" class="no-print">
              <button data-tab="receipts" class="btn btn-primary">🧾 Hap Faturat sipas Marketit</button>
              <button data-act="shareWa" class="btn btn-wa">📲 Dërgo Listën në WhatsApp</button>
              <button data-act="csvList" class="btn btn-sec">⬇️ Shkarko CSV</button>
            </div>
          </aside>
        </div>
      `;
    }

    function renderInsights(plan, fullGroceries, cur, st) {
      const totals = { protein: 0, dairy_eggs: 0, produce: 0, grains_legumes: 0, pantry: 0 };
      let grand = 0;
      for (const it of fullGroceries) { totals[it.aisle] += it.eff; grand += it.eff; }
      const rows = Object.keys(totals).map(k => ({ k, label: AISLES[k].label, val: totals[k], pct: grand ? (totals[k] / grand) * 100 : 0 })).sort((a, b) => b.val - a.val);
      const dailyTarget = state.cfg.budget / Math.max(1, plan.days.length);
      const maxD = Math.max(dailyTarget, ...plan.days.map(d => d.cost), 1);

      return `
        <section class="ins-grid">
          <div class="card" style="padding:18px">
            <h3 style="margin:0 0 4px;font-weight:800">Shpenzimet sipas Kategorisë</h3>
            <p style="margin:0 0 14px;font-size:0.8rem;color:var(--muted)">Për ${plan.days.length} ditë në ${esc(plan.loc.city)} · ${st.name}</p>
            <div style="display:flex;flex-direction:column;gap:11px">
              ${rows.map(r => `
                <div>
                  <div style="display:flex;justify-content:space-between;font-size:0.82rem;margin-bottom:4px">
                    <span style="font-weight:700">${r.label}</span>
                    <span class="mono">${fmtMoney(r.val, cur)} (${Math.round(r.pct)}%)</span>
                  </div>
                  <div class="progress-track" style="margin:0"><div class="progress-fill" style="width:${Math.max(3, r.pct)}%;background:${AISLES[r.k].color}"></div></div>
                </div>
              `).join('')}
            </div>
          </div>

          <div class="card" style="padding:18px">
            <h3 style="margin:0 0 4px;font-weight:800">Mesatarja Ditore Ushqyese</h3>
            <p style="margin:0 0 14px;font-size:0.8rem;color:var(--muted)">Për 1 person / ditë · Përditësimi i radhës: ${getNextFirstOfMonthLabel()}</p>
            <div class="grid-2" style="gap:10px">
              <div class="info-box" style="margin:0;text-align:center"><div class="mono" style="font-size:1.35rem;font-weight:850;color:var(--primary-ink)">${plan.avgKcal}</div><div>kcal / ditë</div></div>
              <div class="info-box" style="margin:0;text-align:center"><div class="mono" style="font-size:1.35rem;font-weight:850;color:var(--cyan)">${plan.avgP}g</div><div>Proteina</div></div>
              <div class="info-box" style="margin:0;text-align:center"><div class="mono" style="font-size:1.35rem;font-weight:850;color:var(--ink)">${plan.avgC}g</div><div>Karbohidrate</div></div>
              <div class="info-box" style="margin:0;text-align:center"><div class="mono" style="font-size:1.35rem;font-weight:850;color:var(--amber)">${plan.avgF}g</div><div>Yndyrna</div></div>
            </div>
          </div>

          <div class="card" style="padding:18px;grid-column:1 / -1">
            <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:8px;margin-bottom:8px">
              <div>
                <h3 style="margin:0;font-weight:800">Ritmi Ditor i Shpenzimeve</h3>
                <div style="font-size:0.78rem;color:var(--muted)">E gjelbër = brenda objektivit ${fmtMoney(dailyTarget, cur)}/ditë</div>
              </div>
              <span class="mono" style="font-size:0.8rem;color:var(--muted)">Mesatarja: ${fmtMoney(plan.plannedTotal / Math.max(1, plan.days.length), cur)}/ditë</span>
            </div>
            <div class="daily-chart">
              ${plan.days.map(d => {
                const h = Math.max(10, Math.round((d.cost / maxD) * 100));
                const under = d.cost <= dailyTarget * 1.02;
                return `
                  <div class="bar-col">
                    <span class="mono" style="font-size:0.65rem;color:var(--muted)">${fmtMoney(d.cost, cur, true)}</span>
                    <div class="bar-stick" style="height:${h}%;background:${under ? 'var(--primary)' : 'var(--amber)'}"></div>
                    <span style="font-size:0.7rem;font-weight:700">D${d.dayNum}</span>
                  </div>
                `;
              }).join('')}
            </div>
          </div>
        </section>
      `;
    }

    function renderRecipeModal(slot, plan, hh) {
      const r = RECIPE_MAP[slot.recipeId];
      if (!r) return '';
      const st = AL_STORES[plan.bestStoreId] || AL_STORES.big_market;
      return `
        <div data-close-modal="1" class="modal-bg">
          <div class="modal-box">
            <div class="modal-head">
              <div>
                <div class="meal-tag">Dita ${slot.dayIndex + 1} · ${MEAL_NAMES[slot.type]}</div>
                <h2 style="margin:4px 0 0;font-size:1.2rem;font-weight:800">${esc(r.name)}</h2>
              </div>
              <button data-act="closeModals" style="font-size:1.5rem;line-height:1;padding:2px 6px;color:var(--muted)">×</button>
            </div>
            <div class="modal-body">
              <div style="padding:10px 12px;border-radius:13px;background:var(--primary-soft);color:var(--primary-ink);font-size:0.8rem"><strong>Shënim:</strong> ${esc(r.note)}</div>
              <div class="mono" style="font-size:0.8rem;color:var(--muted)">${r.min} min · ${r.kcal} kcal · ${r.p}g P · ${r.c}g K · ${r.f}g Y · <strong style="color:var(--ink)">${fmtMoney(slot.cost, plan.cur)} (${st.short})</strong></div>
              <div>
                <h3 style="margin:0 0 8px;font-size:0.95rem;font-weight:800">Përbërësit (${hh} ${hh === 1 ? 'person' : 'persona'})</h3>
                <div style="display:flex;flex-direction:column;gap:6px;font-size:0.84rem">
                  ${r.ing.map(([id, amt]) => {
                    const ing = INGREDIENTS[id];
                    const sc = amt * hh;
                    const c = roundCur(ingCostInCur(id, sc, plan.loc, plan.cur, st.id), plan.cur);
                    return `<div style="display:flex;justify-content:space-between;border-bottom:1px dashed var(--border);padding-bottom:5px"><span>${esc(ing.name)}</span><span class="mono" style="font-size:0.8rem">${fmtQty(sc, ing.unit, id)} · ${fmtMoney(c, plan.cur)}</span></div>`;
                  }).join('')}
                </div>
              </div>
              <div>
                <h3 style="margin:0 0 8px;font-size:0.95rem;font-weight:800">Përgatitja</h3>
                <ol style="margin:0;padding-left:18px;display:flex;flex-direction:column;gap:7px;font-size:0.87rem;color:var(--ink-2)">
                  ${r.steps.map(s => `<li>${esc(s)}</li>`).join('')}
                </ol>
              </div>
            </div>
            <div class="modal-foot">
              <button data-dislike-dish="${esc(r.name)}" style="font-size:0.8rem;font-weight:700;color:var(--danger)">Përjashto gatimin</button>
              <div style="display:flex;gap:8px">
                <button data-open-swap="${slot.dayIndex}:${slot.type}" class="btn btn-sec btn-sm">Ndërro</button>
                <button data-act="closeModals" class="btn btn-primary btn-sm">Mbyll</button>
              </div>
            </div>
          </div>
        </div>
      `;
    }

    function renderSwapModal(slot, plan, cfg) {
      const primary = plan.bestStoreId || getPrimaryStore(cfg);
      const alts = RECIPES.filter(r => r.id !== slot.recipeId && recipeEligible(r, cfg) && (r.types.includes(slot.type) || (slot.type === 'dinner' && r.types.includes('lunch')) || (slot.type === 'lunch' && r.types.includes('dinner'))))
        .map(r => {
          const cost = recipeCost(r, plan.loc, plan.cur, cfg.household, primary);
          const isLocal = r.reg === plan.loc.tradition.id || plan.loc.tradition.neighbors.includes(r.reg);
          return { r, cost, delta: roundCur(cost - slot.cost, plan.cur), isLocal };
        })
        .sort((a, b) => (b.isLocal - a.isLocal) || (a.cost - b.cost));

      return `
        <div data-close-modal="1" class="modal-bg">
          <div class="modal-box">
            <div class="modal-head">
              <div>
                <div class="meal-tag">Dita ${slot.dayIndex + 1} · ${MEAL_NAMES[slot.type]}</div>
                <h2 style="margin:4px 0 0;font-size:1.15rem;font-weight:800">Zgjidhni një vakt tjetër</h2>
              </div>
              <button data-act="closeModals" style="font-size:1.5rem;line-height:1;padding:2px 6px;color:var(--muted)">×</button>
            </div>
            <div class="modal-body" style="gap:8px">
              ${alts.slice(0, 18).map(a => `
                <button data-apply-swap="${a.r.id}" style="width:100%;padding:12px 14px;border-radius:14px;background:var(--subtle);border:1px solid var(--border);display:flex;justify-content:space-between;align-items:center;text-align:left;gap:10px">
                  <div>
                    <div style="font-weight:750;font-size:0.9rem">${esc(a.r.name)}</div>
                    <div style="font-size:0.75rem;color:var(--muted);margin-top:2px">${a.isLocal ? 'Traditë Vendase · ' : ''}${a.r.min} min · ${a.r.kcal} kcal · ${a.r.p}g prot.</div>
                  </div>
                  <div style="text-align:right;flex-shrink:0">
                    <div class="mono" style="font-weight:800;font-size:0.84rem">${fmtMoney(a.cost, plan.cur)}</div>
                    <div class="mono" style="font-size:0.72rem;color:${a.delta <= 0 ? 'var(--primary-ink)' : 'var(--amber)'}">${a.delta <= 0 ? 'Kursen ' : '+'}${fmtMoney(Math.abs(a.delta), plan.cur)}</div>
                  </div>
                </button>
              `).join('')}
            </div>
          </div>
        </div>
      `;
    }

    function render() {
      persist();
      const loc = resolveLocation(state.cfg.location, state.cfg.cityId);
      const cur = getDisplayCurrency(loc, state.cfg.currency);
      let html = '';

      if (state.step <= 4) {
        html += renderWizardTop();
        if (state.step === 1) html += renderStep1(loc, cur);
        else if (state.step === 2) html += renderStep2(loc, cur);
        else if (state.step === 3) html += renderStep3(cur);
        else if (state.step === 4) html += renderStep4();
      } else {
        if (!state.plan) state.plan = generatePlan(state.cfg, state.seed, null, null, state.pantry, state.overrides);
        html += renderStep5();
      }

      if (state.recipeModal && state.plan) html += renderRecipeModal(state.recipeModal, state.plan, state.cfg.household);
      if (state.swapModal && state.plan) html += renderSwapModal(state.swapModal, state.plan, state.cfg);
      if (state.toast) html += `<div class="toast">${esc(state.toast)}</div>`;

      document.getElementById('app').innerHTML = html;
      bindEvents(loc, cur);
    }

    function recompute(freshSeed, regenWeek) {
      if (freshSeed) state.seed = Date.now() + Math.floor(Math.random() * 9999);
      state.plan = generatePlan(state.cfg, state.seed, state.plan?.days, regenWeek, state.pantry, state.overrides);
      if (state.weekIdx >= state.plan.totalWeeks) state.weekIdx = Math.max(0, state.plan.totalWeeks - 1);
      render();
    }

    function repriceExistingDays() {
      if (!state.plan || !state.plan.days.length) return;
      const loc = resolveLocation(state.cfg.location, state.cfg.cityId);
      const cur = getDisplayCurrency(loc, state.cfg.currency);
      const primary = getPrimaryStore(state.cfg);
      const updatedDays = state.plan.days.map(d => {
        const meals = {};
        for (const [k, slot] of Object.entries(d.meals)) {
          if (!slot) { meals[k] = null; continue; }
          const r = RECIPE_MAP[slot.recipeId];
          meals[k] = { ...slot, cost: r ? recipeCost(r, loc, cur, state.cfg.household, primary) : slot.cost };
        }
        return makeDay(d.dayIndex, meals, cur);
      });
      state.plan = finalizeMetrics(state.cfg, loc, cur, updatedDays, state.plan.eligibleCount, state.pantry, state.overrides);
    }

    function bindEvents(loc, cur) {
      const $ = id => document.getElementById(id);

      document.querySelectorAll('[data-goto-step]').forEach(b => b.addEventListener('click', () => {
        state.step = Number(b.dataset.gotoStep);
        window.scrollTo({ top: 0, behavior: 'smooth' });
        render();
      }));
      document.querySelectorAll('[data-next-step]').forEach(b => b.addEventListener('click', () => {
        if (state.step === 1 && (!state.cfg.budget || state.cfg.budget <= 0)) { flash('Shkruani një buxhet më të madh se 0'); return; }
        state.step = Number(b.dataset.nextStep);
        window.scrollTo({ top: 0, behavior: 'smooth' });
        render();
      }));

      $('inp-budget')?.addEventListener('input', e => {
        const v = parseFloat(e.target.value);
        state.cfg.budget = Number.isFinite(v) && v >= 0 ? v : 0;
        const f = $('footer-budget');
        if (f) f.textContent = fmtMoney(state.cfg.budget, cur);
      });
      $('inp-budget')?.addEventListener('change', () => render());
      $('sel-cur')?.addEventListener('change', e => {
        const oldCur = cur;
        state.cfg.currency = e.target.value;
        const newCur = getDisplayCurrency(loc, state.cfg.currency);
        state.cfg.budget = roundFriendly((state.cfg.budget / oldCur.rate) * newCur.rate, newCur);
        render();
      });
      document.querySelectorAll('[data-set-budget]').forEach(b => b.addEventListener('click', () => { state.cfg.budget = Number(b.dataset.setBudget); render(); }));

      const inpLoc = $('inp-loc');
      if (inpLoc) {
        inpLoc.addEventListener('input', e => {
          state.cfg.location = e.target.value; state.cfg.cityId = null; render();
          const el = $('inp-loc'); if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); }
        });
      }
      document.querySelectorAll('[data-pick-city]').forEach(b => b.addEventListener('click', () => {
        const c = CITIES.find(x => x.id === b.dataset.pickCity);
        if (!c) return;
        const co = COUNTRY_MAP[c.cc];
        const prevCur = cur;
        state.cfg.cityId = c.id;
        state.cfg.location = `${c.name}, ${co.name}`;
        if (state.cfg.currency === 'LOCAL') {
          const nextLoc = resolveLocation(state.cfg.location, c.id);
          if (nextLoc.cur.code !== prevCur.code) state.cfg.budget = roundFriendly((state.cfg.budget / prevCur.rate) * nextLoc.cur.rate, nextLoc.cur);
        }
        render();
      }));

      // Multi-select supermarket toggles (Step 2 & Step 5!)
      document.querySelectorAll('[data-toggle-store]').forEach(b => b.addEventListener('click', () => {
        const id = b.dataset.toggleStore;
        const curStores = getActiveStores(state.cfg);
        if (curStores.includes(id)) {
          if (curStores.length === 1) { flash('Duhet të paktën 1 supermarket i zgjedhur'); return; }
          state.cfg.stores = curStores.filter(s => s !== id);
        } else {
          state.cfg.stores = [...curStores, id];
        }
        if (state.step === 5) {
          repriceExistingDays();
          flash(`${state.cfg.stores.length} ${state.cfg.stores.length === 1 ? 'market aktiv' : 'markete aktive'} · Faturat u përditësuan`);
        } else {
          render();
        }
      }));

      document.querySelectorAll('[data-rmode]').forEach(b => b.addEventListener('click', () => {
        state.receiptMode = b.dataset.rmode;
        render();
      }));

      // Per-store Receipt WhatsApp & Copy actions
      document.querySelectorAll('[data-wa-receipt], [data-copy-receipt]').forEach(b => b.addEventListener('click', () => {
        const isWa = Boolean(b.dataset.waReceipt);
        const [stId, mode] = (b.dataset.waReceipt || b.dataset.copyReceipt).split(':');
        const activeStores = getActiveStores(state.cfg);
        const effScope = state.plan.days.length <= 7 ? 'all' : state.groceryScope;
        const weekArg = effScope === 'week' ? state.weekIdx : null;
        const scopeLbl = effScope === 'week' ? `Java ${state.weekIdx + 1}` : `${state.plan.days.length} ditë`;
        const recs = mode === 'split'
          ? buildSplitStoreReceipts(state.plan.days, state.plan.loc, state.plan.cur, state.cfg.household, weekArg, state.pantry, state.overrides, activeStores, state.cfg.consolidate).receipts
          : buildFullStoreReceipts(state.plan.days, state.plan.loc, state.plan.cur, state.cfg.household, weekArg, state.pantry, state.overrides, activeStores, state.cfg.consolidate);
        const rec = recs.find(r => r.storeId === stId);
        if (!rec) return;
        const text = buildReceiptShareText(rec, state.plan, scopeLbl);
        if (isWa) window.open(`https://wa.me/?text=${encodeURIComponent(text)}`, '_blank', 'noopener');
        else navigator.clipboard?.writeText(text).then(() => flash(`U kopjua fatura e ${rec.store.short}!`)).catch(() => flash('Kopjimi nuk mbështetet'));
      }));

      document.querySelectorAll('[data-set-days]').forEach(b => b.addEventListener('click', () => { state.cfg.days = Number(b.dataset.setDays); render(); }));
      $('rng-days')?.addEventListener('input', e => { state.cfg.days = Number(e.target.value); render(); });
      document.querySelectorAll('[data-hh]').forEach(b => b.addEventListener('click', () => { state.cfg.household = Math.min(8, Math.max(1, state.cfg.household + Number(b.dataset.hh))); render(); }));
      $('chk-snacks')?.addEventListener('change', e => { state.cfg.snacks = e.target.checked; render(); });

      document.querySelectorAll('[data-diet]').forEach(b => b.addEventListener('click', () => { state.cfg.diet = b.dataset.diet; render(); }));
      document.querySelectorAll('[data-alg]').forEach(b => b.addEventListener('click', () => {
        const id = b.dataset.alg;
        state.cfg.allergies = state.cfg.allergies.includes(id) ? state.cfg.allergies.filter(a => a !== id) : [...state.cfg.allergies, id];
        render();
      }));
      const inpDis = $('inp-dislike');
      if (inpDis) {
        inpDis.addEventListener('keydown', e => {
          if (e.key === 'Enter') {
            e.preventDefault();
            const val = inpDis.value.trim();
            if (val && !state.cfg.dislikes.some(d => norm(d) === norm(val))) { state.cfg.dislikes.push(val); render(); }
          }
        });
      }
      document.querySelectorAll('[data-rm-dislike]').forEach(b => b.addEventListener('click', () => { state.cfg.dislikes = state.cfg.dislikes.filter(d => d !== b.dataset.rmDislike); render(); }));
      document.querySelectorAll('[data-quick-dislike]').forEach(b => b.addEventListener('click', () => { state.cfg.dislikes.push(b.dataset.quickDislike); render(); }));
      document.querySelectorAll('[data-mode]').forEach(b => b.addEventListener('click', () => { state.cfg.mode = b.dataset.mode; render(); }));

      document.querySelectorAll('[data-tab]').forEach(b => b.addEventListener('click', () => { state.tab = b.dataset.tab; window.scrollTo({ top: 0, behavior: 'smooth' }); render(); }));
      document.querySelectorAll('[data-week]').forEach(b => b.addEventListener('click', () => { state.weekIdx = Number(b.dataset.week); render(); }));
      document.querySelectorAll('[data-gscope]').forEach(b => b.addEventListener('click', () => { state.groceryScope = b.dataset.gscope; render(); }));
      document.querySelectorAll('[data-lock]').forEach(b => b.addEventListener('click', () => {
        const [di, t] = b.dataset.lock.split(':');
        const m = state.plan.days[Number(di)].meals[t];
        if (m) m.locked = !m.locked;
        render();
      }));
      document.querySelectorAll('[data-recipe]').forEach(b => b.addEventListener('click', () => {
        const [di, t] = b.dataset.recipe.split(':');
        state.recipeModal = state.plan.days[Number(di)].meals[t];
        render();
      }));
      document.querySelectorAll('[data-swap]').forEach(b => b.addEventListener('click', () => {
        const [di, t] = b.dataset.swap.split(':');
        state.swapModal = state.plan.days[Number(di)].meals[t];
        render();
      }));
      document.querySelectorAll('[data-open-swap]').forEach(b => b.addEventListener('click', () => {
        const [di, t] = b.dataset.openSwap.split(':');
        state.recipeModal = null; state.swapModal = state.plan.days[Number(di)].meals[t]; render();
      }));
      document.querySelectorAll('[data-apply-swap]').forEach(b => b.addEventListener('click', () => {
        const slot = state.swapModal, r = RECIPE_MAP[b.dataset.applySwap];
        if (slot && r) {
          const day = state.plan.days[slot.dayIndex];
          day.meals[slot.type] = { ...slot, recipeId: r.id, cost: recipeCost(r, state.plan.loc, state.plan.cur, state.cfg.household, state.plan.bestStoreId) };
          state.plan.days[slot.dayIndex] = makeDay(slot.dayIndex, day.meals, state.plan.cur);
          state.plan = finalizeMetrics(state.cfg, state.plan.loc, state.plan.cur, state.plan.days, state.plan.eligibleCount, state.pantry, state.overrides);
          state.swapModal = null;
          flash(`U ndërrua me: ${r.name}`);
        }
      }));
      document.querySelectorAll('[data-dislike-dish]').forEach(b => b.addEventListener('click', () => {
        state.cfg.dislikes.push(b.dataset.dislikeDish); state.recipeModal = null; recompute(false, null); flash(`U përjashtua "${b.dataset.dislikeDish}"`);
      }));
      document.querySelectorAll('[data-pantry]').forEach(cb => cb.addEventListener('change', () => {
        const id = cb.dataset.pantry;
        if (cb.checked) state.pantry.add(id); else state.pantry.delete(id);
        state.plan = finalizeMetrics(state.cfg, state.plan.loc, state.plan.cur, state.plan.days, state.plan.eligibleCount, state.pantry, state.overrides);
        render();
      }));
      document.querySelectorAll('[data-edit-price]').forEach(b => b.addEventListener('click', () => { state.editingIng = b.dataset.editPrice; render(); $('inp-price-edit')?.focus(); }));
      document.querySelectorAll('[data-save-price]').forEach(b => b.addEventListener('click', () => {
        const v = parseFloat($('inp-price-edit')?.value);
        if (Number.isFinite(v) && v >= 0) state.overrides[b.dataset.savePrice] = v;
        state.editingIng = null;
        state.plan = finalizeMetrics(state.cfg, state.plan.loc, state.plan.cur, state.plan.days, state.plan.eligibleCount, state.pantry, state.overrides);
        render();
      }));
      document.querySelectorAll('[data-close-modal]').forEach(el => el.addEventListener('click', e => {
        if (e.target === el) { state.recipeModal = null; state.swapModal = null; render(); }
      }));

      document.querySelectorAll('[data-act]').forEach(b => b.addEventListener('click', () => {
        const act = b.dataset.act;
        if (act === 'toggleTheme') { state.theme = state.theme === 'dark' ? 'light' : 'dark'; applyTheme(); render(); }
        else if (act === 'selectAllStores') {
          state.cfg.stores = [...AL_STORE_ORDER];
          if (state.step === 5) { repriceExistingDays(); flash('U zgjodhën të gjitha 4 marketet!'); }
          else render();
        }
        else if (act === 'toggleConsolidate') {
          state.cfg.consolidate = !state.cfg.consolidate;
          state.plan = finalizeMetrics(state.cfg, state.plan.loc, state.plan.cur, state.plan.days, state.plan.eligibleCount, state.pantry, state.overrides);
          flash(state.cfg.consolidate ? 'Produktet e njëjta u përmblodhën bashkë (kg)' : 'Produktet u ndanë sipas prerjes');
        }
        else if (act === 'addDislike') {
          const val = $('inp-dislike')?.value.trim();
          if (val && !state.cfg.dislikes.some(d => norm(d) === norm(val))) { state.cfg.dislikes.push(val); render(); }
        }
        else if (act === 'finishWizard') {
          state.step = 5; state.weekIdx = 0; state.tab = 'receipts'; state.groceryScope = 'all';
          state.plan = generatePlan(state.cfg, state.seed, null, null, state.pantry, state.overrides);
          window.scrollTo({ top: 0, behavior: 'smooth' });
          const nSt = getActiveStores(state.cfg).length;
          flash(`Gati! ${nSt} ${nSt === 1 ? 'faturë marketi' : 'fatura marketesh'} për ${state.cfg.days} ditë`);
        }
        else if (act === 'regen') { recompute(true, null); flash(`U gjenerua plan i ri (${state.cfg.days} ditë)`); }
        else if (act === 'regenWeek') { recompute(true, state.weekIdx); flash(`U përzie Java ${state.weekIdx + 1}`); }
        else if (act === 'resetGroceries') { state.pantry = new Set(); state.overrides = {}; state.plan = finalizeMetrics(state.cfg, state.plan.loc, state.plan.cur, state.plan.days, state.plan.eligibleCount, state.pantry, state.overrides); render(); }
        else if (act === 'closeModals') { state.recipeModal = null; state.swapModal = null; render(); }
        else if (act === 'shareWa' || act === 'copyList' || act === 'csvList') {
          const effScope = state.plan.days.length <= 7 ? 'all' : state.groceryScope;
          const groceries = buildGroceries(state.plan.days, state.plan.loc, state.plan.cur, state.cfg.household, effScope === 'week' ? state.weekIdx : null, state.pantry, state.overrides, state.plan.bestStoreId, state.cfg.consolidate);
          const scopeLbl = effScope === 'week' ? `Java ${state.weekIdx + 1}` : `${state.plan.days.length} ditë`;
          if (act === 'shareWa') {
            const text = buildShareText(state.plan, groceries, scopeLbl);
            window.open(`https://wa.me/?text=${encodeURIComponent(text)}`, '_blank', 'noopener');
          } else if (act === 'copyList') {
            const text = buildShareText(state.plan, groceries, scopeLbl);
            navigator.clipboard?.writeText(text).then(() => flash('U kopjua lista!')).catch(() => flash('Kopjimi nuk mbështetet'));
          } else {
            const rows = [['Kategoria', 'Artikulli', 'Sasia Totale', 'Vakte', 'Çmimi', 'Monedha', 'Në shtëpi'], ...groceries.map(i => [AISLES[i.aisle].label, i.name, i.qty, i.mealCount, i.eff.toFixed(state.plan.cur.dec), state.plan.cur.code, i.inPantry ? 'Po' : 'Jo'])];
            const csv = rows.map(r => r.map(x => `"${String(x).replace(/"/g, '""')}"`).join(',')).join('\n');
            const blob = new Blob([csv], { type: 'text/csv;charset=utf-8;' });
            const url = URL.createObjectURL(blob);
            const a = document.createElement('a'); a.href = url; a.download = `terroir-fatura-${state.cfg.days}d.csv`; a.click();
            URL.revokeObjectURL(url);
            flash('U shkarkua CSV');
          }
        }
      }));
    }

    render();
    syncLivePrices();
  })();
  </script>
</body>
</html>
"""

def assemble(include_manifest=True):
    manifest = '<link rel="manifest" href="manifest.webmanifest" />' if include_manifest else ''
    return (
        TEMPLATE
        .replace("__MANIFEST_LINK__", manifest)
        .replace("__PRICES_JSON__", PRICES_JSON_STR)
        .replace("__TRADITIONS_BLOCK__", trad_block)
        .replace("__COUNTRIES_BLOCK__", countries_block)
        .replace("__INGREDIENTS_BLOCK__", ing_block)
        .replace("__RECIPES_BLOCK__", recipes_block)
    )

import os

ROOT = os.path.dirname(os.path.abspath(__file__))
web_html = assemble(True)
with open(os.path.join(ROOT, "index.html"), "w", encoding="utf-8") as f:
    f.write(web_html)

art_dir = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/34ecb9e2-bea2-4bd6-b0f0-5398e99177ad"
if os.path.isdir(art_dir):
    art_html = assemble(False)
    with open(os.path.join(art_dir, "terroir-meal-planner.html"), "w", encoding="utf-8") as f:
        f.write(art_html)

print(f"Built Terroir 2.1 cleanly! Size: {len(web_html)//1024} KB (prices version: {PRICES['version']})")
