#!/usr/bin/env python3
"""
Terroir 3.0 Reusable Builder (used now & automatically on the 1st of every month):
- Reads live calibrated prices & official store brand catalogs from prices.json
  (bigmarket.al, shop.spar.al, conadalbania.al, Pazari Lokal)
- Reads verified 93 ingredients (with shelf-life days & pack rounding) and 88 recipes (ALL <= 45 min!)
  from data/catalog.json
- Features:
  * Multi-selection in EVERY category (Markete, Kuzhina, Dieta/Preferenca incl. Hallall & Jo Pikante, Alergji, Mospëlqime)
  * Rich Italian cuisine (Pasta & Pizza <= 45 min) + exact cuisine mixes:
      - Tradicionale (100% Shqiptare)
      - Mesdhetare (30% Shqiptare + 50% Italiane + 20% Greke)
      - Mix (70% Mesdhetare + 30% Globale)
  * Daily energy guaranteed > 2,000 kcal/person/day
  * Ceiling rounding to nearest whole kg/L (e.g. 2.1 kg -> 3 kg) on all receipts
  * Shelf-life / expiration calculator (e.g. bananas expire ~4 days -> split shopping trips for 14-30d plans!)
  * Itemized Digital Receipts per selected supermarket (Full, Smart Split, & By Freshness/Expiration)
  * Export receipts directly to Notes (.txt / native Share Sheet), WhatsApp, or Copy
  * Automatic 1st-of-month live price updates (/api/prices + GitHub Actions cron)
"""

import json
import os

ROOT_DIR = os.path.dirname(os.path.abspath(__file__))

with open(os.path.join(ROOT_DIR, "prices.json"), "r", encoding="utf-8") as f:
    PRICES = json.load(f)

with open(os.path.join(ROOT_DIR, "data", "catalog.json"), "r", encoding="utf-8") as f:
    CATALOG = json.load(f)

PRICES_JSON_STR = json.dumps(PRICES, ensure_ascii=False, separators=(",", ":"))
TRADITIONS_JSON_STR = json.dumps(CATALOG["TRADITIONS"], ensure_ascii=False, separators=(",", ":"))
COUNTRIES_JSON_STR = json.dumps(CATALOG["COUNTRIES"], ensure_ascii=False, separators=(",", ":"))
INGREDIENTS_JSON_STR = json.dumps(CATALOG["INGREDIENTS"], ensure_ascii=False, separators=(",", ":"))
RECIPES_JSON_STR = json.dumps(CATALOG["RECIPES"], ensure_ascii=False, separators=(",", ":"))

TEMPLATE = r"""<!DOCTYPE html>
<html lang="sq" data-theme="dark">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover" />
  <title>Terroir — Planifikuesi i Vakteve &amp; Faturat e Marketeve (Shqipëri)</title>
  <meta name="description" content="Zgjidh marketet (Big Market, SPAR, Conad, Pazari), kuzhinën (Tradicionale, Mesdhetare 30/50/20, Mix 70/30), filtra multi-select (Hallall, Jo pikante), vakte <=45 min mbi 2000 kcal, fatura të rrumbullakosura në kg/L dhe kalendar skadence!" />
  <meta name="theme-color" content="#080C12" />
  <meta name="apple-mobile-web-app-capable" content="yes" />
  <meta name="apple-mobile-web-app-status-bar-style" content="black-translucent" />
  <meta name="apple-mobile-web-app-title" content="Terroir" />
  <meta property="og:type" content="website" />
  <meta property="og:url" content="https://terroir-plani-ushqimor.vercel.app/" />
  <meta property="og:title" content="Terroir — Fatura për çdo Supermarket, Kuzhinë Italiane &amp; Shqiptare (≤45 min)" />
  <meta property="og:description" content="Big Market, SPAR, Conad &amp; Pazari me produkte reale, fatura në kg/L, llogaritje skadence, >2000 kcal/ditë dhe përditësim automatik çdo datë 1!" />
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
      display: inline-flex; align-items: center; justify-content: center; gap: 5px;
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
    .btn-notes { background: var(--amber-soft); color: var(--amber); border: 1px solid color-mix(in srgb, var(--amber) 36%, transparent); height: 42px; padding: 0 12px; font-size: 0.82rem; }
    .btn-wa { background: linear-gradient(135deg, #22C55E 0%, #16A34A 100%); color: #FFFFFF; height: 42px; padding: 0 14px; font-size: 0.84rem; }
    .btn-sm { height: 34px; padding: 0 10px; font-size: 0.75rem; border-radius: 10px; }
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

    /* Multi-select Store & Cuisine Cards */
    .store-grid { display: grid; grid-template-columns: repeat(2, 1fr); gap: 8px; }
    .cuisine-stack { display: flex; flex-direction: column; gap: 8px; }
    .store-card {
      padding: 11px 12px; border-radius: 15px; border: 1px solid var(--border);
      background: var(--subtle); text-align: left; transition: all 150ms;
      display: flex; flex-direction: column; gap: 3px; width: 100%;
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
    .chip.amber { background: var(--amber-soft); border-color: var(--amber); color: var(--amber); }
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
      display: flex; justify-content: space-between; align-items: flex-start; gap: 8px;
      padding: 8px 0; border-bottom: 1px dashed var(--border); font-size: 0.82rem;
    }
    .receipt-line:last-child { border-bottom: none; }
    .receipt-foot {
      padding: 13px 16px; background: var(--subtle);
      border-top: 1px dashed var(--border-strong);
      display: flex; flex-direction: column; gap: 10px;
    }
    .receipt-total-row { display: flex; justify-content: space-between; align-items: baseline; font-weight: 850; font-size: 1.04rem; }
    .receipt-actions-3 { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 6px; }
    .store-web-link {
      display: inline-flex; align-items: center; gap: 4px;
      font-size: 0.67rem; font-weight: 700; color: var(--cyan); text-decoration: none;
      padding: 2px 7px; border-radius: 99px; background: var(--cyan-soft);
    }

    /* Freshness & Brand pills */
    .brand-tag {
      display: inline-block; font-size: 0.67rem; font-weight: 650;
      color: var(--cyan); margin-top: 1px;
    }
    .shelf-pill {
      display: inline-flex; align-items: center; gap: 4px;
      margin-top: 3px; padding: 2px 7px; border-radius: 7px;
      font-size: 0.67rem; font-weight: 700;
      background: var(--amber-soft); color: var(--amber);
    }
    .shelf-pill.urgent { background: var(--danger-soft); color: var(--danger); }

    .desktop-tabs { display: none; gap: 5px; background: var(--subtle); padding: 4px; border-radius: 14px; border: 1px solid var(--border); }
    @media (min-width: 640px) { .desktop-tabs { display: inline-flex; } }
    .d-tab { padding: 8px 14px; border-radius: 10px; font-size: 0.83rem; font-weight: 750; color: var(--muted); }
    .d-tab.active { background: var(--surface-solid); color: var(--ink); box-shadow: var(--shadow-sm); }

    .mobile-nav {
      position: fixed; left: 0; right: 0; bottom: 0; z-index: 35;
      background: color-mix(in srgb, var(--surface-solid) 95%, transparent);
      backdrop-filter: blur(18px); -webkit-backdrop-filter: blur(18px);
      border-top: 1px solid var(--border);
      display: grid; grid-template-columns: repeat(5, 1fr);
      padding: 6px 4px calc(6px + var(--safe-bottom));
    }
    @media (min-width: 640px) { .mobile-nav { display: none; } }
    .m-nav-btn { display: flex; flex-direction: column; align-items: center; gap: 2px; padding: 6px 2px; border-radius: 12px; font-size: 0.63rem; font-weight: 750; color: var(--muted); white-space: nowrap; }
    .m-nav-btn.active { color: var(--primary-ink); background: var(--primary-soft); }
    .m-nav-ico { font-size: 1.08rem; line-height: 1; }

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

    .nowrap { white-space: nowrap; }
    .cmp-price { font-family: var(--font-mono); font-variant-numeric: tabular-nums; font-size: 0.86rem; font-weight: 850; white-space: nowrap; }
    .btn-optimize {
      width: 100%; margin-top: 10px; height: 40px; padding: 0 14px; font-size: 0.82rem; font-weight: 800;
      border-radius: 12px; background: linear-gradient(135deg, #10B981 0%, #0EA5E9 100%);
      color: #03150E; display: inline-flex; align-items: center; justify-content: center; gap: 6px;
      box-shadow: 0 6px 18px rgba(16, 185, 129, 0.28);
    }
    [data-theme="light"] .btn-optimize { color: #FFFFFF; }
    .week-nav-row {
      display: flex; align-items: center; gap: 8px; flex-wrap: nowrap; overflow-x: auto; scrollbar-width: none;
      padding: 8px 10px; border-radius: 14px; background: var(--surface); border: 1px solid var(--border);
    }
    .week-nav-row::-webkit-scrollbar { display: none; }
    .week-nav-row .chip { white-space: nowrap; flex-shrink: 0; }

    /* Pamja "Sot" te Orari */
    .today-card {
      background: linear-gradient(155deg, color-mix(in srgb, var(--primary) 13%, var(--surface-solid)) 0%, var(--surface) 60%);
      border: 1px solid color-mix(in srgb, var(--primary) 38%, var(--border));
      border-radius: 22px; padding: 16px; box-shadow: var(--shadow-sm);
      display: flex; flex-direction: column; gap: 12px;
    }
    .today-meal {
      background: var(--surface-solid); border: 1px solid var(--border); border-radius: 15px;
      padding: 12px 13px; display: flex; flex-direction: column; gap: 7px; transition: all 160ms;
    }
    .today-meal.cooked {
      opacity: 0.68; border-color: color-mix(in srgb, var(--primary) 45%, transparent);
      background: color-mix(in srgb, var(--primary-soft) 55%, var(--surface-solid));
    }
    .today-meal.cooked .meal-name { text-decoration: line-through; color: var(--muted); }
    .cooked-btn {
      height: 32px; padding: 0 11px; border-radius: 10px; font-size: 0.74rem; font-weight: 800;
      border: 1px solid var(--border-strong); background: var(--subtle); color: var(--ink-2);
      display: inline-flex; align-items: center; gap: 5px; white-space: nowrap;
    }
    .cooked-btn.done { background: var(--primary); border-color: var(--primary); color: #04150E; }
    [data-theme="light"] .cooked-btn.done { color: #FFFFFF; }
    .heart-btn {
      width: 32px; height: 32px; border-radius: 10px; display: grid; place-items: center;
      border: 1px solid var(--border); background: var(--subtle); font-size: 0.9rem; flex-shrink: 0;
    }
    .heart-btn.on { background: var(--danger-soft); border-color: var(--danger); }
    .star-row { display: inline-flex; align-items: center; gap: 3px; }
    .star-btn { font-size: 1.05rem; padding: 2px; line-height: 1; opacity: 0.35; transition: transform 120ms; }
    .star-btn.on { opacity: 1; }
    .star-btn:active { transform: scale(1.2); }

    /* YouCook Frigoriferi ("Çfarë ke në Frigorifer?") */
    .fridge-hero {
      background: linear-gradient(150deg, color-mix(in srgb, var(--cyan) 14%, var(--surface-solid)) 0%, var(--surface) 65%);
      border: 1px solid color-mix(in srgb, var(--cyan) 34%, var(--border));
      border-radius: 22px; padding: 16px; display: flex; flex-direction: column; gap: 12px;
    }
    .fridge-grid { display: flex; flex-wrap: wrap; gap: 7px; }
    .fridge-pill {
      padding: 6px 11px; border-radius: 999px; font-size: 0.77rem; font-weight: 700;
      border: 1px solid var(--border); background: var(--surface-solid); color: var(--ink-2);
      display: inline-flex; align-items: center; gap: 5px; transition: all 140ms;
    }
    .fridge-pill.picked { background: var(--primary); border-color: var(--primary); color: #04150E; box-shadow: 0 4px 12px rgba(16, 185, 129, 0.25); }
    [data-theme="light"] .fridge-pill.picked { color: #FFFFFF; }
    .mic-btn {
      height: 44px; padding: 0 13px; border-radius: 13px; font-weight: 800; font-size: 0.8rem;
      background: var(--cyan-soft); border: 1px solid var(--cyan); color: var(--cyan);
      display: inline-flex; align-items: center; gap: 6px; white-space: nowrap; flex-shrink: 0;
    }
    .mic-btn.listening { background: var(--danger); border-color: var(--danger); color: #FFFFFF; animation: pulseLive 1.2s infinite; }
    .match-grid { display: grid; grid-template-columns: 1fr; gap: 12px; }
    @media (min-width: 720px) { .match-grid { grid-template-columns: repeat(2, 1fr); } }
    .match-card {
      background: var(--surface); border: 1px solid var(--border); border-radius: 20px; padding: 15px;
      display: flex; flex-direction: column; gap: 9px; box-shadow: var(--shadow-sm);
    }
    .match-pct {
      font-family: var(--font-mono); font-size: 0.72rem; font-weight: 850;
      padding: 3px 9px; border-radius: 99px; white-space: nowrap;
    }
    .match-pct.ready { background: var(--primary); color: #04150E; }
    [data-theme="light"] .match-pct.ready { color: #FFFFFF; }
    .match-pct.near { background: var(--amber-soft); color: var(--amber); border: 1px solid color-mix(in srgb, var(--amber) 35%, transparent); }

    /* YouCook Full-Screen Cook Mode (Hapi pas Hapi + Timer Live) */
    .cook-overlay {
      position: fixed; inset: 0; z-index: 95; background: var(--bg); background-image: var(--bg-glow);
      display: flex; flex-direction: column; overflow: hidden;
      animation: fadeStep 200ms ease-out;
    }
    .cook-top {
      padding: 12px 16px; border-bottom: 1px solid var(--border);
      background: color-mix(in srgb, var(--surface-solid) 92%, transparent);
      backdrop-filter: blur(18px);
      display: flex; flex-direction: column; gap: 8px;
    }
    .cook-body {
      flex: 1; overflow-y: auto; padding: 18px 16px 24px;
      max-width: 660px; width: 100%; margin: 0 auto;
      display: flex; flex-direction: column; gap: 14px;
    }
    .cook-step-card {
      background: var(--surface); border: 1px solid color-mix(in srgb, var(--primary) 35%, var(--border));
      border-radius: 24px; padding: 22px 18px; box-shadow: var(--shadow-sm);
      display: flex; flex-direction: column; gap: 14px;
    }
    .cook-step-text { font-size: clamp(1.08rem, 4vw, 1.32rem); font-weight: 700; line-height: 1.48; color: var(--ink); }
    .cook-timer-bar {
      display: flex; flex-wrap: wrap; align-items: center; justify-content: space-between; gap: 10px;
      padding: 12px 14px; border-radius: 16px;
      background: var(--subtle); border: 1px solid var(--border-strong);
    }
    .cook-timer-bar.running { background: var(--primary-soft); border-color: var(--primary); }
    .cook-timer-bar.done { background: var(--amber-soft); border-color: var(--amber); }
    .cook-clock { font-family: var(--font-mono); font-size: 1.45rem; font-weight: 900; color: var(--primary-ink); }
    .cook-foot {
      padding: 12px 16px calc(12px + var(--safe-bottom));
      border-top: 1px solid var(--border); background: var(--surface-solid);
      display: flex; justify-content: center;
    }
    .cook-foot-inner { max-width: 660px; width: 100%; display: flex; justify-content: space-between; align-items: center; gap: 10px; }

    /* YouCook "Pyet Shefin" (Chef Q&A & Ingredient Swap) */
    .chef-box {
      background: var(--subtle); border: 1px solid color-mix(in srgb, var(--cyan) 30%, var(--border));
      border-radius: 16px; padding: 12px 13px; display: flex; flex-direction: column; gap: 9px;
    }
    .chef-bubble {
      background: var(--surface-solid); border: 1px solid var(--border); border-radius: 13px;
      padding: 9px 12px; font-size: 0.81rem; line-height: 1.45; color: var(--ink-2);
    }
    .chef-bubble strong { color: var(--primary-ink); }

    /* Qilari im (E kam në shtëpi) */
    .pantry-card {
      background: var(--surface); border: 1px solid color-mix(in srgb, var(--primary) 26%, var(--border));
      border-radius: 18px; padding: 13px 15px; display: flex; flex-direction: column; gap: 9px;
    }

    .ins-grid { display: grid; grid-template-columns: 1fr; gap: 14px; }
    @media (min-width: 768px) { .ins-grid { grid-template-columns: repeat(2, 1fr); } }
    .ins-grid > .card { min-width: 0; overflow: hidden; }
    .step-pills .chip { white-space: nowrap; flex-shrink: 0; }
    .daily-chart { display: flex; align-items: flex-end; gap: 8px; padding: 8px 2px 4px; overflow-x: auto; max-width: 100%; }
    .bar-col { flex: 0 0 38px; display: flex; flex-direction: column; align-items: center; gap: 4px; }
    .bar-val { font-family: var(--font-mono); font-size: 0.64rem; color: var(--muted); white-space: nowrap; line-height: 1.1; }
    .bar-track { width: 100%; height: 112px; display: flex; align-items: flex-end; justify-content: center; }
    .bar-stick { width: 24px; border-radius: 7px 7px 2px 2px; min-height: 6px; transition: height 220ms ease; }

    .modal-bg { position: fixed; inset: 0; z-index: 80; background: rgba(3, 7, 15, 0.72); backdrop-filter: blur(8px); display: flex; align-items: flex-end; justify-content: center; }
    @media (min-width: 640px) { .modal-bg { align-items: center; padding: 18px; } }
    .modal-box { width: 100%; max-width: 580px; max-height: 88dvh; background: var(--surface-solid); border: 1px solid var(--border-strong); border-radius: 26px 26px 0 0; box-shadow: var(--shadow-lg); display: flex; flex-direction: column; overflow: hidden; }
    @media (min-width: 640px) { .modal-box { border-radius: 22px; } }
    .modal-head { padding: 16px 18px; border-bottom: 1px solid var(--border); display: flex; justify-content: space-between; align-items: flex-start; gap: 10px; }
    .modal-body { padding: 16px 18px; overflow-y: auto; display: flex; flex-direction: column; gap: 14px; }
    .modal-foot { padding: 12px 18px calc(12px + var(--safe-bottom)); border-top: 1px solid var(--border); background: var(--subtle); display: flex; flex-wrap: wrap; justify-content: space-between; gap: 8px; }

    .toast { position: fixed; bottom: calc(78px + var(--safe-bottom)); left: 50%; transform: translateX(-50%); z-index: 100; background: var(--ink); color: var(--bg); padding: 10px 18px; border-radius: 99px; font-size: 0.8rem; font-weight: 750; box-shadow: var(--shadow-lg); white-space: nowrap; }
    @media (min-width: 640px) { .toast { bottom: 24px; } }
    @media print {
      .no-print { display: none !important; }
      body.printing-recipe .top-bar, body.printing-recipe .plan-main, body.printing-recipe .mobile-nav { display: none !important; }
      body.printing-recipe .modal-bg { position: static; background: #fff; padding: 0; }
      body.printing-recipe .modal-box { max-height: none; box-shadow: none; border: none; color: #000; background: #fff; }
    }
  </style>
</head>
<body>
  <div id="app" class="app-wrap"></div>

  <script>
  (function () {
    'use strict';

    const STORAGE_KEY = 'terroir_newtech_v30';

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

    // Embedded fallback (përditësohet automatikisht nga /api/prices & prices.json çdo datë 1!)
    let LIVE_PRICES = __PRICES_JSON__;

    const AL_STORES = {
      big_market: { id: 'big_market', name: 'Big Market', short: 'Big Market', color: '#EF4444', web: 'https://bigmarket.al/promocione', domain: 'bigmarket.al', tag: 'bigmarket.al · Barilla, Lufra, Borsh' },
      spar:       { id: 'spar',       name: 'SPAR Albania', short: 'SPAR', color: '#10B981', web: 'https://shop.spar.al/', domain: 'shop.spar.al', tag: 'shop.spar.al · DESPAR, Erzeni' },
      conad:      { id: 'conad',      name: 'Conad Albania', short: 'Conad', color: '#F59E0B', web: 'https://www.conadalbania.al/', domain: 'conadalbania.al', tag: 'conadalbania.al · CONAD Italiane' },
      local:      { id: 'local',      name: 'Pazari & Market Lokal', short: 'Pazari', color: '#38BDF8', web: 'https://wolt.com/sq/alb/tirana/category/supermarkets', domain: 'Pazari Lokal', tag: 'Fruta/perime & bulmet fshati' },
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

    // ==================== 2. TRADITAT, KUZHINAT & QYTETET ====================
    const TRADITIONS = __TRADITIONS_JSON__;
    const COUNTRIES = __COUNTRIES_JSON__;
    const COUNTRY_MAP = Object.fromEntries(COUNTRIES.map(c => [c.code, c]));

    const CUISINE_STYLES = [
      { id: 'traditional',   icon: '🇦🇱', name: 'Vetëm Tradicionale', sub: '100% kuzhinë shqiptare shtëpie (≤45 min)', weights: { albanian: 1.00, italian: 0.00, greek: 0.00, global: 0.00 } },
      { id: 'mediterranean', icon: '🍝', name: 'Mesdhetare (30 / 50 / 20)', sub: '30% Shqiptare · 50% Italiane (pasta & pizza) · 20% Greke', weights: { albanian: 0.30, italian: 0.50, greek: 0.20, global: 0.00 } },
      { id: 'mix',           icon: '🌍', name: 'Mix (70% Mesdhetare · 30% Globale)', sub: '70% Mesdhetare (AL/IT/GR) + 30% shije botërore', weights: { albanian: 0.21, italian: 0.35, greek: 0.14, global: 0.30 } }
    ];
    const CUISINE_ORDER = CUISINE_STYLES.map(c => c.id);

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

    // ==================== 3. PËRBËRËSIT, SKADENCA & PËRMBLEDHJA ====================
    const AISLES = {
      protein:        { label: '🥩 Mish, Pulë & Peshk', order: 1, color: '#F43F5E' },
      dairy_eggs:     { label: '🥛 Bulmet & Vezë', order: 2, color: '#F59E0B' },
      produce:        { label: '🥬 Perime & Fruta të Freskëta', order: 3, color: '#10B981' },
      grains_legumes: { label: '🌾 Makarona, Brumë, Drithëra & Bishtajore', order: 4, color: '#38BDF8' },
      pantry:         { label: '🫒 Vajra, Salca & Qilar', order: 5, color: '#8B5CF6' },
    };

    const CONSOLIDATION_GROUPS = {
      chicken_breast: { group: 'grp_chicken', label: 'Mish Pule (Fileto & Kofshë)', subLabel: 'fileto', aisle: 'protein', unit: 'g', shelf: 2, packMode: 'kg', brandKey: 'chicken_breast' },
      chicken_thigh:  { group: 'grp_chicken', label: 'Mish Pule (Fileto & Kofshë)', subLabel: 'kofshë', aisle: 'protein', unit: 'g', shelf: 2, packMode: 'kg', brandKey: 'chicken_thigh' },
      rice:           { group: 'grp_rice',    label: 'Oriz (Gjithsej)', subLabel: 'kokërrgjatë', aisle: 'grains_legumes', unit: 'g', shelf: 180, packMode: 'kg', brandKey: 'rice' },
      short_rice:     { group: 'grp_rice',    label: 'Oriz (Gjithsej)', subLabel: 'për tavë', aisle: 'grains_legumes', unit: 'g', shelf: 180, packMode: 'kg', brandKey: 'rice' },
      red_lentils:    { group: 'grp_lentils', label: 'Thjerrëza (Gjithsej)', subLabel: 'të kuqe', aisle: 'grains_legumes', unit: 'g', shelf: 180, packMode: 'kg', brandKey: 'brown_lentils' },
      brown_lentils:  { group: 'grp_lentils', label: 'Thjerrëza (Gjithsej)', subLabel: 'jeshile/kafe', aisle: 'grains_legumes', unit: 'g', shelf: 180, packMode: 'kg', brandKey: 'brown_lentils' },
      white_beans:    { group: 'grp_beans',   label: 'Fasule (Gjithsej)', subLabel: 'të bardha', aisle: 'grains_legumes', unit: 'g', shelf: 180, packMode: 'kg', brandKey: 'white_beans' },
      black_beans:    { group: 'grp_beans',   label: 'Fasule (Gjithsej)', subLabel: 'të zeza', aisle: 'grains_legumes', unit: 'g', shelf: 180, packMode: 'kg', brandKey: 'white_beans' },
      bread:          { group: 'grp_bread',   label: 'Bukë & Pita (Gjithsej)', subLabel: 'furre', aisle: 'grains_legumes', unit: 'g', shelf: 3, packMode: 'kg', brandKey: 'bread' },
      flatbread:      { group: 'grp_bread',   label: 'Bukë & Pita (Gjithsej)', subLabel: 'pita', aisle: 'grains_legumes', unit: 'g', shelf: 3, packMode: 'kg', brandKey: 'bread' },
    };

    const INGREDIENTS = __INGREDIENTS_JSON__;

    // ==================== 4. RECETAT (88 RECETA, TË GJITHA <= 45 MIN!) ====================
    const RECIPES = __RECIPES_JSON__;
    const RECIPE_MAP = Object.fromEntries(RECIPES.map(r => [r.id, r]));

    // Multi-select Dieta & Preferenca (mund të zgjidhen disa njëkohësisht: p.sh. Hallall + Jo pikante + Proteina të larta!)
    const DIET_PREFS = [
      ['halal',        '🥩 Hallall'],
      ['no_spicy',     '🌶️ Jo pikante'],
      ['no_pork',      '🚫 Pa mish derri'],
      ['high_protein', '💪 Proteina të larta'],
      ['vegetarian',   '🥬 Vegjetariane'],
      ['vegan',        '🌱 Vegane'],
      ['pescatarian',  '🐟 Peshk & Perime'],
      ['gluten_free',  '🌾 Pa gluten'],
      ['dairy_free',   '🥛 Pa laktozë']
    ];

    const ALLERGENS = [
      ['dairy', 'Bulmet'], ['eggs', 'Vezë'], ['gluten', 'Gluten'], ['peanuts', 'Kikirikë'],
      ['tree_nuts', 'Arra/Bajame'], ['soy', 'Sojë'], ['fish', 'Peshk'], ['sesame', 'Susam'],
      ['red_meat', 'Mish i kuq'], ['allium', 'Qepë/Hudhër']
    ];
    const DISLIKE_SUGG = ['Kërpudha', 'Ullinj', 'Patëllxhanë', 'Spinaq', 'Speca', 'Domate', 'Lakër', 'Fasule', 'Ton', 'Banane'];
    const DAY_NAMES = ['Hën', 'Mar', 'Mër', 'Enj', 'Pre', 'Sht', 'Die'];
    const MEAL_NAMES = { breakfast: 'Mëngjesi', lunch: 'Dreka', snack: 'Mesvakti', dinner: 'Darka' };
    const REG_BADGE = { balkan: '🇦🇱 Shqiptare', italian: '🇮🇹 Italiane', greek: '🇬🇷 Greke' };

    // ==================== 5. MOTORI I ÇMIMEVE, PËRAFRIMIT KG/L & SKADENCËS ====================
    const norm = s => (s || '').normalize('NFD').replace(/[\u0300-\u036f]/g, '').toLowerCase().trim();
    const esc = s => String(s ?? '').replace(/[&<>"']/g, m => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[m]));

    function getActiveStores(cfg) {
      const list = Array.isArray(cfg.stores) ? cfg.stores.filter(s => AL_STORES[s]) : [];
      return list.length ? list : ['big_market'];
    }
    function getPrimaryStore(cfg) { return getActiveStores(cfg)[0]; }

    function getActiveCuisines(cfg) {
      const list = Array.isArray(cfg.cuisines) ? cfg.cuisines.filter(c => CUISINE_ORDER.includes(c)) : [];
      return list.length ? list : ['mediterranean'];
    }

    function getActiveDiets(cfg) {
      if (Array.isArray(cfg.diets)) return cfg.diets;
      if (cfg.diet && cfg.diet !== 'omnivore') return [cfg.diet];
      return [];
    }

    function getCuisineWeights(cfg) {
      const active = getActiveCuisines(cfg);
      const w = { albanian: 0, italian: 0, greek: 0, global: 0 };
      for (const cid of active) {
        const st = CUISINE_STYLES.find(x => x.id === cid);
        if (!st) continue;
        w.albanian += st.weights.albanian / active.length;
        w.italian  += st.weights.italian  / active.length;
        w.greek    += st.weights.greek    / active.length;
        w.global   += st.weights.global   / active.length;
      }
      return w;
    }

    function recipeBucket(r) {
      if (r.reg === 'balkan') return 'albanian';
      if (r.reg === 'italian') return 'italian';
      if (r.reg === 'greek') return 'greek';
      return 'global';
    }

    function getStoreBrand(ingId, storeId) {
      const brands = LIVE_PRICES?.storeBrands?.[storeId];
      if (!brands) return '';
      return brands[ingId] || '';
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

    function recipeCost(recipe, loc, cur, servings, storeId, mult) {
      const m = mult || 1;
      let total = 0;
      for (const [id, amt] of recipe.ing) total += ingCostInCur(id, amt * servings * m, loc, cur, storeId);
      return roundCur(total, cur);
    }

    function recDailyBudgets(loc, cur, snacks, storeId) {
      if (loc.cc === 'AL') {
        const cm = LIVE_PRICES?.cityMultipliers?.[loc.id] ?? 0.94;
        const stM = storeId === 'local' ? 0.90 : storeId === 'spar' ? 1.05 : storeId === 'conad' ? 1.15 : 1.0;
        const sn = snacks ? 1.12 : 1.0;
        const toCur = v => cur.code === 'ALL' ? v : (v / CURRENCIES.ALL.rate) * cur.rate;
        return { frugal: toCur(750 * cm * stM * sn), balanced: toCur(1050 * cm * stM * sn), generous: toCur(1450 * cm * stM * sn) };
      }
      const m = loc.tradition.mult;
      const avgB = (m.produce + m.grains + m.plant_protein + m.poultry + m.dairy_eggs) / 5;
      const sc = (loc.idx / 100) * avgB * (snacks ? 1.12 : 1.0);
      return { frugal: 9.0 * sc * cur.rate, balanced: 13.5 * sc * cur.rate, generous: 19.0 * sc * cur.rate };
    }

    function recipeEligible(r, cfg) {
      // 1. Strict 45-minute cap guarantee
      if (r.min > 45) return false;

      // 2. Cuisine filter (if ONLY traditional or ONLY mediterranean is chosen, enforce strict pool!)
      const weights = getCuisineWeights(cfg);
      const b = recipeBucket(r);
      if (weights[b] <= 0) return false;

      // 3. Multi-select Diet & Preference filters (Hallall, Jo pikante, Pa mish derri, Vegjetarian, Vegan, etj.)
      const diets = getActiveDiets(cfg);
      if (diets.includes('no_spicy') && r.spicy) return false;

      for (const [id] of r.ing) {
        const ing = INGREDIENTS[id];
        if (!ing) continue;
        if ((diets.includes('halal') || diets.includes('no_pork')) && ing.pork) return false;
        if (diets.includes('no_spicy') && ing.spicy) return false;
        if (diets.includes('vegan') && ing.animal) return false;
        if (diets.includes('vegetarian') && (ing.meat || ing.seafood)) return false;
        if (diets.includes('pescatarian') && ing.meat) return false;
        if (diets.includes('gluten_free') && ing.alg.includes('gluten')) return false;
        if (diets.includes('dairy_free') && ing.alg.includes('dairy')) return false;
        if (cfg.allergies.some(a => ing.alg.includes(a))) return false;
      }

      // 4. Dislikes filter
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

    function fmtExactAmt(amt, unit) {
      if (unit === 'pcs') {
        const r = Math.ceil(amt * 2) / 2;
        return `${Number.isInteger(r) ? r : r.toFixed(1)} copë`;
      }
      if (unit === 'g') {
        if (amt >= 1000) return `${(amt / 1000).toFixed(2).replace(/\.?0+$/, '')} kg`;
        return `${Math.round(amt / 10) * 10 || Math.ceil(amt)} g`;
      }
      if (amt >= 1000) return `${(amt / 1000).toFixed(2).replace(/\.?0+$/, '')} L`;
      return `${Math.round(amt / 10) * 10 || Math.ceil(amt)} ml`;
    }

    // Përafrimi në kg / L / pako më të afërt lart (p.sh. 2.1 kg -> 3 kg, 1.2 L -> 2 L!)
    function computeBilledSpec(amt, unit, packMode, packSize, packLbl, avgUnitPerBase, cur) {
      if (packMode === 'kg' || (!packMode && unit === 'g')) {
        const rawKg = amt / 1000;
        const billed = Math.max(1, Math.ceil(rawKg - 1e-6));
        return {
          billedQty: billed,
          qty: `${billed} kg`,
          unitShort: 'kg',
          exactNote: rawKg < billed - 0.01 ? `nevojiten ${fmtExactAmt(amt, 'g')} → ${billed} kg` : '',
          billedCost: roundCur(billed * avgUnitPerBase, cur),
          displayUnit: roundCur(avgUnitPerBase, cur),
          unitLbl: '/kg'
        };
      }
      if (packMode === 'L' || (!packMode && unit === 'ml')) {
        const rawL = amt / 1000;
        const billed = Math.max(1, Math.ceil(rawL - 1e-6));
        return {
          billedQty: billed,
          qty: `${billed} L`,
          unitShort: 'L',
          exactNote: rawL < billed - 0.01 ? `nevojiten ${fmtExactAmt(amt, 'ml')} → ${billed} L` : '',
          billedCost: roundCur(billed * avgUnitPerBase, cur),
          displayUnit: roundCur(avgUnitPerBase, cur),
          unitLbl: '/L'
        };
      }
      if (packMode === 'eggs10') {
        const trays = Math.max(1, Math.ceil(amt / 10));
        const billedPcs = trays * 10;
        return {
          billedQty: billedPcs,
          qty: `${billedPcs} copë (${trays} pako×10)`,
          unitShort: 'copë',
          exactNote: amt < billedPcs ? `nevojiten ${Math.ceil(amt)} vezë → ${trays} pako` : '',
          billedCost: roundCur(billedPcs * avgUnitPerBase, cur),
          displayUnit: roundCur(avgUnitPerBase, cur),
          unitLbl: '/copë'
        };
      }
      if (packMode === 'pack') {
        const pSize = packSize || 200;
        const pLbl = packLbl || 'pako';
        const packs = Math.max(1, Math.ceil(amt / pSize));
        const packUnitPrice = roundCur((pSize / 1000) * avgUnitPerBase, cur);
        return {
          billedQty: packs,
          qty: `${packs} ${pLbl}`,
          unitShort: pLbl,
          exactNote: `~${fmtExactAmt(amt, unit)}`,
          billedCost: roundCur(packs * packUnitPrice, cur),
          displayUnit: packUnitPrice,
          unitLbl: `/${pLbl}`
        };
      }
      const billedPcs = Math.max(1, Math.ceil(amt - 1e-6));
      return {
        billedQty: billedPcs,
        qty: `${billedPcs} copë`,
        unitShort: 'copë',
        exactNote: amt < billedPcs - 0.05 ? `nevojiten ${fmtExactAmt(amt, 'pcs')}` : '',
        billedCost: roundCur(billedPcs * avgUnitPerBase, cur),
        displayUnit: roundCur(avgUnitPerBase, cur),
        unitLbl: '/copë'
      };
    }

    function makeRng(seed) { let s = (seed % 2147483647) || 12345; return () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; }; }

    function buildGroceries(days, loc, cur, servings, weekIdx, pantrySet, overrides, storeId, consolidate) {
      const targetDays = weekIdx === null ? days : days.filter(d => d.weekIndex === weekIdx);
      const spanDays = targetDays.length || 1;
      const rawMap = new Map();
      for (const d of targetDays) {
        for (const slot of Object.values(d.meals)) {
          if (!slot) continue;
          const r = RECIPE_MAP[slot.recipeId];
          if (!r) continue;
          const mult = slot.portionMult || 1;
          for (const [id, amt] of r.ing) {
            const e = rawMap.get(id) || { amt: 0, mealCount: 0, daySet: new Set(), recipes: new Set() };
            e.amt += amt * servings * mult;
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
        const lineEstRaw = ingCostInCur(id, e.amt, loc, cur, storeId);
        const uPrice = unitPriceInCur(id, loc, cur, storeId);

        if (!grouped.has(key)) {
          grouped.set(key, {
            id: key,
            rawId: gMeta ? gMeta.brandKey : id,
            name: gMeta ? gMeta.label : ing.name,
            aisle: gMeta ? gMeta.aisle : ing.aisle,
            unit: ing.unit,
            packMode: gMeta ? gMeta.packMode : ing.packMode,
            packSize: ing.packSize,
            packLbl: ing.packLbl,
            shelf: gMeta ? gMeta.shelf : (ing.shelf || 14),
            amt: 0, estRaw: 0, mealCount: 0, daySet: new Set(), recipes: new Set(), parts: []
          });
        }
        const g = grouped.get(key);
        g.amt += e.amt;
        g.estRaw += lineEstRaw;
        g.mealCount += e.mealCount;
        e.daySet.forEach(dn => g.daySet.add(dn));
        e.recipes.forEach(rn => g.recipes.add(rn));
        g.parts.push({ id, subLabel: gMeta ? gMeta.subLabel : ing.name, amt: e.amt, unitPrice: uPrice });
      }

      const list = [];
      for (const g of grouped.values()) {
        const avgUnitPerBase = g.unit === 'pcs'
          ? (g.estRaw / Math.max(0.1, g.amt))
          : ((g.estRaw / Math.max(1, g.amt)) * 1000);

        const spec = computeBilledSpec(g.amt, g.unit, g.packMode, g.packSize, g.packLbl, avgUnitPerBase, cur);
        const est = spec.billedCost;
        const inPantry = pantrySet.has(g.id);
        const custom = overrides[g.id];
        const eff = inPantry ? 0 : (custom !== undefined ? custom : est);
        const breakdown = g.parts.length > 1
          ? g.parts.map(p => `${fmtExactAmt(p.amt, g.unit)} ${p.subLabel}`).join(' + ')
          : '';

        // Llogaritja e skadencës / prishjes së ushqimeve!
        const expiresBeforeEnd = spanDays > g.shelf;
        const maxFreshTrips = expiresBeforeEnd ? Math.ceil(spanDays / g.shelf) : 1;
        let trips = 1;
        let freshAdvice = '';
        if (expiresBeforeEnd) {
          if (g.packMode === 'eggs10') {
            const trays = Math.max(1, Math.round(spec.billedQty / 10));
            trips = Math.min(maxFreshTrips, trays);
            if (trips <= 1) freshAdvice = `⏱️ Skadon ~${g.shelf} ditë → bli të freskëta para përdorimit`;
            else {
              const perTripPcs = Math.max(10, Math.ceil(trays / trips) * 10);
              freshAdvice = `⏱️ Skadon ~${g.shelf} ditë → ndaje në ${trips} blerje (nga ${perTripPcs} copë)`;
            }
          } else {
            trips = Math.min(maxFreshTrips, Math.max(1, spec.billedQty));
            if (trips <= 1) {
              freshAdvice = `⏱️ Skadon ~${g.shelf} ditë → bli ${spec.qty} të freskët kur ta gatuash`;
            } else {
              const perTrip = Math.max(1, Math.ceil(spec.billedQty / trips));
              freshAdvice = `⏱️ Skadon ~${g.shelf} ditë → ndaje në ${trips} blerje (nga ${perTrip} ${spec.unitShort})`;
            }
          }
        }

        list.push({
          id: g.id,
          rawId: g.rawId,
          name: g.name,
          brand: getStoreBrand(g.rawId, storeId),
          aisle: g.aisle,
          unit: g.unit,
          amt: g.amt,
          billedQty: spec.billedQty,
          unitShort: spec.unitShort,
          qty: spec.qty,
          exactNote: spec.exactNote,
          est, eff,
          avgUnit: spec.displayUnit,
          unitLbl: spec.unitLbl,
          shelf: g.shelf,
          expiresBeforeEnd,
          trips,
          freshAdvice,
          inPantry, custom,
          mealCount: g.mealCount,
          dayCount: g.daySet.size,
          breakdown,
          parts: g.parts,
          recipes: Array.from(g.recipes)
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

    // Gjeneron KALENDARIN E BLERJEVE SIPAS SKADENCËS (p.sh. Banane/Mish/Qumësht blihen të freskëta çdo 4 ditë, jo 1 herë në muaj!)
    function buildFreshnessTrips(days, loc, cur, servings, pantrySet, overrides, storeId, consolidate) {
      const totalDays = days.length;
      const chunkLen = 4; // Rifurnizim të freskët çdo 4 ditë (për banane, mish, bulmet, perime)
      const fullItems = buildGroceries(days, loc, cur, servings, null, pantrySet, overrides, storeId, consolidate)
        .filter(it => !it.inPantry);

      // Artikujt që mbajnë gjithë periudhën blihen 1 herë në Ditën 1!
      const shelfStable = fullItems.filter(it => it.shelf >= totalDays);
      const trips = [];
      for (let start = 0; start < totalDays; start += chunkLen) {
        const end = Math.min(totalDays, start + chunkLen);
        const sliceDays = days.slice(start, end);
        const freshItems = buildGroceries(sliceDays, loc, cur, servings, null, pantrySet, overrides, storeId, consolidate)
          .filter(it => !it.inPantry && it.shelf < totalDays);
        const tripItems = start === 0 ? [...shelfStable, ...freshItems] : freshItems;
        if (!tripItems.length) continue;
        const total = roundCur(tripItems.reduce((s, i) => s + i.eff, 0), cur);
        trips.push({
          tripNum: trips.length + 1,
          dayStart: start + 1,
          dayEnd: end,
          storeId,
          store: AL_STORES[storeId],
          isInitial: start === 0,
          label: start === 0
            ? `Blerja #1 · Dita 1 (Baza ${totalDays}d + Të Freskëta D1–D${end})`
            : `Blerja #${trips.length + 1} · Dita ${start + 1} (Rifurnizim të Freskëta D${start + 1}–D${end})`,
          items: tripItems.sort((a, b) => (AISLES[a.aisle].order - AISLES[b.aisle].order) || (b.eff - a.eff)),
          total,
          mode: 'fresh'
        });
      }
      return trips;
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
        const mult = m.portionMult || 1;
        cost += m.cost;
        const r = RECIPE_MAP[m.recipeId];
        if (r) {
          kcal += Math.round(r.kcal * mult);
          p += Math.round(r.p * mult);
          c += Math.round(r.c * mult);
          f += Math.round(r.f * mult);
        }
      }
      return { dayIndex: dIdx, weekIndex: Math.floor(dIdx / 7), dayNum: dIdx + 1, label: DAY_NAMES[dIdx % 7], isSun: dIdx % 7 === 6, isFri: dIdx % 7 === 4, meals, cost: roundCur(cost, cur), kcal, p, c, f };
    }

    function finalizeMetrics(cfg, loc, cur, days, eligibleCount, pantrySet, overrides) {
      const activeStores = getActiveStores(cfg);
      const storeCompare = compareStoresTotals(days, loc, cur, cfg.household, pantrySet, overrides, cfg.consolidate);
      const selectedCompares = storeCompare.filter(s => activeStores.includes(s.id));
      const bestSelected = selectedCompares.slice().sort((a, b) => a.total - b.total)[0] || storeCompare[0];
      const plannedTotal = roundCur(days.reduce((s, d) => s + d.cost, 0), cur);
      const shopTotal = bestSelected ? bestSelected.total : plannedTotal;
      const n = days.length || 1;
      const cuisineCounts = { albanian: 0, italian: 0, greek: 0, global: 0 };
      let totalMeals = 0;
      for (const d of days) for (const m of Object.values(d.meals)) {
        if (!m) continue;
        totalMeals++;
        const r = RECIPE_MAP[m.recipeId];
        if (r) cuisineCounts[recipeBucket(r)]++;
      }
      const cuisinePct = {
        albanian: totalMeals ? Math.round((cuisineCounts.albanian / totalMeals) * 100) : 0,
        italian:  totalMeals ? Math.round((cuisineCounts.italian  / totalMeals) * 100) : 0,
        greek:    totalMeals ? Math.round((cuisineCounts.greek    / totalMeals) * 100) : 0,
        global:   totalMeals ? Math.round((cuisineCounts.global   / totalMeals) * 100) : 0,
      };
      return {
        loc, cur, days, totalWeeks: Math.max(1, Math.ceil(days.length / 7)), eligibleCount,
        plannedTotal, shopTotal, bestStoreId: bestSelected?.id || activeStores[0], storeCompare,
        avgKcal: Math.round(days.reduce((s, d) => s + d.kcal, 0) / n),
        avgP: Math.round(days.reduce((s, d) => s + d.p, 0) / n),
        avgC: Math.round(days.reduce((s, d) => s + d.c, 0) / n),
        avgF: Math.round(days.reduce((s, d) => s + d.f, 0) / n),
        cuisinePct,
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
        return { loc, cur, days: [], totalWeeks: 1, eligibleCount: 0, plannedTotal: 0, shopTotal: 0, bestStoreId: primaryStore, storeCompare: [], avgKcal: 0, avgP: 0, avgC: 0, avgF: 0, cuisinePct: { albanian: 0, italian: 0, greek: 0, global: 0 }, warning: 'Filtrat e zgjedhur nuk lanë asnjë recetë. Hiqni një kufizim për të vazhduar.' };
      }

      const costs = Object.fromEntries(eligible.map(r => [r.id, recipeCost(r, loc, cur, servings, primaryStore, 1)]));
      const poolFor = t => {
        const exact = eligible.filter(r => r.types.includes(t));
        if (exact.length) return exact;
        if (t === 'dinner') return eligible.filter(r => r.types.includes('lunch')).length ? eligible.filter(r => r.types.includes('lunch')) : eligible;
        if (t === 'lunch') return eligible.filter(r => r.types.includes('dinner')).length ? eligible.filter(r => r.types.includes('dinner')) : eligible;
        return eligible;
      };
      const pools = { breakfast: poolFor('breakfast'), lunch: poolFor('lunch'), snack: poolFor('snack'), dinner: poolFor('dinner') };
      const activeTypes = cfg.snacks ? ['breakfast', 'lunch', 'snack', 'dinner'] : ['breakfast', 'lunch', 'dinner'];
      const dailyBudget = cfg.budget / daysCount;
      const recD = recDailyBudgets(loc, cur, cfg.snacks, primaryStore);
      const tight = dailyBudget < recD.balanced * servings * 0.9;
      const diets = getActiveDiets(cfg);
      const wantHighProtein = diets.includes('high_protein');

      // Target proportions (e.g. Mesdhetare = 30% AL / 50% IT / 20% GR; Mix = 70% Med / 30% Global)
      const targetW = getCuisineWeights(cfg);
      const bucketPicked = { albanian: 0, italian: 0, greek: 0, global: 0 };
      let totalPicked = 0;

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
        const meals = { breakfast: null, lunch: null, snack: null, dinner: null };

        for (const t of activeTypes) {
          const ex = exDay && exDay.meals[t];
          if (ex && eligible.some(r => r.id === ex.recipeId) && (ex.locked || keepWeek)) {
            const mult = ex.portionMult || 1;
            meals[t] = { ...ex, cost: recipeCost(RECIPE_MAP[ex.recipeId], loc, cur, servings, primaryStore, mult) };
            recUse(ex.recipeId, dIdx);
            bucketPicked[recipeBucket(RECIPE_MAP[ex.recipeId])]++;
            totalPicked++;
            continue;
          }

          const share = t === 'breakfast' ? 0.22 : t === 'snack' ? 0.14 : 0.32;
          const target = dailyBudget * share;
          let best = pools[t][0], bestSc = -1e9;
          for (const cand of pools[t]) {
            let sc = 0;
            // Quota deficit bonus so final plan strictly tracks 30/50/20 or 70/30!
            const b = recipeBucket(cand);
            const expected = (totalPicked + 1) * targetW[b];
            const deficit = expected - bucketPicked[b];
            sc += deficit * 72 + targetW[b] * 25;

            if (wantHighProtein && cand.p >= 34) sc += 26;
            if (isSun && (t === 'lunch' || t === 'dinner') && cand.sun) sc += 18;
            if (isFri && (t === 'lunch' || t === 'dinner') && cand.fri) sc += 14;
            if (tight && cand.val) sc += 14;
            // Favor pizza & pasta nicely inside Italian slots
            if (b === 'italian' && (t === 'lunch' || t === 'dinner')) sc += 6;

            const c = costs[cand.id];
            if (target > 0) sc += c <= target ? (14 - Math.abs(0.85 - c / target) * 9) : -((c / target - 1) * (tight ? 55 : 28));
            for (const [ingId] of cand.ing) if (INGREDIENTS[ingId]?.perish && wp.has(ingId)) sc += 4;
            for (const pd of (uses.get(cand.id) || [])) {
              const dist = Math.abs(dIdx - pd);
              sc -= dist === 0 ? 220 : dist === 1 ? 110 : dist === 2 ? 62 : dist <= 4 ? 28 : 9;
            }
            sc += rand() * 8;
            if (sc > bestSc) { bestSc = sc; best = cand; }
          }
          meals[t] = { dayIndex: dIdx, type: t, recipeId: best.id, locked: false, portionMult: 1, cost: costs[best.id] };
          recUse(best.id, dIdx);
          bucketPicked[recipeBucket(best)]++;
          totalPicked++;
          for (const [ingId] of best.ing) if (INGREDIENTS[ingId]?.perish) wp.add(ingId);
        }

        // Garanci e kalorive: mbaj mesataren ditore STRICTLY > 2,000 kcal/person!
        let dayObj = makeDay(dIdx, meals, cur);
        if (dayObj.kcal > 0 && dayObj.kcal < 2060) {
          const boost = Math.min(1.48, Math.round((2140 / dayObj.kcal) * 20) / 20);
          for (const t of activeTypes) {
            const sl = meals[t];
            if (!sl) continue;
            sl.portionMult = boost;
            sl.cost = recipeCost(RECIPE_MAP[sl.recipeId], loc, cur, servings, primaryStore, boost);
          }
          dayObj = makeDay(dIdx, meals, cur);
        }
        days.push(dayObj);
      }

      return finalizeMetrics(cfg, loc, cur, days, eligible.length, pantrySet, overrides);
    }

    // Qilari bazë shqiptar (produktet që zakonisht gjenden në shtëpi)
    const PANTRY_STAPLE_IDS = ['olive_oil', 'oil', 'spices_med', 'spices_warm', 'vinegar', 'flour', 'grp_rice', 'rice', 'short_rice', 'pasta', 'garlic', 'onion', 'honey', 'tomato_paste', 'canned_tomato', 'grp_beans', 'white_beans', 'grp_lentils', 'brown_lentils', 'oats', 'mustard', 'soy_sauce'];
    const CORE_PANTRY_IDS = ['olive_oil', 'oil', 'spices_med', 'spices_warm', 'vinegar', 'flour', 'garlic', 'onion', 'mustard', 'soy_sauce'];

    function fmtBarVal(val, cur) {
      const safe = Number.isFinite(val) ? val : 0;
      if (safe >= 10000) return `${(safe / 1000).toFixed(1)}k`;
      return Math.round(safe).toLocaleString('en-US');
    }

    // Motori "Përshtat me buxhetin": zëvendëson vaktet e shtrenjta (p.sh. mozzarella, viç, salmon, pesto) me receta ekonomike me përbërës të përbashkët, duke ruajtur >2,000 kcal/ditë & <=45 min!
    function optimizePlanForBudget(plan, cfg, pantrySet, overrides) {
      if (!plan || !plan.days.length) return plan;
      const loc = plan.loc, cur = plan.cur;
      const bestStoreId = plan.bestStoreId || getPrimaryStore(cfg);
      const servings = Math.min(8, Math.max(1, cfg.household));
      const eligible = RECIPES.filter(r => recipeEligible(r, cfg));
      if (!eligible.length) return plan;

      const EXPENSIVE_INGS = new Set(['mozzarella', 'hard_cheese', 'lamb', 'salmon', 'prosciutto', 'ground_beef', 'pesto', 'nuts', 'berries', 'white_fish', 'cream']);
      const econScore = r => {
        const c = recipeCost(r, loc, cur, servings, bestStoreId, 1);
        const expCnt = r.ing.filter(([id]) => EXPENSIVE_INGS.has(id)).length;
        return c + expCnt * (cur.code === 'ALL' ? 140 : 1.5) - (r.val ? (cur.code === 'ALL' ? 85 : 0.9) : 0);
      };

      const poolFor = t => {
        const exact = eligible.filter(r => r.types.includes(t));
        const base = exact.length ? exact : (t === 'dinner' ? eligible.filter(r => r.types.includes('lunch')) : t === 'lunch' ? eligible.filter(r => r.types.includes('dinner')) : eligible);
        return (base.length ? base : eligible).slice().sort((a, b) => econScore(a) - econScore(b));
      };
      const pools = { breakfast: poolFor('breakfast'), lunch: poolFor('lunch'), snack: poolFor('snack'), dinner: poolFor('dinner') };
      const activeTypes = cfg.snacks ? ['breakfast', 'lunch', 'snack', 'dinner'] : ['breakfast', 'lunch', 'dinner'];

      // Hapi 1: Zgjidh vaktet më ekonomike që ndajnë sa më shumë përbërës të përbashkët (ul ndjeshëm numrin e pakove/kg të veçantë!)
      const usedIngs = new Set();
      const uses = new Map();
      const newDays = plan.days.map((d, dIdx) => {
        const meals = { breakfast: null, lunch: null, snack: null, dinner: null };
        for (const t of activeTypes) {
          const ex = d.meals[t];
          if (ex && ex.locked) {
            meals[t] = { ...ex };
            const r = RECIPE_MAP[ex.recipeId];
            if (r) r.ing.forEach(([id]) => usedIngs.add(id));
            continue;
          }
          const cands = pools[t].slice(0, 12);
          let best = cands[0], bestRank = 1e12;
          for (const cand of cands) {
            let newCount = 0;
            for (const [id] of cand.ing) if (!usedIngs.has(id) && !pantrySet.has(id)) newCount++;
            const prevDays = uses.get(cand.id) || [];
            let repPen = 0;
            for (const pd of prevDays) {
              const dist = Math.abs(dIdx - pd);
              if (dist === 0) repPen += 5000;
              else if (dist === 1) repPen += 450;
              else if (dist === 2) repPen += 180;
            }
            const rank = econScore(cand) + newCount * (cur.code === 'ALL' ? 110 : 1.1) + repPen;
            if (rank < bestRank) { bestRank = rank; best = cand; }
          }
          const cost = recipeCost(best, loc, cur, servings, bestStoreId, 1);
          meals[t] = { dayIndex: dIdx, type: t, recipeId: best.id, locked: false, portionMult: 1, cost };
          best.ing.forEach(([id]) => usedIngs.add(id));
          const arr = uses.get(best.id) || []; arr.push(dIdx); uses.set(best.id, arr);
        }
        let dayObj = makeDay(dIdx, meals, cur);
        if (dayObj.kcal > 0 && dayObj.kcal < 2050) {
          const boost = Math.min(1.45, Math.round((2120 / dayObj.kcal) * 20) / 20);
          for (const t of activeTypes) {
            const sl = meals[t];
            if (!sl) continue;
            sl.portionMult = boost;
            sl.cost = recipeCost(RECIPE_MAP[sl.recipeId], loc, cur, servings, bestStoreId, boost);
          }
          dayObj = makeDay(dIdx, meals, cur);
        }
        return dayObj;
      });

      // Hapi 2: Zëvendësime të shënjestruara derisa fatura e plotë (e rrumbullakosur në kg/L) të zbresë nën buxhet!
      const basketCost = daysArr => buildGroceries(daysArr, loc, cur, servings, null, pantrySet, overrides, bestStoreId, cfg.consolidate)
        .reduce((s, i) => s + i.eff, 0);

      let curTotal = basketCost(newDays);
      for (let pass = 0; pass < 24 && cfg.budget > 0 && curTotal > cfg.budget; pass++) {
        // Gjej përbërësin më të shtrenjtë aktual në shportë dhe provo të zëvendësosh vaktet që e përdorin
        const groc = buildGroceries(newDays, loc, cur, servings, null, pantrySet, overrides, bestStoreId, cfg.consolidate)
          .filter(i => !i.inPantry)
          .sort((a, b) => b.eff - a.eff);
        const topCostly = groc.slice(0, 4).map(x => x.rawId);
        let improved = false;

        for (let di = 0; di < newDays.length && !improved; di++) {
          for (const t of activeTypes) {
            const sl = newDays[di].meals[t];
            if (!sl || sl.locked) continue;
            const rCur = RECIPE_MAP[sl.recipeId];
            if (!rCur || !rCur.ing.some(([id]) => topCostly.includes(id))) continue;
            const alts = pools[t].slice(0, 6).filter(a => a.id !== rCur.id && !a.ing.some(([id]) => id === topCostly[0]));
            for (const alt of alts) {
              const prevSlot = { ...sl };
              newDays[di].meals[t] = { ...sl, recipeId: alt.id, cost: recipeCost(alt, loc, cur, servings, bestStoreId, sl.portionMult || 1) };
              const candDay = makeDay(di, newDays[di].meals, cur);
              const candTotal = basketCost(newDays);
              if (candDay.kcal >= 2000 && candTotal < curTotal - (cur.code === 'ALL' ? 20 : 0.2)) {
                newDays[di] = candDay;
                curTotal = candTotal;
                improved = true;
                break;
              } else {
                newDays[di].meals[t] = prevSlot;
              }
            }
          }
        }
        if (!improved) break;
      }

      return finalizeMetrics(cfg, loc, cur, newDays, eligible.length, pantrySet, overrides);
    }

    // ==================== 5B. MOTORI "YOUCOOK" (FRIGORIFERI, COOK MODE + TIMER, PYET SHEFIN, KUJTUES) ====================
    const FRIDGE_PICKER_ITEMS = [
      ['chicken_breast', '🍗 Fileto pule'], ['chicken_thigh', '🍗 Kofshë pule'], ['eggs', '🥚 Vezë'],
      ['pasta', '🍝 Makarona'], ['pizza_dough', '🍕 Brumë pice'], ['rice', '🍚 Oriz'],
      ['mozzarella', '🧀 Mozzarella'], ['feta', '🧀 Djathë i bardhë'], ['hard_cheese', '🧀 Kaçkavall/Parm.'],
      ['curd_cheese', '🥣 Gjizë'], ['milk', '🥛 Qumësht'], ['yogurt', '🥣 Kos'],
      ['tomato', '🍅 Domate'], ['canned_tomato', '🥫 Salcë domatesh'], ['potato', '🥔 Patate'],
      ['bell_pepper', '🫑 Speca'], ['spinach', '🥬 Spinaq'], ['onion', '🧅 Qepë'],
      ['garlic', '🧄 Hudhër'], ['mushroom', '🍄 Kërpudha'], ['ground_beef', '🥩 Mish viçi'],
      ['tuna', '🐟 Ton'], ['white_fish', '🐟 Peshk'], ['banana', '🍌 Banane'],
      ['cucumber', '🥒 Kastravec'], ['eggplant', '🍆 Patëllxhan'], ['white_beans', '🫘 Fasule'],
      ['bread', '🍞 Bukë'], ['olive_oil', '🫒 Vaj ulliri'], ['pesto', '🌿 Pesto']
    ];

    const BASIC_ALWAYS_HOME = new Set(['olive_oil', 'oil', 'spices_med', 'spices_warm', 'vinegar', 'garlic', 'onion', 'herbs', 'parsley']);

    function scoreFridgeRecipes(fridgeSet, pantrySet, cfg, filterMode, queryText) {
      const owned = new Set([...fridgeSet, ...pantrySet]);
      const q = norm(queryText || '');
      const favs = state.favorites;
      const list = [];
      for (const r of RECIPES) {
        if (r.min > 45) continue;
        if (filterMode === 'favorites' && !favs.has(r.id)) continue;
        if (filterMode === 'quick20' && r.min > 20) continue;

        // Respekto filtrat e alergjive / dietës së përdoruesit (Hallall, Jo pikante, etj.)
        const diets = getActiveDiets(cfg);
        if (diets.includes('no_spicy') && r.spicy) continue;
        let blocked = false;
        for (const [id] of r.ing) {
          const ing = INGREDIENTS[id];
          if (!ing) continue;
          if ((diets.includes('halal') || diets.includes('no_pork')) && ing.pork) { blocked = true; break; }
          if (diets.includes('no_spicy') && ing.spicy) { blocked = true; break; }
          if (diets.includes('vegan') && ing.animal) { blocked = true; break; }
          if (diets.includes('vegetarian') && (ing.meat || ing.seafood)) { blocked = true; break; }
          if (diets.includes('pescatarian') && ing.meat) { blocked = true; break; }
          if (diets.includes('gluten_free') && ing.alg.includes('gluten')) { blocked = true; break; }
          if (diets.includes('dairy_free') && ing.alg.includes('dairy')) { blocked = true; break; }
          if (cfg.allergies.some(a => ing.alg.includes(a))) { blocked = true; break; }
        }
        if (blocked) continue;

        if (q) {
          const inName = norm(r.name).includes(q);
          const inIng = r.ing.some(([id]) => {
            const ing = INGREDIENTS[id];
            return ing && (norm(ing.name).includes(q) || ing.syn.some(s => norm(s).includes(q)));
          });
          if (!inName && !inIng) continue;
        }

        const keyIngs = r.ing.filter(([id]) => !BASIC_ALWAYS_HOME.has(id));
        const pool = keyIngs.length ? keyIngs : r.ing;
        const have = [];
        const missing = [];
        for (const [id] of pool) {
          if (owned.has(id)) have.push(id);
          else missing.push(id);
        }
        const pct = Math.round((have.length / Math.max(1, pool.length)) * 100);
        list.push({ r, have, missing, pct, isFav: favs.has(r.id) });
      }
      return list.sort((a, b) => {
        if (fridgeSet.size > 0) {
          if (b.pct !== a.pct) return b.pct - a.pct;
          if (a.missing.length !== b.missing.length) return a.missing.length - b.missing.length;
        }
        if (b.isFav !== a.isFav) return (b.isFav ? 1 : 0) - (a.isFav ? 1 : 0);
        return a.r.min - b.r.min;
      });
    }

    function matchFridgeTextToIds(text) {
      const toks = norm(text).split(/[\s,;.]+/).filter(t => t.length >= 3);
      const found = [];
      for (const [id, ing] of Object.entries(INGREDIENTS)) {
        const hay = [norm(id.replace(/_/g, ' ')), norm(ing.name), ...(ing.syn || []).map(norm)];
        if (toks.some(t => hay.some(h => h.includes(t) || t.includes(h)))) found.push(id);
      }
      return found;
    }

    // Zbulon automatikisht kohën (minuta/sekonda) brenda çdo hapi gatimi për Timer-in Live të Cook Mode!
    function extractStepSeconds(stepText) {
      const mMin = stepText.match(/(\d+)\s*(?:[–-]\s*(\d+))?\s*(?:minuta|minutë|min\b)/i);
      if (mMin) {
        const val = mMin[2] ? Math.round((Number(mMin[1]) + Number(mMin[2])) / 2) : Number(mMin[1]);
        return Math.max(30, val * 60);
      }
      const mSec = stepText.match(/(\d+)\s*(?:sekonda|sek\b)/i);
      if (mSec) return Math.max(10, Number(mSec[1]));
      return 0;
    }

    function fmtClock(sec) {
      const s = Math.max(0, Math.floor(sec));
      const mm = Math.floor(s / 60);
      const ss = s % 60;
      return `${String(mm).padStart(2, '0')}:${String(ss).padStart(2, '0')}`;
    }

    function playTimerChime() {
      try {
        const Ctx = window.AudioContext || window.webkitAudioContext;
        if (!Ctx) return;
        const ctx = new Ctx();
        [880, 1174, 1318].forEach((freq, idx) => {
          const osc = ctx.createOscillator();
          const gain = ctx.createGain();
          osc.type = 'sine';
          osc.frequency.value = freq;
          gain.gain.setValueAtTime(0.001, ctx.currentTime + idx * 0.16);
          gain.gain.exponentialRampToValueAtTime(0.18, ctx.currentTime + idx * 0.16 + 0.03);
          gain.gain.exponentialRampToValueAtTime(0.001, ctx.currentTime + idx * 0.16 + 0.35);
          osc.connect(gain); gain.connect(ctx.destination);
          osc.start(ctx.currentTime + idx * 0.16);
          osc.stop(ctx.currentTime + idx * 0.16 + 0.38);
        });
      } catch {}
    }

    function getChefQuickQuestions(r) {
      const ids = new Set(r.ing.map(([id]) => id));
      const qs = [];
      if (ids.has('eggs')) qs.push("S'kam vezë, çfarë të përdor?");
      if (ids.has('mozzarella')) qs.push("S'kam mozzarella");
      else if (ids.has('feta') || ids.has('curd_cheese') || ids.has('hard_cheese') || ids.has('cream')) qs.push("Si ta bëj pa bulmet?");
      if (ids.has('chicken_breast') || ids.has('chicken_thigh')) qs.push("Zëvendëso pulën");
      else if (ids.has('ground_beef') || ids.has('lamb')) qs.push("Zëvendëso mishin e kuq");
      if (ids.has('pesto')) qs.push("S'kam pesto të gatshme");
      qs.push("Këshillë nga shefi");
      qs.push("Si ta bëj më shpejt?");
      return qs.slice(0, 5);
    }

    function askChefAnswer(r, rawQ) {
      const q = norm(rawQ);
      const ids = new Set(r.ing.map(([id]) => id));
      if (q.includes('veze') || q.includes('vez')) {
        return "🥚 <strong>Zëvendësim për vezën:</strong> Për brumëra/petulla/omëleta të ëmbla përdor <strong>½ banane të shtypur</strong> ose <strong>3 lugë kos</strong> për çdo vezë. Për lidhje qoftesh ose mbushjesh përdor 2 lugë gjizë ose 1 lugë miell + 2 lugë ujë.";
      }
      if (q.includes('mozzarella') || q.includes('mocarela')) {
        return "🧀 <strong>Pa Mozzarella:</strong> Përdor <strong>djathë kaçkavall</strong> të grirë (shkrin bukur te pizza/makaronat) ose një përzierje <strong>djathë i bardhë + gjizë</strong> me pak vaj ulliri.";
      }
      if (q.includes('bulmet') || q.includes('laktoz') || q.includes('djath') || q.includes('pana') || q.includes('kos') || q.includes('qumesht')) {
        return "🥛 <strong>Opsioni pa bulmet / pana:</strong> Zëvendëso panën me <strong>qumësht kokosi / ujë zierjeje makaronash + 1 lugë vaj ulliri</strong>. Për djathë të grirë përdor arra të thërrmuara me pak kripë ose maja ushqyese.";
      }
      if (q.includes('pule') || q.includes('pul')) {
        return "🍗 <strong>Zëvendësim për pulën:</strong> Mund të përdorësh <strong>fileto gjeli deti</strong>, <strong>ton konservë</strong> (në 5 min!), ose për opsion bimor <strong>qiqra / thjerrëza / tofu</strong> të skuqura me rigon.";
      }
      if (q.includes('mish') || q.includes('vic') || q.includes('qingj')) {
        return "🥩 <strong>Zëvendësim për mishin e kuq:</strong> Zëvendësoje 1:1 me <strong>mish pule të grirë/prerë imët</strong> (gatuhet edhe 8 min më shpejt!) ose me <strong>thjerrëza kafe + kërpudha</strong> për Bolognese/Lazanja ekonomike.";
      }
      if (q.includes('pesto')) {
        return "🌿 <strong>Pesto shtëpie në 2 min:</strong> Përziej në blender (ose grirë imët) borzilok/spinaq të freskët, 3 lugë vaj ulliri, ½ thelp hudhër, 2 lugë arra ose bajame dhe pak djathë të fortë.";
      }
      if (q.includes('shpejt') || q.includes('kohe') || q.includes('minuta')) {
        return `⚡ <strong>Më shpejt se ${r.min} min:</strong> Ngroh ujin në kazan elektrik para se ta hedhësh në tenxhere, priji perimet në copa më të holla (piqen 35% më shpejt) dhe mbaj tiganin me kapak për të ruajtur nxehtësinë.`;
      }
      if (q.includes('ruaj') || q.includes('ngroh') || q.includes('neser')) {
        return "🥡 <strong>Ruajtja & ngrohja:</strong> Ruaje në enë hermetike në frigorifer deri në <strong>2–3 ditë</strong>. Kur ta ngrohësh në tigan, shto 1–2 lugë ujë ose pak vaj ulliri që të mos thahet.";
      }
      if (q.includes('kalori') || q.includes('protein')) {
        return `💪 <strong>Vlerat ushqyese (${r.kcal} kcal · ${r.p}g proteina):</strong> Për më shumë proteina shto 1 vezë të zier ose 60g djathë/gjizë anash; për ta mbajtur të lehtë zvogëlo vajin në 1 lugë çaji.`;
      }
      const tip = ids.has('pasta')
        ? "Ruaj gjithmonë <strong>½ filxhan nga uji i zierjes së makaronave</strong> — niseshteja e lidh salcën si në restorant italian!"
        : ids.has('pizza_dough')
          ? "Ngrohe furrën në maksimum (<strong>230–250°C</strong>) me tepsinë brenda për 10 min para pjekjes: baza e picës bëhet super krokante!"
          : "Kripe ushqimin në dy faza (pak në fillim, pak në fund) dhe shto vajin e ullirit ekstra virgjër ose limonin <strong>pasi ta heqësh nga zjarri</strong> për aromë maksimale.";
      return `👨‍🍳 <strong>Këshilla e Shefit për "${esc(r.name)}":</strong> ${tip}`;
    }

    function downloadMealReminderIcs(r, mealLabel, timeStr) {
      const [hh, mm] = (timeStr || '18:30').split(':').map(n => Number(n) || 0);
      const now = new Date();
      const start = new Date(now.getFullYear(), now.getMonth(), now.getDate(), hh, mm, 0);
      if (start.getTime() < now.getTime() - 60000) start.setDate(start.getDate() + 1);
      const end = new Date(start.getTime() + Math.max(20, r.min) * 60000);
      const pad = n => String(n).padStart(2, '0');
      const fmtDt = d => `${d.getFullYear()}${pad(d.getMonth() + 1)}${pad(d.getDate())}T${pad(d.getHours())}${pad(d.getMinutes())}00`;
      const ingList = r.ing.map(([id]) => INGREDIENTS[id]?.name || id).join(', ');
      const ics = [
        'BEGIN:VCALENDAR',
        'VERSION:2.0',
        'PRODID:-//Terroir YouCook//SQ',
        'BEGIN:VEVENT',
        `UID:terroir-${r.id}-${Date.now()}@terroir.app`,
        `DTSTAMP:${fmtDt(now)}`,
        `DTSTART:${fmtDt(start)}`,
        `DTEND:${fmtDt(end)}`,
        `SUMMARY:🍳 Koha për gatim: ${r.name} (${r.min} min)`,
        `DESCRIPTION:${mealLabel} · ${r.kcal} kcal · Përbërësit: ${ingList}`,
        'BEGIN:VALARM',
        'TRIGGER:-PT30M',
        'ACTION:DISPLAY',
        `DESCRIPTION:Filloni gatimin pas 30 min: ${r.name}`,
        'END:VALARM',
        'END:VEVENT',
        'END:VCALENDAR'
      ].join('\r\n');
      const blob = new Blob([ics], { type: 'text/calendar;charset=utf-8;' });
      const url = URL.createObjectURL(blob);
      const a = document.createElement('a');
      a.href = url;
      a.download = `kujtues-${r.id}.ics`;
      document.body.appendChild(a);
      a.click();
      a.remove();
      URL.revokeObjectURL(url);
      flash(`🔔 U shkarkua kujtuesi për ${pad(hh)}:${pad(mm)} (hapet direkt në Kalendar)!`);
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
        budget: 7500, currency: 'LOCAL',
        location: 'Tiranë, Shqipëri', cityId: 'tirana-al',
        stores: ['big_market', 'spar'],      // Multi-select
        cuisines: ['mediterranean'],         // Multi-select ('traditional', 'mediterranean', 'mix')
        diets: ['no_spicy'],                 // Multi-select ('halal', 'no_spicy', 'no_pork', 'high_protein', 'vegetarian', 'vegan', 'pescatarian', 'gluten_free', 'dairy_free')
        allergies: [],                       // Multi-select
        dislikes: [],                        // Multi-select
        consolidate: true,
        days: 7, household: 1, snacks: true, // Default me mesvakt për >2,000 kcal/person/ditë!
        ...(saved?.cfg || {})
      },
      seed: 20261212,
      tab: 'receipts',
      receiptMode: 'full', // 'full' | 'split' | 'fresh'
      weekIdx: 0,
      groceryScope: 'week', // Parazgjedhje: Java 1 (më praktike kur hyn në market!)
      todayDayIdx: Number.isInteger(saved?.todayDayIdx) ? saved.todayDayIdx : 0,
      scheduleView: 'today', // 'today' (Pamja Sot në krye) | 'week' (Gjithë Java)
      cooked: new Set(Array.isArray(saved?.cooked) ? saved.cooked : []),
      favorites: new Set(Array.isArray(saved?.favorites) ? saved.favorites : []),
      ratings: saved?.ratings || {},
      fridge: new Set(Array.isArray(saved?.fridge) ? saved.fridge : []),
      fridgeQuery: '',
      fridgeFilter: 'all', // 'all' | 'favorites' | 'quick20'
      cookMode: null, // { recipeId, dayIndex, type, portionMult, stepIdx, checkedIngs: Set, timers: { [stepIdx]: { total, left, running, done } } }
      chefHistory: {},
      reminderTime: saved?.reminderTime || '18:30',
      voiceListening: false,
      pantry: new Set(Array.isArray(saved?.pantry) ? saved.pantry : []),
      overrides: saved?.overrides || {},
      recipeModal: null,
      swapModal: null,
      editingIng: null,
      toast: null,
      plan: null,
      liveSynced: false
    };

    // Timer interval live për YouCook Cook Mode (përditëson vetëm orën pa prishur scroll/focus!)
    setInterval(() => {
      if (!state.cookMode) return;
      let anyRunning = false;
      let finishedNow = false;
      for (const [k, tm] of Object.entries(state.cookMode.timers || {})) {
        if (!tm || !tm.running) continue;
        anyRunning = true;
        tm.left = Math.max(0, tm.left - 1);
        const el = document.querySelector(`[data-timer-clock="${k}"]`);
        if (el) el.textContent = fmtClock(tm.left);
        if (tm.left === 0) {
          tm.running = false;
          tm.done = true;
          finishedNow = true;
        }
      }
      if (finishedNow) {
        playTimerChime();
        flash('⏰ Koha mbaroi! Kontrollo gatimin!');
      }
    }, 1000);

    // Backward-compatible migration if older saved cfg had single diet/mode
    if (!Array.isArray(state.cfg.diets)) state.cfg.diets = getActiveDiets(state.cfg);
    if (!Array.isArray(state.cfg.cuisines) || !state.cfg.cuisines.length) state.cfg.cuisines = ['mediterranean'];

    function persist() {
      try {
        localStorage.setItem(STORAGE_KEY, JSON.stringify({
          theme: state.theme, cfg: state.cfg,
          todayDayIdx: state.todayDayIdx,
          cooked: Array.from(state.cooked),
          favorites: Array.from(state.favorites),
          ratings: state.ratings,
          fridge: Array.from(state.fridge),
          reminderTime: state.reminderTime,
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
      setTimeout(() => { if (state.toast === msg) { state.toast = null; render(); } }, 2600);
    }

    function buildReceiptShareText(rec, plan, scopeLbl, forNotes) {
      const star = forNotes ? '' : '*';
      const modeTitle = rec.mode === 'split'
        ? 'Faturë e Optimizuar (Pjesa e këtij marketi)'
        : rec.mode === 'fresh'
          ? rec.label
          : 'Faturë e Plotë Pazari (përafruar në kg/L)';
      const lines = [
        `🧾 ${star}FATURA — ${rec.store.name}${star}`,
        `🌐 Katalogu: ${rec.store.web}`,
        `📍 ${plan.loc.city} · ${modeTitle} (${scopeLbl})`,
        `🗓️ Çmimet: ${LIVE_PRICES.monthLabel || 'Dhjetor 2026'} · 👥 ${state.cfg.household} ${state.cfg.household === 1 ? 'person' : 'persona'}`,
        `────────────────────────`
      ];
      for (const it of rec.items) {
        const bText = it.brand ? ` [${it.brand}]` : '';
        const freshText = it.freshAdvice ? ` | ${it.freshAdvice}` : '';
        lines.push(`☐ ${star}${it.name}${star}${bText} — ${it.qty} → ${star}${fmtMoney(it.eff, plan.cur)}${star} (${fmtMoney(it.avgUnit, plan.cur)}${it.unitLbl})${freshText}`);
      }
      lines.push(
        `────────────────────────`,
        `💰 ${star}TOTALI (${rec.store.short}): ${fmtMoney(rec.total, plan.cur)}${star}`,
        `🔄 Përditësim automatik i çmimeve: ${getNextFirstOfMonthLabel()}`
      );
      if (location.href.startsWith('http')) lines.push('', `🔗 Terroir: ${location.href}`);
      return lines.join('\n');
    }

    async function exportToNotes(title, text, filename) {
      // 1. Në celular (iOS/Android), navigator.share hap direkt Apple Notes / Google Keep / Samsung Notes!
      if (navigator.share) {
        try {
          await navigator.share({ title, text });
          flash('U dërgua te Notes / Shpërndarje!');
          return;
        } catch (err) {
          if (err && err.name === 'AbortError') return;
        }
      }
      // 2. Shkarkim i menjëhershëm .txt (hapet direkt me Notes / Notepad) + kopjim në clipboard!
      try {
        const blob = new Blob([text], { type: 'text/plain;charset=utf-8;' });
        const url = URL.createObjectURL(blob);
        const a = document.createElement('a');
        a.href = url;
        a.download = filename;
        document.body.appendChild(a);
        a.click();
        a.remove();
        URL.revokeObjectURL(url);
        navigator.clipboard?.writeText(text).catch(() => {});
        flash(`U shkarkua ${filename} (gati për Notes)!`);
      } catch {
        navigator.clipboard?.writeText(text).then(() => flash('U kopjua për Notes!')).catch(() => flash('Nuk u arrit shkarkimi'));
      }
    }

    function buildShareText(plan, groceries, scopeLbl) {
      const storesLbl = getActiveStores(state.cfg).map(id => AL_STORES[id].short).join(', ');
      const lines = [
        `⚡ *Terroir — Lista e Përmbledhur & Faturat*`,
        `📍 ${plan.loc.city}, ${plan.loc.country} · 🏪 ${storesLbl}`,
        `🗓️ ${state.cfg.days} ditë · 👥 ${state.cfg.household} ${state.cfg.household === 1 ? 'person' : 'persona'} · ⚡ ${plan.avgKcal} kcal/ditë`,
        `💰 Buxheti: ${fmtMoney(state.cfg.budget, plan.cur)} | Më e lira: ${fmtMoney(plan.shopTotal, plan.cur)}`,
        '',
        `*🛒 Lista e Përmbledhur në kg/L (${scopeLbl}):*`
      ];
      for (const it of groceries) {
        if (it.inPantry) continue;
        lines.push(`☐ *${it.name}* — ${it.qty} (${fmtMoney(it.eff, plan.cur)})${it.freshAdvice ? ` · ${it.freshAdvice}` : ''}`);
      }
      if (location.href.startsWith('http')) lines.push('', `🔗 Provoje edhe ti: ${location.href}`);
      return lines.join('\n');
    }

    // ==================== 7. NDËRFAQJA "NEW TECH" (WIZARD 4 HAPA + FATURAT) ====================
    function renderWizardTop() {
      const labels = ['Buxheti', 'Markete & Kuzhina', 'Ditët', 'Filtrat'];
      return `
        <header class="top-bar no-print">
          <div class="top-bar-inner">
            <div class="top-row">
              <div class="brand">
                <div class="brand-icon">T</div>
                <div style="min-width:0">
                  <div class="brand-title">Terroir <span style="font-size:0.64rem;font-weight:800;color:var(--primary-ink);vertical-align:middle">4.0</span></div>
                  <div class="brand-sub">🍳 YouCook Mode · ⏱️ ≤45 min · ⚡ &gt;2,000 kcal</div>
                </div>
              </div>
              <div class="top-actions">
                <span class="live-badge"><span class="live-dot"></span>${esc(LIVE_PRICES.monthLabel || 'Dhjetor 2026')}</span>
                <button data-act="toggleTheme" class="btn-icon" aria-label="Ndërro temën">${state.theme === 'dark' ? '☀️' : '🌙'}</button>
              </div>
            </div>
            <div class="step-progress">
              ${labels.map((lbl, i) => {
                const n = i + 1, active = state.step === n, done = state.step > n;
                return `<button data-goto-step="${n}" class="step-seg">
                  <div class="step-bar ${active ? 'active' : done ? 'done' : ''}"></div>
                  <div class="step-lbl ${active ? 'active' : ''}">${n}. ${lbl}</div>
                </button>`;
              }).join('')}
            </div>
          </div>
        </header>
      `;
    }

    function renderStep1(loc, cur) {
      const cfg = state.cfg;
      const primaryStore = getPrimaryStore(cfg);
      const rec = recDailyBudgets(loc, cur, cfg.snacks, primaryStore);
      const presets = [
        { k: 'Ekonomik', v: roundFriendly(rec.frugal * cfg.days * cfg.household, cur) },
        { k: 'I balancuar', v: roundFriendly(rec.balanced * cfg.days * cfg.household, cur) },
        { k: 'Komod', v: roundFriendly(rec.generous * cfg.days * cfg.household, cur) }
      ];
      return `
        <main class="wizard-main">
          <div class="card">
            <span class="eyebrow">💰 Hapi 1 · Buxheti i Pazarit</span>
            <h1 class="step-h1">Sa është buxheti juaj?</h1>
            <p class="step-desc">Çmimet bazohen direkt në katalogët e <strong>bigmarket.al</strong>, <strong>shop.spar.al</strong>, <strong>conadalbania.al</strong> &amp; Pazari Lokal (përafruar në <strong>kg / L</strong> të plotë).</p>

            <label for="inp-budget" class="field-lbl">Shuma totale për ${cfg.days} ditë</label>
            <div class="input-row" style="margin-bottom:14px">
              <div class="budget-big-wrap">
                <span class="budget-sym">${esc(cur.symbol.trim())}</span>
                <input id="inp-budget" type="number" inputmode="decimal" min="1" step="any" value="${cfg.budget}" class="input-box budget-big" />
              </div>
              <select id="sel-cur" class="cur-select" aria-label="Monedha">
                <option value="LOCAL" ${cfg.currency === 'LOCAL' ? 'selected' : ''}>${loc.cur.code}</option>
                ${['ALL', 'EUR', 'USD', 'GBP'].filter(code => code !== loc.cur.code).map(code => `<option value="${code}" ${cfg.currency === code ? 'selected' : ''}>${code}</option>`).join('')}
              </select>
            </div>

            <span class="field-lbl">Sugjerime për ${esc(loc.city)} (${cfg.days} ditë · &gt;2,000 kcal/ditë)</span>
            <div class="grid-3">
              ${presets.map(p => `
                <button data-set-budget="${p.v}" class="preset-card ${Math.abs(cfg.budget - p.v) < (cur.dec === 0 ? 50 : 2) ? 'active' : ''}">
                  <div class="sub">${p.k}</div>
                  <div class="val">${fmtMoney(p.v, cur)}</div>
                </button>
              `).join('')}
            </div>

            <div class="info-box">
              🔄 Çmimet përditësohen automatikisht çdo <strong>datë 1 të muajit</strong> (përditësimi i radhës: <strong>${getNextFirstOfMonthLabel()}</strong>).
            </div>
          </div>
        </main>

        <div class="bottom-bar no-print">
          <div class="bottom-bar-inner">
            <div style="font-size:0.78rem;color:var(--muted)">Buxheti: <strong id="footer-budget" class="mono" style="color:var(--ink)">${fmtMoney(cfg.budget, cur)}</strong></div>
            <button data-next-step="2" class="btn btn-primary">Markete &amp; Kuzhina →</button>
          </div>
        </div>
      `;
    }

    function renderStep2(loc, cur) {
      const cfg = state.cfg;
      const q = norm(cfg.location);
      const activeStores = getActiveStores(cfg);
      const activeCuisines = getActiveCuisines(cfg);
      const allStoresOn = activeStores.length === AL_STORE_ORDER.length;
      const allCuisinesOn = activeCuisines.length === CUISINE_ORDER.length;
      const matches = q ? CITIES.filter(c => norm(c.name).includes(q) || norm(c.alt).includes(q) || norm(COUNTRY_MAP[c.cc].name).includes(q)).slice(0, 6) : [];

      return `
        <main class="wizard-main">
          <div class="card">
            <span class="eyebrow">🏪 Hapi 2 · Qyteti, Marketet &amp; Kuzhina</span>
            <h1 class="step-h1">Ku blini dhe çfarë kuzhine preferoni?</h1>
            <p class="step-desc">Mund të zgjidhni <strong>1 ose më shumë opsione</strong> në çdo kategori (multi-selection).</p>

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
              <button data-act="selectAllStores" class="chip ${allStoresOn ? 'cyan' : ''}" style="padding:4px 10px;font-size:0.72rem">${allStoresOn ? '✓ Të 4 zgjedhur' : '+ Zgjidh të gjitha'}</button>
            </div>
            <div class="store-grid" style="margin-bottom:16px">
              ${AL_STORE_ORDER.map(id => {
                const st = AL_STORES[id];
                const on = activeStores.includes(id);
                const chPrice = unitPriceInCur('chicken_breast', loc, cur, id);
                const paPrice = unitPriceInCur('pasta', loc, cur, id);
                return `
                  <button data-toggle-store="${id}" class="store-card ${on ? 'active' : ''}">
                    <div class="store-top">
                      <span class="store-name"><span class="store-dot" style="background:${st.color}"></span>${st.short}</span>
                      <span class="store-chk">${on ? '✓' : ''}</span>
                    </div>
                    <div class="store-tag">${st.tag}</div>
                    <div class="mono" style="font-size:0.69rem;color:var(--primary-ink);margin-top:2px">Pulë ${fmtMoney(chPrice, cur)} · Pasta ${fmtMoney(paPrice, cur)}/kg</div>
                  </button>
                `;
              }).join('')}
            </div>

            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
              <span class="field-lbl" style="margin:0">Stili i Kuzhinës (${activeCuisines.length} zgjedhur · ≤45 min)</span>
              <button data-act="selectAllCuisines" class="chip ${allCuisinesOn ? 'cyan' : ''}" style="padding:4px 10px;font-size:0.72rem">${allCuisinesOn ? '✓ Të 3 zgjedhur' : '+ Zgjidh të gjitha'}</button>
            </div>
            <div class="cuisine-stack">
              ${CUISINE_STYLES.map(cs => {
                const on = activeCuisines.includes(cs.id);
                return `
                  <button data-toggle-cuisine="${cs.id}" class="store-card ${on ? 'active' : ''}">
                    <div class="store-top">
                      <span class="store-name">${cs.icon} ${cs.name}</span>
                      <span class="store-chk">${on ? '✓' : ''}</span>
                    </div>
                    <div class="store-tag">${cs.sub}</div>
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
            <span class="eyebrow">🗓️ Hapi 3 · Kohëzgjatja &amp; Skadenca</span>
            <h1 class="step-h1">Për sa ditë po planifikoni?</h1>
            <p class="step-desc">Sasitë përafrohen në <strong>kg / L më të afërt lart</strong> (p.sh. 2.1 kg → 3 kg) dhe për periudha mbi 4 ditë llogarisim <strong>skadencën e ushqimeve të freskëta</strong> (p.sh. bananet &amp; mishi).</p>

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
                  <div style="font-size:0.75rem;color:var(--muted)">Çdo person merr mbi <strong>2,000 kcal / ditë</strong></div>
                </div>
                <div style="display:flex;align-items:center;gap:10px">
                  <button data-hh="-1" class="step-btn-sq">−</button>
                  <span class="mono" style="font-weight:800;font-size:1.05rem;min-width:22px;text-align:center">${cfg.household}</span>
                  <button data-hh="1" class="step-btn-sq">+</button>
                </div>
              </div>

              <label class="stepper-card" style="cursor:pointer">
                <div>
                  <div style="font-weight:750;font-size:0.9rem">Përfshi mesvakt / snack ditor</div>
                  <div style="font-size:0.75rem;color:var(--muted)">Banane me arra, kos grek ose bruschetta (+350 kcal)</div>
                </div>
                <input id="chk-snacks" type="checkbox" ${cfg.snacks ? 'checked' : ''} style="width:22px;height:22px;accent-color:var(--primary)" />
              </label>
            </div>
          </div>
        </main>

        <div class="bottom-bar no-print">
          <div class="bottom-bar-inner">
            <button data-goto-step="2" class="btn btn-sec">← Kthehu</button>
            <button data-next-step="4" class="btn btn-primary">Preferencat &amp; Alergjitë →</button>
          </div>
        </div>
      `;
    }

    function renderStep4() {
      const cfg = state.cfg;
      const diets = getActiveDiets(cfg);
      const safeCount = RECIPES.filter(r => recipeEligible(r, cfg)).length;
      const stCount = getActiveStores(cfg).length;
      return `
        <main class="wizard-main">
          <div class="card">
            <span class="eyebrow">🛡️ Hapi 4 · Filtra Multi-Select &amp; Shijet</span>
            <h1 class="step-h1">Preferenca, alergji apo gjëra që nuk i hani?</h1>
            <p class="step-desc">Zgjidhni sa opsione të doni njëkohësisht (p.sh. <strong>Hallall + Jo pikante</strong>). Të gjitha recetat bëhen në <strong>≤45 min</strong>.</p>

            <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
              <span class="field-lbl" style="margin:0">Dieta &amp; Preferenca (multi-select · ${diets.length} zgjedhur)</span>
              ${diets.length ? `<button data-act="clearDiets" style="font-size:0.72rem;color:var(--muted);text-decoration:underline">Pastro</button>` : ''}
            </div>
            <div class="chips" style="margin-bottom:14px">
              ${DIET_PREFS.map(([id, lbl]) => {
                const on = diets.includes(id);
                return `<button data-toggle-diet="${id}" class="chip ${on ? 'active' : ''}">${on ? '✓ ' : ''}${lbl}</button>`;
              }).join('')}
            </div>

            <span class="field-lbl">Përjashto alergjenët (multi-select)</span>
            <div class="chips" style="margin-bottom:14px">
              ${ALLERGENS.map(([id, lbl]) => {
                const on = cfg.allergies.includes(id);
                return `<button data-alg="${id}" class="chip ${on ? 'danger' : ''}">${on ? '✕ ' : ''}Pa ${lbl}</button>`;
              }).join('')}
            </div>

            <span class="field-lbl">Ushqime që nuk i pëlqeni (multi-select)</span>
            <div class="input-row" style="margin-bottom:10px">
              <input id="inp-dislike" type="text" placeholder="p.sh. kërpudha, ullinj, patëllxhan..." class="input-box" style="height:44px;font-size:0.9rem" />
              <button data-act="addDislike" class="btn btn-sec" style="height:44px">Shto</button>
            </div>
            ${cfg.dislikes.length ? `
              <div class="chips" style="margin-bottom:10px">
                ${cfg.dislikes.map(d => `<span class="chip danger" style="display:inline-flex;align-items:center;gap:6px">Pa ${esc(d)} <button data-rm-dislike="${esc(d)}" style="color:#fff;font-weight:800;font-size:0.95rem">×</button></span>`).join('')}
              </div>
            ` : ''}
            <div class="chips" style="margin-bottom:12px">
              ${DISLIKE_SUGG.filter(s => !cfg.dislikes.some(d => norm(d) === norm(s))).slice(0, 8).map(s => `<button data-quick-dislike="${s}" class="chip" style="padding:5px 10px;font-size:0.74rem">+ ${s}</button>`).join('')}
            </div>

            <div class="info-box" style="margin-top:4px">
              ✅ <strong>${safeCount} receta</strong> përshtaten me filtrat tuaj · <strong>${stCount} ${stCount === 1 ? 'faturë marketi' : 'fatura marketesh'}</strong> gati.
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
      const diets = getActiveDiets(cfg);

      return `
        <header class="top-bar no-print">
          <div class="top-bar-inner">
            <div class="top-row">
              <div class="brand">
                <div class="brand-icon">T</div>
                <div style="min-width:0">
                  <div class="brand-title">${loc.flag} ${esc(loc.city)}</div>
                  <div class="brand-sub mono">${cfg.days}d · ${activeStores.length} ${activeStores.length === 1 ? 'market' : 'markete'} · ${plan.avgKcal} kcal</div>
                </div>
              </div>
              <div class="top-actions">
                <button data-act="shareWa" class="btn btn-wa btn-sm" style="padding:0 9px;font-size:0.75rem">📲 WA</button>
                <button data-act="regen" class="btn-icon" style="background:var(--primary-soft);border-color:var(--primary);color:var(--primary-ink);font-weight:900" aria-label="Rifresko planin" title="Rifresko planin">↻</button>
                <button data-goto-step="1" class="btn-icon" aria-label="Ndrysho parametrat" title="Ndrysho">⚙️</button>
                <button data-act="toggleTheme" class="btn-icon" aria-label="Ndërro temën">${state.theme === 'dark' ? '☀️' : '🌙'}</button>
              </div>
            </div>
          </div>
        </header>

        <main class="plan-main">
          <!-- Shiriti i parametrave -->
          <div class="step-pills no-print">
            <button data-goto-step="1" class="pill-mini">💰 Buxheti: <strong class="mono">${fmtMoney(cfg.budget, cur)}</strong></button>
            <button data-goto-step="2" class="pill-mini"><strong>${getActiveCuisines(cfg).map(id => { const c = CUISINE_STYLES.find(x => x.id === id); return c ? `${c.icon} ${c.id === 'traditional' ? 'Tradicionale' : c.id === 'mediterranean' ? 'Mesdhetare' : 'Mix'}` : ''; }).join(' · ')}</strong></button>
            <button data-goto-step="3" class="pill-mini">🗓️ <strong>${cfg.days}d · ${cfg.household}p</strong></button>
            ${diets.includes('no_spicy') ? `<button data-goto-step="4" class="pill-mini" style="color:var(--primary-ink)">🌶️ Jo pikante</button>` : ''}
            ${diets.includes('halal') ? `<button data-goto-step="4" class="pill-mini" style="color:var(--primary-ink)">🥩 Hallall</button>` : ''}
            <span class="pill-mini" style="color:var(--cyan)">⏱️ ≤45 min</span>
            <span class="pill-mini" style="color:var(--primary-ink)">🔄 Auto: ${getNextFirstOfMonthLabel()}</span>
          </div>

          ${plan.warning ? `<div class="card" style="border-color:var(--danger);color:var(--danger);font-size:0.88rem">${esc(plan.warning)}</div>` : ''}

          <!-- BENTO 1: Buxheti + Zgjedhja Multi-Market & Krahasimi -->
          <section class="summary-grid">
            <div class="card" style="padding:16px 18px">
              <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:8px">
                <div>
                  <div class="mono nowrap" style="font-size:1.65rem;font-weight:850;line-height:1.08">${fmtMoney(plan.shopTotal, cur)}</div>
                  <div style="font-size:0.74rem;color:var(--muted);margin-top:3px">Më e lira (${bestStore.short}) · buxheti ${fmtMoney(cfg.budget, cur)}</div>
                </div>
                <span class="status-badge nowrap" style="background:${over ? 'var(--danger)' : 'var(--primary)'}">${over ? 'Mbi buxhet' : 'Brenda buxhetit'}</span>
              </div>
              <div class="progress-track">
                <div class="progress-fill" style="width:${utilPct}%;background:${over ? 'var(--danger)' : 'linear-gradient(90deg,#10B981,#38BDF8)'}"></div>
              </div>
              <div class="metrics-3">
                <div><div style="color:var(--muted)">Mes. ditore</div><strong class="mono nowrap">${fmtMoney(plan.shopTotal / Math.max(1, days.length), cur)}</strong></div>
                <div><div style="color:var(--muted)">${remaining >= 0 ? 'Kursehet' : 'Tejkalim'}</div><strong class="mono nowrap" style="color:${remaining >= 0 ? 'var(--primary-ink)' : 'var(--danger)'}">${fmtMoney(Math.abs(remaining), cur)}</strong></div>
                <div><div style="color:var(--muted)">Energjia/p</div><strong class="mono nowrap" style="color:var(--primary-ink)">${plan.avgKcal} kcal</strong></div>
              </div>
              ${over ? `
                <button data-act="optimizeBudget" class="btn-optimize no-print">⚡ Optimizoni për ${fmtMoney(cfg.budget, cur)}</button>
              ` : ''}
            </div>

            <div class="card" style="padding:16px 18px;display:flex;flex-direction:column;gap:10px">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
                <div>
                  <div style="font-weight:800;font-size:0.93rem">Zgjidh 1 ose më shumë Markete · ${esc(loc.city)}</div>
                  <div style="font-size:0.71rem;color:var(--muted)">Katalogë: <strong>bigmarket.al</strong> · <strong>shop.spar.al</strong> · <strong>conadalbania.al</strong></div>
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
                        <span style="font-size:0.74rem;font-weight:800;display:inline-flex;align-items:center;white-space:nowrap"><span class="store-dot" style="background:${c.color}"></span>${c.short}</span>
                        <span class="store-chk" style="width:17px;height:17px;font-size:0.65rem">${on ? '✓' : ''}</span>
                      </div>
                      <div style="display:flex;align-items:center;justify-content:space-between;gap:4px;flex-wrap:wrap">
                        <span class="cmp-price">${fmtMoney(c.total, cur)}</span>
                        ${c.isCheapest ? '<span class="cmp-best">Më lirë</span>' : ''}
                      </div>
                    </button>
                  `;
                }).join('')}
              </div>
            </div>
          </section>

          <!-- Tabet Kryesore Desktop (Rreshti 1: Navigimi Kryesor) -->
          <div class="no-print" style="display:flex;flex-direction:column;gap:8px">
            <div class="desktop-tabs" style="align-self:flex-start">
              <button data-tab="receipts" class="d-tab ${state.tab === 'receipts' ? 'active' : ''}">🧾 Faturat (${activeStores.length})</button>
              <button data-tab="groceries" class="d-tab ${state.tab === 'groceries' ? 'active' : ''}">🛒 Pazari (${groceries.length})</button>
              <button data-tab="schedule" class="d-tab ${state.tab === 'schedule' ? 'active' : ''}">📅 Orari (${days.length}d)</button>
              <button data-tab="fridge" class="d-tab ${state.tab === 'fridge' ? 'active' : ''}">🧊 Frigoriferi${state.fridge.size ? ` (${state.fridge.size})` : ''}</button>
              <button data-tab="insights" class="d-tab ${state.tab === 'insights' ? 'active' : ''}">📊 Analiza</button>
            </div>
            <!-- Rreshti 2 (i ndarë qartë!): Zgjedhja e Javës -->
            ${plan.totalWeeks > 1 && ((state.tab === 'schedule' && state.scheduleView === 'week') || ((state.tab === 'groceries' || state.tab === 'receipts') && effScope === 'week')) ? `
              <div class="week-nav-row" aria-label="Zgjedhja e javës">
                <span style="font-size:0.71rem;font-weight:800;text-transform:uppercase;letter-spacing:0.05em;color:var(--muted);white-space:nowrap;padding:0 4px">🗓️ Zgjidh Javën:</span>
                ${Array.from({ length: plan.totalWeeks }, (_, w) => {
                  const s = w * 7 + 1, e = Math.min((w + 1) * 7, days.length);
                  return `<button data-week="${w}" class="chip ${state.weekIdx === w ? 'active' : ''}" style="padding:5px 11px;font-size:0.75rem">Java ${w + 1} (D${s}–${e})</button>`;
                }).join('')}
              </div>
            ` : ''}
          </div>

          ${state.tab === 'receipts' ? renderReceiptsTab(plan, activeStores, weekArg, scopeLbl, cur, effScope) : ''}
          ${state.tab === 'groceries' ? renderGroceries(groceries, effScope, cur, plan, scopeLbl, bestStore) : ''}
          ${state.tab === 'schedule' ? renderSchedule(plan, weekDays, weekCost, cur) : ''}
          ${state.tab === 'fridge' ? renderFridgeTab(plan, cur) : ''}
          ${state.tab === 'insights' ? renderInsights(plan, fullGroceries, cur, bestStore) : ''}
        </main>

        <!-- SHIRITI FIKS POSHTË NË CELULAR (5 TABE) -->
        <nav class="mobile-nav no-print" aria-label="Navigimi në celular">
          <button data-tab="receipts" class="m-nav-btn ${state.tab === 'receipts' ? 'active' : ''}">
            <span class="m-nav-ico">🧾</span><span>Faturat</span>
          </button>
          <button data-tab="groceries" class="m-nav-btn ${state.tab === 'groceries' ? 'active' : ''}">
            <span class="m-nav-ico">🛒</span><span>Pazari</span>
          </button>
          <button data-tab="schedule" class="m-nav-btn ${state.tab === 'schedule' ? 'active' : ''}">
            <span class="m-nav-ico">📅</span><span>Orari</span>
          </button>
          <button data-tab="fridge" class="m-nav-btn ${state.tab === 'fridge' ? 'active' : ''}">
            <span class="m-nav-ico">🧊</span><span>Frigo</span>
          </button>
          <button data-tab="insights" class="m-nav-btn ${state.tab === 'insights' ? 'active' : ''}">
            <span class="m-nav-ico">📊</span><span>Analiza</span>
          </button>
        </nav>
      `;
    }

    function renderReceiptsTab(plan, activeStores, weekArg, scopeLbl, cur, effScope) {
      const cfg = state.cfg;
      const multi = activeStores.length > 1;
      const showFreshMode = plan.days.length > 4;
      let mode = state.receiptMode;
      if (mode === 'split' && !multi) mode = 'full';
      if (mode === 'fresh' && !showFreshMode) mode = 'full';

      const fullReceipts = buildFullStoreReceipts(plan.days, plan.loc, cur, cfg.household, weekArg, state.pantry, state.overrides, activeStores, cfg.consolidate);
      const splitData = multi ? buildSplitStoreReceipts(plan.days, plan.loc, cur, cfg.household, weekArg, state.pantry, state.overrides, activeStores, cfg.consolidate) : null;
      const freshStoreId = plan.bestStoreId || activeStores[0];
      const freshTrips = showFreshMode ? buildFreshnessTrips(plan.days, plan.loc, cur, cfg.household, state.pantry, state.overrides, freshStoreId, cfg.consolidate) : [];

      const receipts = mode === 'split' && splitData ? splitData.receipts : (mode === 'fresh' ? freshTrips : fullReceipts);
      const cheapestSingle = fullReceipts[0]?.total || 0;
      const splitSavings = splitData ? roundCur(cheapestSingle - splitData.totalOptimized, cur) : 0;
      const freshPerishCount = (fullReceipts[0]?.items || []).filter(i => i.expiresBeforeEnd).length;

      return `
        <div class="card no-print" style="padding:14px 16px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px">
          <div>
            <div style="font-weight:850;font-size:0.95rem">🧾 Faturat e Blerjes · ${mode === 'fresh' ? `${plan.days.length} ditë` : scopeLbl} (${cfg.household} ${cfg.household === 1 ? 'person' : 'persona'})</div>
            <div style="font-size:0.75rem;color:var(--muted)">
              ${mode === 'fresh'
                ? `Ndaje blerjen në <strong>${freshTrips.length} ndalesa freskie</strong> te <strong>${AL_STORES[freshStoreId].short}</strong> që bananet, mishi &amp; perimet të mos prishen!`
                : multi
                  ? (mode === 'full'
                      ? `Fatura e plotë (përafruar lart në kg/L) për secilin prej <strong>${activeStores.length} marketeve</strong>.`
                      : `Çdo artikull shkon te marketi më i lirë · Totali: <strong class="mono nowrap" style="color:var(--primary-ink)">${fmtMoney(splitData.totalOptimized, cur)}</strong>${splitSavings > 0 ? ` (kursen ${fmtMoney(splitSavings, cur)})` : ''}`)
                  : `Fatura e plotë (përafruar lart në kg/L) për <strong>${AL_STORES[activeStores[0]].name}</strong>.`}
            </div>
          </div>
          <div class="chips">
            <button data-rmode="full" class="chip ${mode === 'full' ? 'active' : ''}" style="padding:6px 11px;font-size:0.74rem">🧾 Faturë e Plotë (${activeStores.length})</button>
            ${multi ? `<button data-rmode="split" class="chip ${mode === 'split' ? 'active' : ''}" style="padding:6px 11px;font-size:0.74rem">⚡ Ndarë (Më lirë)</button>` : ''}
            ${showFreshMode ? `<button data-rmode="fresh" class="chip ${mode === 'fresh' ? 'amber' : ''}" style="padding:6px 11px;font-size:0.74rem">🍌 Sipas Skadencës (${freshTrips.length})</button>` : ''}
            ${plan.days.length > 7 && mode !== 'fresh' ? `
              <button data-gscope="week" class="chip ${effScope === 'week' ? 'cyan' : ''}" style="padding:6px 10px;font-size:0.73rem">Java ${state.weekIdx + 1}</button>
              <button data-gscope="all" class="chip ${effScope === 'all' ? 'cyan' : ''}" style="padding:6px 10px;font-size:0.73rem">Gjithë ${plan.days.length}d</button>
            ` : ''}
          </div>
        </div>

        ${mode !== 'fresh' && freshPerishCount > 0 ? `
          <div class="info-box no-print" style="margin-top:0;display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap;border-color:color-mix(in srgb, var(--amber) 35%, transparent)">
            <span>⏱️ <strong>${freshPerishCount} ${freshPerishCount === 1 ? 'produkt i freskët' : 'produkte të freskëta'}</strong> (p.sh. mish, banane, perime, qumësht) prishen brenda 2–5 ditësh — mos i bli të gjitha njëherësh!</span>
            ${showFreshMode ? `<button data-rmode="fresh" class="chip amber" style="padding:4px 10px;font-size:0.72rem">Shiko Kalendarin e Skadencës →</button>` : ''}
          </div>
        ` : ''}

        <div class="receipts-grid">
          ${receipts.map((rec, idx) => {
            const actionKey = rec.mode === 'fresh' ? `${rec.storeId}:fresh:${idx}` : `${rec.storeId}:${rec.mode}`;
            return `
            <article class="receipt-card">
              <div class="receipt-accent" style="background:${rec.store.color}"></div>
              <header class="receipt-head">
                <div style="min-width:0">
                  <div style="display:flex;align-items:center;gap:6px;flex-wrap:wrap">
                    <strong style="font-size:1.02rem;font-weight:850">${rec.mode === 'fresh' ? `Blerja #${rec.tripNum} · Dita ${rec.dayStart}` : rec.store.name}</strong>
                    ${rec.isCheapest ? '<span class="cmp-best">Fatura më e lirë</span>' : ''}
                    ${rec.mode === 'split' ? `<span class="cmp-best" style="background:var(--cyan);color:#041319">Ndalesa #${idx + 1}</span>` : ''}
                    ${rec.mode === 'fresh' ? `<span class="cmp-best" style="background:var(--amber);color:#041319">D${rec.dayStart}–D${rec.dayEnd} · ${rec.store.short}</span>` : ''}
                  </div>
                  <div class="receipt-meta">📍 ${esc(plan.loc.city)} · ${rec.items.length} ${rec.items.length === 1 ? 'artikull' : 'artikuj'} · ${rec.mode === 'fresh' ? (rec.isInitial ? 'Baza + të freskëta' : 'Rifurnizim të freskëta') : scopeLbl}</div>
                  <div style="margin-top:4px">
                    <a href="${rec.store.web}" target="_blank" rel="noopener" class="store-web-link">🌐 ${rec.store.domain} ↗</a>
                  </div>
                </div>
                <div style="text-align:right;flex-shrink:0">
                  <div class="mono nowrap" style="font-size:1.18rem;font-weight:900;color:var(--primary-ink)">${fmtMoney(rec.total, cur)}</div>
                  ${rec.mode === 'full' && rec.diffFromBest > 0 ? `<div class="mono nowrap" style="font-size:0.69rem;color:var(--amber)">+${fmtMoney(rec.diffFromBest, cur)}</div>` : ''}
                </div>
              </header>

              <div class="receipt-body">
                ${rec.items.map(it => `
                  <div class="receipt-line">
                    <div style="min-width:0;padding-right:6px">
                      <div style="font-weight:750;color:var(--ink)">${esc(it.name)} <span class="mono nowrap" style="color:var(--primary-ink);font-size:0.8rem">· ${it.qty}</span></div>
                      ${it.brand ? `<div class="brand-tag">${esc(it.brand)}</div>` : ''}
                      <div class="unit-tag">${it.qty} × ${fmtMoney(it.avgUnit, cur)}${it.unitLbl}${it.exactNote ? ` (${esc(it.exactNote)})` : ''}${it.breakdown ? ` · ${esc(it.breakdown)}` : ''}</div>
                      ${rec.mode !== 'fresh' && it.freshAdvice ? `<div class="shelf-pill ${it.shelf <= 3 ? 'urgent' : ''}">${esc(it.freshAdvice)}</div>` : ''}
                      ${rec.mode === 'fresh' && it.shelf <= 5 ? `<div class="shelf-pill">⏱️ Mbaje max ${it.shelf} ditë</div>` : ''}
                    </div>
                    <strong class="mono nowrap" style="font-size:0.84rem;flex-shrink:0">${fmtMoney(it.eff, cur)}</strong>
                  </div>
                `).join('')}
              </div>

              <footer class="receipt-foot">
                <div class="receipt-total-row">
                  <span>TOTALI (${rec.mode === 'fresh' ? `D${rec.dayStart}–D${rec.dayEnd}` : rec.store.short})</span>
                  <span class="mono nowrap" style="color:var(--primary-ink)">${fmtMoney(rec.total, cur)}</span>
                </div>
                <div class="receipt-actions-3 no-print">
                  <button data-wa-receipt="${actionKey}" class="btn btn-wa btn-sm">📲 WhatsApp</button>
                  <button data-notes-receipt="${actionKey}" class="btn btn-notes btn-sm">📝 Notes</button>
                  <button data-copy-receipt="${actionKey}" class="btn btn-sec btn-sm">📋 Kopjo</button>
                </div>
                <div style="font-size:0.68rem;color:var(--muted);text-align:center">
                  🔄 Përditësim automatik: <strong>${getNextFirstOfMonthLabel()}</strong> · Çmimet ${esc(LIVE_PRICES.monthLabel || 'Dhjetor 2026')}
                </div>
              </footer>
            </article>
          `; }).join('')}
        </div>
      `;
    }

    function renderSchedule(plan, weekDays, weekCost, cur) {
      const days = plan.days;
      const safeTodayIdx = Math.min(Math.max(0, state.todayDayIdx), Math.max(0, days.length - 1));
      const todayDay = days[safeTodayIdx] || days[0];
      const activeSlots = todayDay ? ['breakfast', 'lunch', 'snack', 'dinner'].filter(t => todayDay.meals[t]) : [];
      const cookedCount = activeSlots.filter(t => state.cooked.has(`${todayDay.dayIndex}:${t}`)).length;
      const cookedPct = activeSlots.length ? Math.round((cookedCount / activeSlots.length) * 100) : 0;
      const tonightSlot = todayDay?.meals?.dinner || todayDay?.meals?.lunch || null;

      return `
        <!-- Shiriti i pamjes: "✨ Sot" kundrejt "📅 Gjithë Java" -->
        <div class="card no-print" style="padding:12px 15px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px">
          <div class="chips">
            <button data-sview="today" class="chip ${state.scheduleView === 'today' ? 'active' : ''}" style="padding:6px 12px;font-size:0.78rem">✨ Sot (Dita ${todayDay ? todayDay.dayNum : 1})</button>
            <button data-sview="week" class="chip ${state.scheduleView === 'week' ? 'active' : ''}" style="padding:6px 12px;font-size:0.78rem">📅 Gjithë Java ${state.weekIdx + 1}</button>
          </div>
          <div style="display:flex;gap:7px">
            <button data-tab="fridge" class="btn btn-sec btn-sm">🧊 Frigoriferi</button>
            <button data-act="regenWeek" class="btn btn-sec btn-sm">↻ Përziej</button>
          </div>
        </div>

        ${todayDay && state.scheduleView === 'today' ? `
          <!-- KARTA "SOT" (YouCook Style): Fillo Gatimin + Timer + Kujtues + E gatova! -->
          <section class="today-card">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:10px;flex-wrap:wrap">
              <div>
                <span class="eyebrow">✨ Sot · Dita ${todayDay.dayNum} nga ${days.length} (${todayDay.label})</span>
                <div style="font-size:1.12rem;font-weight:850;margin-top:2px">
                  ${cookedCount}/${activeSlots.length} vakte të gatuara · <span class="mono nowrap" style="color:var(--primary-ink)">${todayDay.kcal} kcal</span>
                </div>
              </div>
              <div style="display:flex;align-items:center;gap:6px" class="no-print">
                <button data-today-nav="-1" class="btn-icon" aria-label="Dita e kaluar" ${safeTodayIdx === 0 ? 'disabled style="opacity:0.35"' : ''}>←</button>
                <span class="mono nowrap" style="font-size:0.78rem;font-weight:800;padding:0 4px">D${todayDay.dayNum}/${days.length}</span>
                <button data-today-nav="1" class="btn-icon" aria-label="Dita tjetër" ${safeTodayIdx >= days.length - 1 ? 'disabled style="opacity:0.35"' : ''}>→</button>
              </div>
            </div>

            <div class="progress-track" style="margin:0">
              <div class="progress-fill" style="width:${cookedPct}%;background:linear-gradient(90deg,#10B981,#38BDF8)"></div>
            </div>

            ${tonightSlot ? `
              <div class="no-print" style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:8px;padding:9px 12px;border-radius:14px;background:var(--surface-solid);border:1px solid var(--border)">
                <div style="display:flex;align-items:center;gap:7px;font-size:0.77rem">
                  <span>🔔</span>
                  <span><strong>Kujtues gatimi</strong> (30 min para):</span>
                  <input id="inp-rem-time" type="time" value="${esc(state.reminderTime)}" style="background:var(--subtle);border:1px solid var(--border-strong);border-radius:8px;padding:3px 7px;font-family:var(--font-mono);font-size:0.76rem;color:var(--ink)" />
                </div>
                <button data-remind-meal="${todayDay.dayIndex}:${tonightSlot.type}" class="chip cyan" style="padding:5px 10px;font-size:0.72rem">📅 Shto në Kalendar (.ics)</button>
              </div>
            ` : ''}

            <div style="display:grid;grid-template-columns:1fr;gap:10px">
              ${activeSlots.map(t => {
                const slot = todayDay.meals[t];
                const r = RECIPE_MAP[slot.recipeId];
                if (!r) return '';
                const mult = slot.portionMult || 1;
                const kcalShow = Math.round(r.kcal * mult);
                const regLbl = REG_BADGE[r.reg] || '🌍 Globale';
                const cKey = `${todayDay.dayIndex}:${t}`;
                const isCooked = state.cooked.has(cKey);
                const isFav = state.favorites.has(r.id);
                return `
                  <div class="today-meal ${isCooked ? 'cooked' : ''}">
                    <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
                      <span class="meal-tag">${MEAL_NAMES[t]} · ${regLbl} · ⏱️ ${r.min} min</span>
                      <strong class="mono nowrap" style="font-size:0.84rem;color:var(--ink)">${fmtMoney(slot.cost, cur)}</strong>
                    </div>
                    <button data-recipe="${cKey}" class="meal-name" style="font-size:1.02rem">${esc(r.name)}</button>
                    <div style="font-size:0.76rem;color:var(--muted)">
                      ${kcalShow} kcal · ${Math.round(r.p * mult)}g proteina · ${r.steps.length} hapa gatimi${state.ratings[r.id] ? ` · ${'⭐'.repeat(state.ratings[r.id])}` : ''}
                    </div>
                    <div style="display:flex;flex-wrap:wrap;align-items:center;gap:7px;margin-top:2px" class="no-print">
                      <button data-start-cook="${cKey}" class="btn btn-primary btn-sm" style="height:32px;font-size:0.74rem">🔥 Fillo Gatimin</button>
                      <button data-toggle-cooked="${cKey}" class="cooked-btn ${isCooked ? 'done' : ''}">${isCooked ? '✓ E gatova!' : '○ E gatova'}</button>
                      <button data-recipe="${cKey}" class="btn btn-sec btn-sm" style="height:32px;font-size:0.73rem">📖 Receta</button>
                      <button data-toggle-fav="${r.id}" class="heart-btn ${isFav ? 'on' : ''}" aria-label="Ruaj te të preferuarat" title="E preferuar">${isFav ? '❤️' : '🤍'}</button>
                      <button data-swap="${cKey}" class="btn btn-sec btn-sm" style="height:32px;font-size:0.73rem">Ndërro</button>
                    </div>
                  </div>
                `;
              }).join('')}
            </div>
          </section>
        ` : `
          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;font-size:0.8rem;color:var(--muted)">
            <span><strong>Java ${state.weekIdx + 1}</strong> · <strong class="mono nowrap" style="color:var(--ink)">${fmtMoney(weekCost, cur)}</strong> · Të gjitha vaktet <strong>≤45 min</strong></span>
            <span>Prek gatimin për hapat e recetës ose Cook Mode</span>
          </div>
          <div class="days-grid">
            ${weekDays.map(d => `
              <article class="day-card">
                <header class="day-head ${d.isSun ? 'sun' : ''}">
                  <div>
                    <strong>Dita ${d.dayNum}</strong>
                    <span style="font-size:0.74rem;color:var(--muted);text-transform:uppercase;margin-left:5px">${d.label}${d.isSun ? ' · E Diel' : ''}</span>
                    ${d.dayIndex === safeTodayIdx ? `<span class="cmp-best" style="margin-left:6px">Sot</span>` : ''}
                  </div>
                  <div class="mono nowrap" style="font-size:0.8rem"><span style="color:var(--primary-ink);font-weight:750;margin-right:8px">${d.kcal} kcal</span><strong>${fmtMoney(d.cost, cur)}</strong></div>
                </header>
                ${['breakfast', 'lunch', 'snack', 'dinner'].map(t => {
                  const slot = d.meals[t];
                  if (!slot) return '';
                  const r = RECIPE_MAP[slot.recipeId];
                  if (!r) return '';
                  const mult = slot.portionMult || 1;
                  const kcalShow = Math.round(r.kcal * mult);
                  const regLbl = REG_BADGE[r.reg] || '🌍 Globale';
                  const cKey = `${d.dayIndex}:${t}`;
                  const isCooked = state.cooked.has(cKey);
                  return `
                    <div class="meal-item" style="${isCooked ? 'opacity:0.65' : ''}">
                      <div class="meal-top">
                        <span class="meal-tag">${MEAL_NAMES[t]} · ${regLbl}</span>
                        <div style="display:flex;gap:5px" class="no-print">
                          <button data-start-cook="${cKey}" class="btn btn-sm" style="height:26px;padding:0 7px;font-size:0.7rem;background:var(--primary-soft);color:var(--primary-ink);border:1px solid color-mix(in srgb,var(--primary) 35%,transparent)">🔥 Gatuaj</button>
                          <button data-toggle-cooked="${cKey}" class="btn btn-sm" style="height:26px;padding:0 7px;font-size:0.7rem;border:1px solid var(--border);background:${isCooked ? 'var(--primary)' : 'var(--subtle)'};color:${isCooked ? '#04150E' : 'var(--muted)'}">${isCooked ? '✓' : '○'}</button>
                          <button data-swap="${cKey}" class="btn btn-sm" style="height:26px;padding:0 7px;font-size:0.7rem;border:1px solid var(--border);background:var(--subtle);color:var(--muted)">Ndërro</button>
                        </div>
                      </div>
                      <button data-recipe="${cKey}" class="meal-name" style="${isCooked ? 'text-decoration:line-through' : ''}">${esc(r.name)}</button>
                      <div class="meal-foot">
                        <span>⏱️ ${r.min} min · ${kcalShow} kcal · ${Math.round(r.p * mult)}g prot.${r.spicy ? ' · 🌶️ Pikante' : ''}</span>
                        <strong class="mono nowrap" style="color:var(--ink)">${fmtMoney(slot.cost, cur)}</strong>
                      </div>
                    </div>
                  `;
                }).join('')}
              </article>
            `).join('')}
          </div>
        `}
      `;
    }

    // ==================== YOUCOOK TAB: "🧊 ÇFARË KE NË FRIGORIFER?" ====================
    function renderFridgeTab(plan, cur) {
      const allResults = scoreFridgeRecipes(state.fridge, state.pantry, state.cfg, 'all', state.fridgeQuery);
      const results = state.fridgeFilter === 'all' ? allResults : scoreFridgeRecipes(state.fridge, state.pantry, state.cfg, state.fridgeFilter, state.fridgeQuery);
      const favCount = state.favorites.size;
      const stId = plan.bestStoreId || getPrimaryStore(state.cfg);

      return `
        <section class="fridge-hero no-print">
          <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:10px;flex-wrap:wrap">
            <div>
              <span class="eyebrow" style="color:var(--cyan)">🧊 YouCook · Frigoriferi im</span>
              <h2 style="margin:4px 0 3px;font-size:1.22rem;font-weight:850">Çfarë mund të gatuaj sot me ç'kam në shtëpi?</h2>
              <div style="font-size:0.78rem;color:var(--muted)">Zgjidh përbërësit, shkruaji ose thuaji me zë — gjejmë recetën ideale <strong>≤45 min</strong> me hapa &amp; timer live.</div>
            </div>
            ${state.fridge.size ? `<button data-act="clearFridge" class="chip danger" style="padding:5px 10px;font-size:0.72rem">Pastro (${state.fridge.size})</button>` : ''}
          </div>

          <div class="input-row">
            <input id="inp-fridge-q" type="text" value="${esc(state.fridgeQuery)}" placeholder="Shkruaj p.sh. pulë, makarona, vezë, mozzarella..." class="input-box" style="height:44px;font-size:0.88rem" />
            <button data-act="voiceFridge" class="mic-btn ${state.voiceListening ? 'listening' : ''}" title="Thuaj përbërësit me zë">${state.voiceListening ? '🔴 Po dëgjoj...' : '🎤 Me zë'}</button>
          </div>

          <div class="fridge-grid">
            ${FRIDGE_PICKER_ITEMS.map(([id, lbl]) => {
              const on = state.fridge.has(id);
              return `<button data-toggle-fridge="${id}" class="fridge-pill ${on ? 'picked' : ''}">${on ? '✓ ' : ''}${lbl}</button>`;
            }).join('')}
          </div>

          <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:8px;padding-top:4px;border-top:1px dashed var(--border)">
            <div class="chips">
              <button data-ffilter="all" class="chip ${state.fridgeFilter === 'all' ? 'active' : ''}" style="padding:5px 11px;font-size:0.74rem">Të gjitha (${allResults.length})</button>
              <button data-ffilter="favorites" class="chip ${state.fridgeFilter === 'favorites' ? 'active' : ''}" style="padding:5px 11px;font-size:0.74rem">❤️ Të preferuarat (${favCount})</button>
              <button data-ffilter="quick20" class="chip ${state.fridgeFilter === 'quick20' ? 'active' : ''}" style="padding:5px 11px;font-size:0.74rem">⚡ Super të shpejta (≤20m)</button>
            </div>
            ${state.fridge.size ? `<span style="font-size:0.74rem;color:var(--primary-ink);font-weight:750">✓ ${state.fridge.size} përbërës në frigorifer</span>` : ''}
          </div>
        </section>

        ${!results.length ? `
          <div class="card" style="text-align:center;padding:26px 18px;color:var(--muted)">
            ${state.fridgeFilter === 'favorites'
              ? 'Nuk ke shënuar ende receta të preferuara. Prek ❤️ te çdo recetë që të pëlqen!'
              : 'Asnjë recetë nuk u gjet për këtë kërkim. Provo të fshish filtrin ose zgjidh përbërës të tjerë.'}
          </div>
        ` : `
          <div class="match-grid">
            ${results.slice(0, 18).map(({ r, missing, pct, isFav }) => {
              const cost = recipeCost(r, plan.loc, cur, state.cfg.household, stId, 1);
              const ready = state.fridge.size > 0 && missing.length === 0;
              return `
                <article class="match-card">
                  <div style="display:flex;justify-content:space-between;align-items:flex-start;gap:8px">
                    <div>
                      <div class="meal-tag">${REG_BADGE[r.reg] || '🌍 Globale'} · ⏱️ ${r.min} min · ${r.kcal} kcal</div>
                      <h3 style="margin:3px 0 0;font-size:1rem;font-weight:800;line-height:1.25">${esc(r.name)}</h3>
                    </div>
                    <div style="display:flex;align-items:center;gap:6px;flex-shrink:0">
                      ${state.fridge.size > 0 ? `<span class="match-pct ${ready ? 'ready' : 'near'}">${ready ? '🟢 100% Gati!' : `${pct}% përputhje`}</span>` : ''}
                      <button data-toggle-fav="${r.id}" class="heart-btn ${isFav ? 'on' : ''}" aria-label="Ruaj te të preferuarat">${isFav ? '❤️' : '🤍'}</button>
                    </div>
                  </div>
                  <div style="font-size:0.77rem;color:var(--muted)">${esc(r.note)}</div>
                  <div style="font-size:0.74rem;color:var(--ink-2)">
                    ${state.fridge.size > 0
                      ? (missing.length === 0
                          ? '<span style="color:var(--primary-ink);font-weight:750">✓ I ke të gjithë përbërësit kryesorë në shtëpi!</span>'
                          : `<span style="color:var(--amber)">Mungojnë (${missing.length}):</span> ${missing.slice(0, 4).map(id => esc(INGREDIENTS[id]?.name || id)).join(', ')}${missing.length > 4 ? '…' : ''}`)
                      : `<span>Përbërësit: ${r.ing.slice(0, 5).map(([id]) => esc(INGREDIENTS[id]?.name || id)).join(', ')}</span>`}
                  </div>
                  <div style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:7px;padding-top:6px;border-top:1px dashed var(--border)">
                    <div style="display:flex;flex-wrap:wrap;gap:6px">
                      <button data-start-cook-id="${r.id}" class="btn btn-primary btn-sm" style="height:32px;font-size:0.74rem">🔥 Fillo Gatimin</button>
                      <button data-open-recipe-id="${r.id}" class="btn btn-sec btn-sm" style="height:32px;font-size:0.73rem">📖 Receta &amp; Shefi</button>
                      <button data-assign-today="${r.id}" class="btn btn-sec btn-sm" style="height:32px;font-size:0.73rem">+ Te Sot</button>
                    </div>
                    <strong class="mono nowrap" style="font-size:0.82rem;color:var(--primary-ink)">${fmtMoney(cost, cur)}</strong>
                  </div>
                </article>
              `;
            }).join('')}
          </div>
        `}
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
      const pantryQuickItems = groceries.filter(it => PANTRY_STAPLE_IDS.includes(it.id) || PANTRY_STAPLE_IDS.includes(it.rawId) || it.aisle === 'pantry');

      return `
        <div class="card no-print" style="padding:13px 15px;display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:10px">
          <div>
            <div style="font-weight:800;font-size:0.92rem">📦 Pazari i Përmbledhur · ${scopeLbl}</div>
            <div style="font-size:0.75rem;color:var(--muted)">${effScope === 'week' ? `Gati për blerjen e <strong>Javës ${state.weekIdx + 1}</strong>` : `Gjithë ${plan.days.length} ditët`} · Përafruar në kg/L (${st.short})</div>
          </div>
          <div class="chips">
            ${plan.days.length > 7 ? `
              <button data-gscope="week" class="chip ${effScope === 'week' ? 'active' : ''}" style="padding:6px 11px;font-size:0.75rem">Java ${state.weekIdx + 1}</button>
              <button data-gscope="all" class="chip ${effScope === 'all' ? 'cyan' : ''}" style="padding:6px 11px;font-size:0.75rem">Gjithë ${plan.days.length}d</button>
            ` : ''}
            <button data-act="toggleConsolidate" class="chip ${state.cfg.consolidate ? 'cyan' : ''}" style="padding:6px 11px;font-size:0.75rem">${state.cfg.consolidate ? '✓ Grupuar (kg)' : 'Ndarë sipas prerjes'}</button>
          </div>
        </div>

        ${pantryQuickItems.length ? `
          <!-- QILARI IM: "E kam në shtëpi" me 1 klikim! -->
          <div class="pantry-card no-print">
            <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
              <div>
                <div style="font-weight:800;font-size:0.86rem">🏠 E kam në shtëpi (Qilari im)</div>
                <div style="font-size:0.72rem;color:var(--muted)">Prek produktet që i ke tashmë (vaj, erëza, oriz, kripë...) për t'i hequr menjëherë nga fatura${savedAmt > 0 ? ` · <strong style="color:var(--primary-ink)">Kursyer -${fmtMoney(savedAmt, cur)}</strong>` : ''}.</div>
              </div>
              <button data-act="markCorePantry" class="chip cyan" style="padding:5px 10px;font-size:0.72rem">✓ Shëno Qilarin Bazë</button>
            </div>
            <div class="chips">
              ${pantryQuickItems.slice(0, 12).map(it => `
                <button data-quick-pantry="${it.id}" class="chip ${it.inPantry ? 'active' : ''}" style="padding:5px 10px;font-size:0.74rem">${it.inPantry ? '✓ ' : '+ '}${esc(it.name)}</button>
              `).join('')}
            </div>
          </div>
        ` : ''}

        <div class="groc-layout">
          <div>
            ${Array.from(byAisle.entries()).map(([aisle, items]) => {
              const sub = items.reduce((s, i) => s + i.eff, 0);
              return `
                <div class="aisle-card">
                  <div class="aisle-head">
                    <strong style="font-size:0.9rem">${AISLES[aisle].label}</strong>
                    <span class="mono nowrap" style="font-size:0.76rem;color:var(--muted)">${items.length} ${items.length === 1 ? 'artikull' : 'artikuj'} · ${fmtMoney(sub, cur)}</span>
                  </div>
                  ${items.map(it => `
                    <div class="groc-row ${it.inPantry ? 'done' : ''}">
                      <label style="display:flex;align-items:flex-start;gap:10px;flex:1;min-width:185px;cursor:pointer">
                        <input type="checkbox" data-pantry="${it.id}" ${it.inPantry ? 'checked' : ''} style="width:19px;height:19px;margin-top:2px;accent-color:var(--primary)" />
                        <div>
                          <div class="groc-title" style="font-weight:750;font-size:0.92rem">${esc(it.name)}</div>
                          ${it.brand ? `<div class="brand-tag">${esc(it.brand)}</div>` : ''}
                          <div style="font-size:0.73rem;color:var(--muted)">
                            <strong>${it.mealCount} ${it.mealCount === 1 ? 'vakt' : 'vakte'}</strong> (${it.dayCount} ${it.dayCount === 1 ? 'ditë' : 'ditë'}) · <span class="unit-tag">${fmtMoney(it.avgUnit, cur)}${it.unitLbl}${it.exactNote ? ` · ${esc(it.exactNote)}` : ''}</span>
                          </div>
                          ${it.breakdown ? `<span class="sub-breakdown">${esc(it.breakdown)}</span>` : ''}
                          ${it.freshAdvice ? `<div><span class="shelf-pill ${it.shelf <= 3 ? 'urgent' : ''}">${esc(it.freshAdvice)}</span></div>` : ''}
                        </div>
                      </label>
                      <div style="display:flex;align-items:center;gap:8px">
                        <span class="qty-pill nowrap">${it.qty}</span>
                        ${state.editingIng === it.id ? `
                          <input id="inp-price-edit" type="number" inputmode="decimal" min="0" step="any" value="${(it.custom ?? it.est).toFixed(cur.dec)}" style="width:74px;height:32px;padding:0 7px;border-radius:9px;border:1px solid var(--primary);background:var(--bg);font-family:var(--font-mono);font-size:0.8rem" />
                          <button data-save-price="${it.id}" class="btn btn-primary btn-sm">Ruaj</button>
                        ` : `
                          <strong class="mono nowrap" style="font-size:0.86rem;min-width:64px;text-align:right">${it.inPantry ? '🏠 Në shtëpi' : fmtMoney(it.eff, cur)}</strong>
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
              <h3 style="margin:0;font-size:1rem;font-weight:800">Shporta (${scopeLbl}) · ${st.short}</h3>
              ${checked || Object.keys(state.overrides).length ? `<button data-act="resetGroceries" style="font-size:0.75rem;color:var(--muted);text-decoration:underline">Rivendos</button>` : ''}
            </div>
            <div style="display:flex;justify-content:space-between;font-size:0.84rem;color:var(--ink-2)"><span>Artikuj të përmbledhur</span><span class="mono">${groceries.length}</span></div>
            <div style="display:flex;justify-content:space-between;font-size:0.84rem;color:var(--ink-2)"><span>E kam në shtëpi (Qilari)</span><span class="mono">${checked}</span></div>
            <div style="display:flex;justify-content:space-between;font-size:0.84rem;color:var(--ink-2)"><span>Vlerësimi ${st.short}</span><span class="mono nowrap">${fmtMoney(rawTotal, cur)}</span></div>
            ${savedAmt > 0 ? `<div style="display:flex;justify-content:space-between;font-size:0.84rem;color:var(--primary-ink)"><span>Kursyer nga Qilari</span><span class="mono nowrap">-${fmtMoney(savedAmt, cur)}</span></div>` : ''}
            <div style="display:flex;justify-content:space-between;padding-top:10px;border-top:1px solid var(--border);font-weight:850;font-size:1.05rem"><span>Totali</span><span class="mono nowrap" style="color:var(--primary-ink)">${fmtMoney(buyTotal, cur)}</span></div>
            <div style="display:flex;flex-direction:column;gap:8px;margin-top:6px" class="no-print">
              <button data-tab="receipts" class="btn btn-primary">🧾 Hap Faturat sipas Marketit</button>
              <button data-act="shareWa" class="btn btn-wa">📲 Dërgo në WhatsApp</button>
              <button data-act="notesList" class="btn btn-notes">📝 Shkarko te Notes (.txt)</button>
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
      const maxD = Math.max(...plan.days.map(d => d.cost), dailyTarget, 1);
      const cp = plan.cuisinePct || { albanian: 0, italian: 0, greek: 0, global: 0 };
      const unitTitle = cur.code === 'ALL' ? 'në Lekë' : `në ${cur.code}`;

      return `
        <section class="ins-grid">
          <div class="card" style="padding:18px">
            <h3 style="margin:0 0 4px;font-weight:800">Balanca e Kuzhinave</h3>
            <p style="margin:0 0 14px;font-size:0.8rem;color:var(--muted)">Të gjitha vaktet gatim <strong>≤45 min</strong> · ${plan.days.length} ditë</p>
            <div style="display:flex;flex-direction:column;gap:10px">
              ${[
                ['🇮🇹 Kuzhinë Italiane (Pasta & Pizza)', cp.italian, '#10B981'],
                ['🇦🇱 Tradicionale Shqiptare', cp.albanian, '#F43F5E'],
                ['🇬🇷 Kuzhinë Greke', cp.greek, '#38BDF8'],
                ['🌍 Shije Globale', cp.global, '#F59E0B']
              ].map(([lbl, pct, col]) => `
                <div>
                  <div style="display:flex;justify-content:space-between;font-size:0.82rem;margin-bottom:4px">
                    <span style="font-weight:700">${lbl}</span>
                    <span class="mono nowrap">${pct}%</span>
                  </div>
                  <div class="progress-track" style="margin:0"><div class="progress-fill" style="width:${Math.max(2, pct)}%;background:${col}"></div></div>
                </div>
              `).join('')}
            </div>
          </div>

          <div class="card" style="padding:18px">
            <h3 style="margin:0 0 4px;font-weight:800">Mesatarja Ditore Ushqyese</h3>
            <p style="margin:0 0 14px;font-size:0.8rem;color:var(--muted)">Për 1 person / ditë (garantuar &gt;2,000 kcal) · Auto: ${getNextFirstOfMonthLabel()}</p>
            <div class="grid-2" style="gap:10px">
              <div class="info-box" style="margin:0;text-align:center"><div class="mono" style="font-size:1.35rem;font-weight:850;color:var(--primary-ink)">${plan.avgKcal}</div><div>kcal / ditë ✓</div></div>
              <div class="info-box" style="margin:0;text-align:center"><div class="mono" style="font-size:1.35rem;font-weight:850;color:var(--cyan)">${plan.avgP}g</div><div>Proteina</div></div>
              <div class="info-box" style="margin:0;text-align:center"><div class="mono" style="font-size:1.35rem;font-weight:850;color:var(--ink)">${plan.avgC}g</div><div>Karbohidrate</div></div>
              <div class="info-box" style="margin:0;text-align:center"><div class="mono" style="font-size:1.35rem;font-weight:850;color:var(--amber)">${plan.avgF}g</div><div>Yndyrna</div></div>
            </div>
          </div>

          <div class="card" style="padding:18px">
            <h3 style="margin:0 0 4px;font-weight:800">Shpenzimet sipas Kategorisë</h3>
            <p style="margin:0 0 14px;font-size:0.8rem;color:var(--muted)">Përafruar në kg/L · ${esc(plan.loc.city)} (${st.name})</p>
            <div style="display:flex;flex-direction:column;gap:11px">
              ${rows.map(r => `
                <div>
                  <div style="display:flex;justify-content:space-between;font-size:0.82rem;margin-bottom:4px;gap:6px">
                    <span style="font-weight:700">${r.label}</span>
                    <span class="mono nowrap">${fmtMoney(r.val, cur)} (${Math.round(r.pct)}%)</span>
                  </div>
                  <div class="progress-track" style="margin:0"><div class="progress-fill" style="width:${Math.max(3, r.pct)}%;background:${AISLES[r.k].color}"></div></div>
                </div>
              `).join('')}
            </div>
            <button data-tab="groceries" class="btn btn-sec btn-sm no-print" style="margin-top:12px;width:100%">🏠 Shëno produktet e Qilarit që i ke në shtëpi →</button>
          </div>

          <div class="card" style="padding:18px">
            <div style="display:flex;flex-wrap:wrap;justify-content:space-between;align-items:baseline;gap:8px;margin-bottom:8px">
              <div>
                <h3 style="margin:0;font-weight:800">Ritmi Ditor i Shpenzimeve (${unitTitle})</h3>
                <div style="font-size:0.78rem;color:var(--muted)">E gjelbër = brenda objektivit ${fmtMoney(dailyTarget, cur)}/ditë</div>
              </div>
              <span class="mono nowrap" style="font-size:0.8rem;color:var(--muted)">Mes.: ${fmtMoney(plan.plannedTotal / Math.max(1, plan.days.length), cur)}/d</span>
            </div>
            <div class="daily-chart">
              ${plan.days.map(d => {
                // Lartësi fikse në piksel (0–106px) proporcionale 100% me vlerën d.cost / maxD (zero deformim nga tekstet!)
                const pxH = Math.max(8, Math.round((d.cost / maxD) * 106));
                const under = d.cost <= dailyTarget * 1.02;
                return `
                  <div class="bar-col">
                    <span class="bar-val">${fmtBarVal(d.cost, cur)}</span>
                    <div class="bar-track">
                      <div class="bar-stick" style="height:${pxH}px;background:${under ? 'var(--primary)' : 'var(--amber)'}"></div>
                    </div>
                    <span style="font-size:0.7rem;font-weight:700;white-space:nowrap">D${d.dayNum}</span>
                  </div>
                `;
              }).join('')}
            </div>
          </div>
        </section>
      `;
    }

    function openCookMode(recipeId, dayIndex, type, portionMult) {
      const r = RECIPE_MAP[recipeId];
      if (!r) return;
      const timers = {};
      r.steps.forEach((st, idx) => {
        const secs = extractStepSeconds(st);
        if (secs > 0) timers[idx] = { total: secs, left: secs, running: false, done: false };
      });
      state.recipeModal = null;
      state.swapModal = null;
      state.cookMode = {
        recipeId,
        dayIndex: dayIndex ?? null,
        type: type || null,
        portionMult: portionMult || 1,
        stepIdx: 0,
        checkedIngs: new Set(),
        timers
      };
      render();
    }

    function renderChefBox(r, compact) {
      const quickQs = getChefQuickQuestions(r);
      const history = state.chefHistory[r.id] || [];
      return `
        <div class="chef-box no-print">
          <div style="display:flex;justify-content:space-between;align-items:center;gap:6px">
            <strong style="font-size:0.84rem;color:var(--cyan)">🧑‍🍳 Pyet Shefin (Zëvendësime &amp; Këshilla)</strong>
            ${history.length ? `<button data-clear-chef="${r.id}" style="font-size:0.7rem;color:var(--muted);text-decoration:underline">Pastro</button>` : ''}
          </div>
          <div class="chips">
            ${quickQs.map(q => `<button data-ask-chef="${r.id}" data-chef-q="${esc(q)}" class="chip" style="padding:4px 9px;font-size:0.72rem">${esc(q)}</button>`).join('')}
          </div>
          ${!compact ? `
            <div class="input-row">
              <input id="inp-chef-q" type="text" placeholder="Pyet p.sh. 's'kam vezë', 'si ta ruaj?', 'pa bulmet'..." class="input-box" style="height:38px;font-size:0.82rem" />
              <button data-send-chef="${r.id}" class="btn btn-sec btn-sm" style="height:38px">Pyet</button>
            </div>
          ` : ''}
          ${history.slice(-2).map(item => `
            <div class="chef-bubble">
              <div style="font-size:0.72rem;color:var(--muted);margin-bottom:3px">Ti: <em>${esc(item.q)}</em></div>
              <div>${item.a}</div>
            </div>
          `).join('')}
        </div>
      `;
    }

    function renderRecipeModal(slot, plan, hh) {
      const r = RECIPE_MAP[slot.recipeId];
      if (!r) return '';
      const mult = slot.portionMult || 1;
      const st = AL_STORES[plan.bestStoreId] || AL_STORES.big_market;
      const isFav = state.favorites.has(r.id);
      const rating = state.ratings[r.id] || 0;
      const hasSlot = slot.dayIndex !== null && slot.dayIndex !== undefined && slot.type;
      const costShow = slot.cost ?? recipeCost(r, plan.loc, plan.cur, hh, st.id, mult);

      return `
        <div data-close-modal="1" class="modal-bg">
          <div class="modal-box">
            <div class="modal-head">
              <div style="min-width:0">
                <div class="meal-tag">${hasSlot ? `Dita ${slot.dayIndex + 1} · ${MEAL_NAMES[slot.type]} · ` : ''}${REG_BADGE[r.reg] || '🌍 Globale'}</div>
                <h2 style="margin:4px 0 0;font-size:1.2rem;font-weight:800">${esc(r.name)}</h2>
                <div style="display:flex;align-items:center;gap:10px;margin-top:6px" class="no-print">
                  <button data-toggle-fav="${r.id}" class="chip ${isFav ? 'danger' : ''}" style="padding:3px 9px;font-size:0.72rem">${isFav ? '❤️ E preferuar' : '🤍 Ruaj'}</button>
                  <div class="star-row" aria-label="Vlerëso recetën">
                    ${[1, 2, 3, 4, 5].map(n => `<button data-rate-recipe="${r.id}:${n}" class="star-btn ${n <= rating ? 'on' : ''}" title="${n} yje">⭐</button>`).join('')}
                  </div>
                </div>
              </div>
              <button data-act="closeModals" class="no-print" style="font-size:1.5rem;line-height:1;padding:2px 6px;color:var(--muted)">×</button>
            </div>
            <div class="modal-body">
              <div class="no-print" style="display:grid;grid-template-columns:1fr auto auto;gap:7px">
                <button data-start-cook-modal="1" class="btn btn-primary btn-sm" style="height:38px;font-size:0.82rem">🔥 Fillo Gatimin (Hapi pas Hapi)</button>
                <button data-print-recipe="1" class="btn btn-sec btn-sm" style="height:38px" title="Printo ose ruaj si PDF">🖨️ PDF</button>
                <button data-remind-recipe="${r.id}" class="btn btn-sec btn-sm" style="height:38px" title="Kujtues në Kalendar">🔔</button>
              </div>

              <div style="padding:10px 12px;border-radius:13px;background:var(--primary-soft);color:var(--primary-ink);font-size:0.8rem"><strong>Shënim:</strong> ${esc(r.note)}</div>
              <div class="mono" style="font-size:0.8rem;color:var(--muted)">⏱️ ${r.min} min · ${Math.round(r.kcal * mult)} kcal · ${Math.round(r.p * mult)}g P · ${Math.round(r.c * mult)}g K · ${Math.round(r.f * mult)}g Y · <strong style="color:var(--ink)">${fmtMoney(costShow, plan.cur)} (${st.short})</strong></div>
              <div>
                <h3 style="margin:0 0 8px;font-size:0.95rem;font-weight:800">Përbërësit (${hh} ${hh === 1 ? 'person' : 'persona'})</h3>
                <div style="display:flex;flex-direction:column;gap:6px;font-size:0.84rem">
                  ${r.ing.map(([id, amt]) => {
                    const ing = INGREDIENTS[id];
                    const sc = amt * hh * mult;
                    const c = roundCur(ingCostInCur(id, sc, plan.loc, plan.cur, st.id), plan.cur);
                    return `<div style="display:flex;justify-content:space-between;border-bottom:1px dashed var(--border);padding-bottom:5px"><span>${esc(ing.name)}</span><span class="mono nowrap" style="font-size:0.8rem">${fmtExactAmt(sc, ing.unit)} · ${fmtMoney(c, plan.cur)}</span></div>`;
                  }).join('')}
                </div>
              </div>
              <div>
                <h3 style="margin:0 0 8px;font-size:0.95rem;font-weight:800">Përgatitja (≤45 min)</h3>
                <ol style="margin:0;padding-left:18px;display:flex;flex-direction:column;gap:7px;font-size:0.87rem;color:var(--ink-2)">
                  ${r.steps.map(s => `<li>${esc(s)}</li>`).join('')}
                </ol>
              </div>

              ${renderChefBox(r, false)}
            </div>
            <div class="modal-foot no-print">
              <button data-dislike-dish="${esc(r.name)}" style="font-size:0.8rem;font-weight:700;color:var(--danger)">Përjashto gatimin</button>
              <div style="display:flex;gap:8px">
                ${hasSlot ? `<button data-open-swap="${slot.dayIndex}:${slot.type}" class="btn btn-sec btn-sm">Ndërro</button>` : ''}
                <button data-act="closeModals" class="btn btn-primary btn-sm">Mbyll</button>
              </div>
            </div>
          </div>
        </div>
      `;
    }

    function renderCookMode(cm, plan, hh) {
      const r = RECIPE_MAP[cm.recipeId];
      if (!r) return '';
      const totalSteps = r.steps.length;
      const idx = Math.min(Math.max(0, cm.stepIdx), totalSteps - 1);
      const stepText = r.steps[idx];
      const pct = Math.round(((idx + 1) / Math.max(1, totalSteps)) * 100);
      const tm = cm.timers[idx];
      const mult = cm.portionMult || 1;
      const isLast = idx >= totalSteps - 1;

      return `
        <div class="cook-overlay" role="dialog" aria-label="YouCook Cook Mode">
          <header class="cook-top">
            <div style="max-width:660px;width:100%;margin:0 auto;display:flex;flex-direction:column;gap:8px">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:10px">
                <div style="min-width:0">
                  <div class="meal-tag">🔥 YOUCOOK MODE · HAPI ${idx + 1} NGA ${totalSteps}</div>
                  <div style="font-weight:850;font-size:1.02rem;white-space:nowrap;overflow:hidden;text-overflow:ellipsis">${esc(r.name)}</div>
                </div>
                <button data-act="exitCookMode" class="btn btn-sec btn-sm">✕ Mbyll</button>
              </div>
              <div class="progress-track" style="margin:0">
                <div class="progress-fill" style="width:${pct}%;background:linear-gradient(90deg,#10B981,#38BDF8)"></div>
              </div>
            </div>
          </header>

          <main class="cook-body">
            <section class="cook-step-card">
              <div style="display:flex;justify-content:space-between;align-items:center;gap:8px;flex-wrap:wrap">
                <span class="eyebrow nowrap">👣 Hapi ${idx + 1} / ${totalSteps}</span>
                <span class="mono nowrap" style="font-size:0.75rem;color:var(--muted)">⏱️ ${r.min} min · ${Math.round(r.kcal * mult)} kcal</span>
              </div>
              <div class="cook-step-text">${esc(stepText)}</div>

              ${tm ? `
                <div class="cook-timer-bar ${tm.running ? 'running' : tm.done ? 'done' : ''}">
                  <div>
                    <div style="font-size:0.71rem;font-weight:800;text-transform:uppercase;color:var(--muted)">${tm.done ? '🔔 Koha përfundoi!' : tm.running ? '⏱️ Timer aktiv...' : '⏱️ Timer i integruar për këtë hap'}</div>
                    <div class="cook-clock" data-timer-clock="${idx}">${fmtClock(tm.left)}</div>
                  </div>
                  <div style="display:flex;gap:7px">
                    <button data-timer-toggle="${idx}" class="btn btn-primary btn-sm" style="height:36px">${tm.running ? '⏸ Ndalo' : tm.left < tm.total && tm.left > 0 ? '▶ Vazhdo' : '▶ Fillo Timer'}</button>
                    <button data-timer-reset="${idx}" class="btn btn-sec btn-sm" style="height:36px">↺</button>
                  </div>
                </div>
              ` : ''}
            </section>

            <section class="card" style="padding:14px 16px">
              <div style="display:flex;justify-content:space-between;align-items:center;margin-bottom:8px">
                <strong style="font-size:0.86rem">🧺 Përbërësit (${hh} ${hh === 1 ? 'person' : 'persona'})</strong>
                <span style="font-size:0.72rem;color:var(--muted)">Prek për ta shënuar gati</span>
              </div>
              <div style="display:flex;flex-direction:column;gap:6px">
                ${r.ing.map(([id, amt]) => {
                  const ing = INGREDIENTS[id];
                  const done = cm.checkedIngs.has(id);
                  return `
                    <label style="display:flex;justify-content:space-between;align-items:center;gap:8px;padding:6px 8px;border-radius:10px;background:var(--subtle);cursor:pointer;${done ? 'opacity:0.5;text-decoration:line-through' : ''}">
                      <span style="display:flex;align-items:center;gap:8px;font-size:0.84rem;font-weight:650">
                        <input type="checkbox" data-cook-ing="${id}" ${done ? 'checked' : ''} style="width:17px;height:17px;accent-color:var(--primary)" />
                        ${esc(ing.name)}
                      </span>
                      <span class="mono nowrap" style="font-size:0.78rem;color:var(--primary-ink)">${fmtExactAmt(amt * hh * mult, ing.unit)}</span>
                    </label>
                  `;
                }).join('')}
              </div>
            </section>

            ${renderChefBox(r, true)}
          </main>

          <footer class="cook-foot">
            <div class="cook-foot-inner">
              <button data-cook-step="-1" class="btn btn-sec" style="padding:0 13px;font-size:0.82rem${idx === 0 ? ';opacity:0.4' : ''}" ${idx === 0 ? 'disabled' : ''}>← Prapa</button>
              ${isLast
                ? `<button data-act="finishCookMode" class="btn btn-primary" style="flex:1;padding:0 14px;font-size:0.84rem">🎉 Përfundo · E gatova ✓</button>`
                : `<button data-cook-step="1" class="btn btn-primary" style="flex:1;padding:0 14px;font-size:0.86rem">Hapi tjetër →</button>`}
            </div>
          </footer>
        </div>
      `;
    }

    function renderSwapModal(slot, plan, cfg) {
      const primary = plan.bestStoreId || getPrimaryStore(cfg);
      const mult = slot.portionMult || 1;
      const alts = RECIPES.filter(r => r.id !== slot.recipeId && recipeEligible(r, cfg) && (r.types.includes(slot.type) || (slot.type === 'dinner' && r.types.includes('lunch')) || (slot.type === 'lunch' && r.types.includes('dinner'))))
        .map(r => {
          const cost = recipeCost(r, plan.loc, plan.cur, cfg.household, primary, mult);
          return { r, cost, delta: roundCur(cost - slot.cost, plan.cur) };
        })
        .sort((a, b) => a.cost - b.cost);

      return `
        <div data-close-modal="1" class="modal-bg">
          <div class="modal-box">
            <div class="modal-head">
              <div>
                <div class="meal-tag">Dita ${slot.dayIndex + 1} · ${MEAL_NAMES[slot.type]}</div>
                <h2 style="margin:4px 0 0;font-size:1.15rem;font-weight:800">Zgjidhni një vakt tjetër (≤45 min)</h2>
              </div>
              <button data-act="closeModals" style="font-size:1.5rem;line-height:1;padding:2px 6px;color:var(--muted)">×</button>
            </div>
            <div class="modal-body" style="gap:8px">
              ${alts.slice(0, 20).map(a => `
                <button data-apply-swap="${a.r.id}" style="width:100%;padding:12px 14px;border-radius:14px;background:var(--subtle);border:1px solid var(--border);display:flex;justify-content:space-between;align-items:center;text-align:left;gap:10px">
                  <div>
                    <div style="font-weight:750;font-size:0.9rem">${esc(a.r.name)}</div>
                    <div style="font-size:0.75rem;color:var(--muted);margin-top:2px">${REG_BADGE[a.r.reg] || '🌍 Globale'} · ⏱️ ${a.r.min} min · ${Math.round(a.r.kcal * mult)} kcal · ${Math.round(a.r.p * mult)}g prot.</div>
                  </div>
                  <div style="text-align:right;flex-shrink:0">
                    <div class="mono nowrap" style="font-weight:800;font-size:0.84rem">${fmtMoney(a.cost, plan.cur)}</div>
                    <div class="mono nowrap" style="font-size:0.72rem;color:${a.delta <= 0 ? 'var(--primary-ink)' : 'var(--amber)'}">${a.delta <= 0 ? 'Kursen ' : '+'}${fmtMoney(Math.abs(a.delta), plan.cur)}</div>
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
      if (state.cookMode && state.plan) html += renderCookMode(state.cookMode, state.plan, state.cfg.household);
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
          meals[k] = { ...slot, cost: r ? recipeCost(r, loc, cur, state.cfg.household, primary, slot.portionMult || 1) : slot.cost };
        }
        return makeDay(d.dayIndex, meals, cur);
      });
      state.plan = finalizeMetrics(state.cfg, loc, cur, updatedDays, state.plan.eligibleCount, state.pantry, state.overrides);
    }

    function findReceiptFromKey(actionKey) {
      const parts = actionKey.split(':');
      const stId = parts[0], mode = parts[1], idx = Number(parts[2] || 0);
      const activeStores = getActiveStores(state.cfg);
      const effScope = state.plan.days.length <= 7 ? 'all' : state.groceryScope;
      const weekArg = effScope === 'week' ? state.weekIdx : null;
      const scopeLbl = effScope === 'week' ? `Java ${state.weekIdx + 1}` : `${state.plan.days.length} ditë`;
      let rec = null;
      if (mode === 'fresh') {
        const trips = buildFreshnessTrips(state.plan.days, state.plan.loc, state.plan.cur, state.cfg.household, state.pantry, state.overrides, stId, state.cfg.consolidate);
        rec = trips[idx];
      } else if (mode === 'split') {
        const recs = buildSplitStoreReceipts(state.plan.days, state.plan.loc, state.plan.cur, state.cfg.household, weekArg, state.pantry, state.overrides, activeStores, state.cfg.consolidate).receipts;
        rec = recs.find(r => r.storeId === stId);
      } else {
        const recs = buildFullStoreReceipts(state.plan.days, state.plan.loc, state.plan.cur, state.cfg.household, weekArg, state.pantry, state.overrides, activeStores, state.cfg.consolidate);
        rec = recs.find(r => r.storeId === stId);
      }
      return { rec, scopeLbl };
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

      // Multi-select supermarkets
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

      // Multi-select cuisines (Tradicionale, Mesdhetare 30/50/20, Mix 70/30)
      document.querySelectorAll('[data-toggle-cuisine]').forEach(b => b.addEventListener('click', () => {
        const id = b.dataset.toggleCuisine;
        const curC = getActiveCuisines(state.cfg);
        if (curC.includes(id)) {
          if (curC.length === 1) { flash('Duhet të paktën 1 stil kuzhine i zgjedhur'); return; }
          state.cfg.cuisines = curC.filter(c => c !== id);
        } else {
          state.cfg.cuisines = [...curC, id];
        }
        render();
      }));

      // Multi-select diets & preferences (Hallall, Jo pikante, Pa mish derri, etj.)
      document.querySelectorAll('[data-toggle-diet]').forEach(b => b.addEventListener('click', () => {
        const id = b.dataset.toggleDiet;
        const curD = getActiveDiets(state.cfg);
        state.cfg.diets = curD.includes(id) ? curD.filter(d => d !== id) : [...curD, id];
        render();
      }));

      document.querySelectorAll('[data-rmode]').forEach(b => b.addEventListener('click', () => {
        state.receiptMode = b.dataset.rmode;
        render();
      }));

      // Per-store Receipt WhatsApp, Notes (.txt / Share), & Copy actions
      document.querySelectorAll('[data-wa-receipt], [data-notes-receipt], [data-copy-receipt]').forEach(b => b.addEventListener('click', () => {
        const isWa = Boolean(b.dataset.waReceipt);
        const isNotes = Boolean(b.dataset.notesReceipt);
        const key = b.dataset.waReceipt || b.dataset.notesReceipt || b.dataset.copyReceipt;
        const { rec, scopeLbl } = findReceiptFromKey(key);
        if (!rec) return;
        if (isWa) {
          const text = buildReceiptShareText(rec, state.plan, scopeLbl, false);
          window.open(`https://wa.me/?text=${encodeURIComponent(text)}`, '_blank', 'noopener');
        } else if (isNotes) {
          const text = buildReceiptShareText(rec, state.plan, scopeLbl, true);
          const slug = rec.store.short.toLowerCase().replace(/[^a-z0-9]+/g, '-');
          const fname = rec.mode === 'fresh' ? `Fatura-${slug}-Blerja${rec.tripNum}.txt` : `Fatura-${slug}-${state.cfg.days}d.txt`;
          exportToNotes(`Fatura ${rec.store.name} (${scopeLbl})`, text, fname);
        } else {
          const text = buildReceiptShareText(rec, state.plan, scopeLbl, true);
          navigator.clipboard?.writeText(text).then(() => flash(`U kopjua fatura e ${rec.store.short}!`)).catch(() => flash('Kopjimi nuk mbështetet'));
        }
      }));

      document.querySelectorAll('[data-set-days]').forEach(b => b.addEventListener('click', () => { state.cfg.days = Number(b.dataset.setDays); render(); }));
      $('rng-days')?.addEventListener('input', e => { state.cfg.days = Number(e.target.value); render(); });
      document.querySelectorAll('[data-hh]').forEach(b => b.addEventListener('click', () => { state.cfg.household = Math.min(8, Math.max(1, state.cfg.household + Number(b.dataset.hh))); render(); }));
      $('chk-snacks')?.addEventListener('change', e => { state.cfg.snacks = e.target.checked; render(); });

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

      document.querySelectorAll('[data-tab]').forEach(b => b.addEventListener('click', () => { state.tab = b.dataset.tab; window.scrollTo({ top: 0, behavior: 'smooth' }); render(); }));
      document.querySelectorAll('[data-week]').forEach(b => b.addEventListener('click', () => { state.weekIdx = Number(b.dataset.week); render(); }));
      document.querySelectorAll('[data-gscope]').forEach(b => b.addEventListener('click', () => { state.groceryScope = b.dataset.gscope; render(); }));
      document.querySelectorAll('[data-sview]').forEach(b => b.addEventListener('click', () => { state.scheduleView = b.dataset.sview; render(); }));
      document.querySelectorAll('[data-today-nav]').forEach(b => b.addEventListener('click', () => {
        const maxIdx = Math.max(0, (state.plan?.days.length || 1) - 1);
        state.todayDayIdx = Math.min(maxIdx, Math.max(0, state.todayDayIdx + Number(b.dataset.todayNav)));
        state.weekIdx = Math.floor(state.todayDayIdx / 7);
        render();
      }));
      document.querySelectorAll('[data-toggle-cooked]').forEach(b => b.addEventListener('click', () => {
        const k = b.dataset.toggleCooked;
        if (state.cooked.has(k)) { state.cooked.delete(k); flash('U hoq nga të gatuarat'); }
        else { state.cooked.add(k); flash('Bravo! Vakti u shënua "E gatova" ✓'); }
      }));
      document.querySelectorAll('[data-quick-pantry]').forEach(b => b.addEventListener('click', () => {
        const id = b.dataset.quickPantry;
        if (state.pantry.has(id)) state.pantry.delete(id); else state.pantry.add(id);
        state.plan = finalizeMetrics(state.cfg, state.plan.loc, state.plan.cur, state.plan.days, state.plan.eligibleCount, state.pantry, state.overrides);
        flash(state.pantry.has(id) ? 'U shënua "E kam në shtëpi" 🏠' : 'U rikthye në listën e pazarit');
      }));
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
          const mult = slot.portionMult || 1;
          day.meals[slot.type] = { ...slot, recipeId: r.id, cost: recipeCost(r, state.plan.loc, state.plan.cur, state.cfg.household, state.plan.bestStoreId, mult) };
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

      // === YOUCOOK EVENT HANDLERS ===
      // 1. Cook Mode launchers & step/timer/ingredient controls
      document.querySelectorAll('[data-start-cook]').forEach(b => b.addEventListener('click', () => {
        const [di, t] = b.dataset.startCook.split(':');
        const slot = state.plan?.days?.[Number(di)]?.meals?.[t];
        if (slot) openCookMode(slot.recipeId, Number(di), t, slot.portionMult || 1);
      }));
      document.querySelectorAll('[data-start-cook-id]').forEach(b => b.addEventListener('click', () => {
        openCookMode(b.dataset.startCookId, null, null, 1);
      }));
      document.querySelectorAll('[data-start-cook-modal]').forEach(b => b.addEventListener('click', () => {
        const sl = state.recipeModal;
        if (sl) openCookMode(sl.recipeId, sl.dayIndex ?? null, sl.type || null, sl.portionMult || 1);
      }));
      document.querySelectorAll('[data-cook-step]').forEach(b => b.addEventListener('click', () => {
        if (!state.cookMode) return;
        const r = RECIPE_MAP[state.cookMode.recipeId];
        const maxIdx = Math.max(0, (r?.steps?.length || 1) - 1);
        state.cookMode.stepIdx = Math.min(maxIdx, Math.max(0, state.cookMode.stepIdx + Number(b.dataset.cookStep)));
        render();
      }));
      document.querySelectorAll('[data-cook-ing]').forEach(cb => cb.addEventListener('change', () => {
        if (!state.cookMode) return;
        const id = cb.dataset.cookIng;
        if (cb.checked) state.cookMode.checkedIngs.add(id); else state.cookMode.checkedIngs.delete(id);
        render();
      }));
      document.querySelectorAll('[data-timer-toggle]').forEach(b => b.addEventListener('click', () => {
        const tm = state.cookMode?.timers?.[b.dataset.timerToggle];
        if (!tm) return;
        if (tm.left <= 0) { tm.left = tm.total; tm.done = false; }
        tm.running = !tm.running;
        render();
      }));
      document.querySelectorAll('[data-timer-reset]').forEach(b => b.addEventListener('click', () => {
        const tm = state.cookMode?.timers?.[b.dataset.timerReset];
        if (!tm) return;
        tm.running = false; tm.done = false; tm.left = tm.total;
        render();
      }));

      // 2. Fridge Matcher (Frigoriferi im) + Voice + Filters + Assign to Today
      document.querySelectorAll('[data-toggle-fridge]').forEach(b => b.addEventListener('click', () => {
        const id = b.dataset.toggleFridge;
        if (state.fridge.has(id)) state.fridge.delete(id); else state.fridge.add(id);
        render();
      }));
      const inpFridge = $('inp-fridge-q');
      if (inpFridge) {
        inpFridge.addEventListener('input', e => {
          state.fridgeQuery = e.target.value;
          render();
          const el = $('inp-fridge-q');
          if (el) { el.focus(); el.setSelectionRange(el.value.length, el.value.length); }
        });
        inpFridge.addEventListener('keydown', e => {
          if (e.key === 'Enter') {
            const matched = matchFridgeTextToIds(inpFridge.value);
            if (matched.length) {
              matched.forEach(id => state.fridge.add(id));
              state.fridgeQuery = '';
              flash(`🧊 U shtuan ${matched.length} përbërës në frigorifer!`);
            }
          }
        });
      }
      document.querySelectorAll('[data-ffilter]').forEach(b => b.addEventListener('click', () => {
        state.fridgeFilter = b.dataset.ffilter;
        render();
      }));
      document.querySelectorAll('[data-open-recipe-id]').forEach(b => b.addEventListener('click', () => {
        const r = RECIPE_MAP[b.dataset.openRecipeId];
        if (!r) return;
        const stId = state.plan?.bestStoreId || getPrimaryStore(state.cfg);
        state.recipeModal = {
          recipeId: r.id, dayIndex: null, type: null, portionMult: 1,
          cost: recipeCost(r, state.plan.loc, state.plan.cur, state.cfg.household, stId, 1)
        };
        render();
      }));
      document.querySelectorAll('[data-assign-today]').forEach(b => b.addEventListener('click', () => {
        const r = RECIPE_MAP[b.dataset.assignToday];
        if (!r || !state.plan?.days?.length) return;
        const di = Math.min(Math.max(0, state.todayDayIdx), state.plan.days.length - 1);
        const targetType = r.types.includes('dinner') ? 'dinner' : r.types.includes('lunch') ? 'lunch' : (r.types[0] || 'dinner');
        const stId = state.plan.bestStoreId || getPrimaryStore(state.cfg);
        const day = state.plan.days[di];
        day.meals[targetType] = {
          dayIndex: di, type: targetType, recipeId: r.id, locked: true, portionMult: 1,
          cost: recipeCost(r, state.plan.loc, state.plan.cur, state.cfg.household, stId, 1)
        };
        state.plan.days[di] = makeDay(di, day.meals, state.plan.cur);
        state.plan = finalizeMetrics(state.cfg, state.plan.loc, state.plan.cur, state.plan.days, state.plan.eligibleCount, state.pantry, state.overrides);
        state.tab = 'schedule';
        state.scheduleView = 'today';
        flash(`✓ "${r.name}" u vendos te Sot (${MEAL_NAMES[targetType]})!`);
      }));

      // 3. Favorites, Star Ratings, Print/PDF, Reminders (.ics)
      document.querySelectorAll('[data-toggle-fav]').forEach(b => b.addEventListener('click', () => {
        const id = b.dataset.toggleFav;
        if (state.favorites.has(id)) { state.favorites.delete(id); flash('U hoq nga të preferuarat'); }
        else { state.favorites.add(id); flash('❤️ U ruajt te të preferuarat!'); }
      }));
      document.querySelectorAll('[data-rate-recipe]').forEach(b => b.addEventListener('click', () => {
        const [id, n] = b.dataset.rateRecipe.split(':');
        state.ratings[id] = Number(n);
        flash(`⭐ Vlerësove recetën me ${n}/5 yje!`);
      }));
      document.querySelectorAll('[data-print-recipe]').forEach(b => b.addEventListener('click', () => {
        document.body.classList.add('printing-recipe');
        setTimeout(() => {
          window.print();
          setTimeout(() => document.body.classList.remove('printing-recipe'), 400);
        }, 50);
      }));
      $('inp-rem-time')?.addEventListener('change', e => {
        state.reminderTime = e.target.value || '18:30';
        persist();
      });
      document.querySelectorAll('[data-remind-meal]').forEach(b => b.addEventListener('click', () => {
        const [di, t] = b.dataset.remindMeal.split(':');
        const slot = state.plan?.days?.[Number(di)]?.meals?.[t];
        const r = slot && RECIPE_MAP[slot.recipeId];
        if (r) downloadMealReminderIcs(r, MEAL_NAMES[t] || 'Vakti', state.reminderTime);
      }));
      document.querySelectorAll('[data-remind-recipe]').forEach(b => b.addEventListener('click', () => {
        const r = RECIPE_MAP[b.dataset.remindRecipe];
        if (r) downloadMealReminderIcs(r, 'Koha për gatim', state.reminderTime);
      }));

      // 4. "Pyet Shefin" (Chef Q&A)
      function submitChefQ(recipeId, qText) {
        const r = RECIPE_MAP[recipeId];
        const cleanQ = (qText || '').trim();
        if (!r || !cleanQ) return;
        const a = askChefAnswer(r, cleanQ);
        if (!state.chefHistory[recipeId]) state.chefHistory[recipeId] = [];
        state.chefHistory[recipeId].push({ q: cleanQ, a });
        render();
      }
      document.querySelectorAll('[data-ask-chef]').forEach(b => b.addEventListener('click', () => {
        submitChefQ(b.dataset.askChef, b.dataset.chefQ);
      }));
      document.querySelectorAll('[data-send-chef]').forEach(b => b.addEventListener('click', () => {
        submitChefQ(b.dataset.sendChef, $('inp-chef-q')?.value);
      }));
      $('inp-chef-q')?.addEventListener('keydown', e => {
        if (e.key === 'Enter') {
          e.preventDefault();
          const btn = document.querySelector('[data-send-chef]');
          if (btn) submitChefQ(btn.dataset.sendChef, e.target.value);
        }
      });
      document.querySelectorAll('[data-clear-chef]').forEach(b => b.addEventListener('click', () => {
        delete state.chefHistory[b.dataset.clearChef];
        render();
      }));

      document.querySelectorAll('[data-act]').forEach(b => b.addEventListener('click', () => {
        const act = b.dataset.act;
        if (act === 'toggleTheme') { state.theme = state.theme === 'dark' ? 'light' : 'dark'; applyTheme(); render(); }
        else if (act === 'selectAllStores') {
          state.cfg.stores = [...AL_STORE_ORDER];
          if (state.step === 5) { repriceExistingDays(); flash('U zgjodhën të gjitha 4 marketet!'); }
          else render();
        }
        else if (act === 'selectAllCuisines') { state.cfg.cuisines = [...CUISINE_ORDER]; render(); }
        else if (act === 'clearDiets') { state.cfg.diets = []; render(); }
        else if (act === 'clearFridge') { state.fridge = new Set(); state.fridgeQuery = ''; flash('Frigoriferi u pastrua'); }
        else if (act === 'voiceFridge') {
          const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
          if (!SR) { flash('Shfletuesi nuk mbështet mikrofonin — shkruaj përbërësit!'); return; }
          try {
            const rec = new SR();
            rec.lang = 'sq-AL';
            rec.interimResults = false;
            state.voiceListening = true;
            render();
            rec.onresult = ev => {
              const transcript = ev.results?.[0]?.[0]?.transcript || '';
              state.voiceListening = false;
              const matched = matchFridgeTextToIds(transcript);
              if (matched.length) {
                matched.forEach(id => state.fridge.add(id));
                flash(`🎤 U njohën ${matched.length} përbërës: "${transcript}"`);
              } else {
                state.fridgeQuery = transcript;
                flash(`🎤 Kërkim: "${transcript}"`);
              }
            };
            rec.onerror = () => { state.voiceListening = false; flash('Nuk u kap zëri, provo përsëri'); };
            rec.onend = () => { if (state.voiceListening) { state.voiceListening = false; render(); } };
            rec.start();
          } catch { state.voiceListening = false; flash('Mikrofoni nuk u hap'); }
        }
        else if (act === 'exitCookMode') { state.cookMode = null; render(); }
        else if (act === 'finishCookMode') {
          const cm = state.cookMode;
          if (cm && cm.dayIndex !== null && cm.type) state.cooked.add(`${cm.dayIndex}:${cm.type}`);
          state.cookMode = null;
          flash('🎉 Të bëftë mirë! Vakti u shënua "E gatova" ✓');
        }
        else if (act === 'markCorePantry') {
          const prev = state.plan.shopTotal;
          CORE_PANTRY_IDS.forEach(id => state.pantry.add(id));
          state.plan = finalizeMetrics(state.cfg, state.plan.loc, state.plan.cur, state.plan.days, state.plan.eligibleCount, state.pantry, state.overrides);
          const diff = roundCur(prev - state.plan.shopTotal, state.plan.cur);
          flash(diff > 0 ? `Qilari bazë u hoq! Kurseve ${fmtMoney(diff, state.plan.cur)}` : 'Qilari bazë u shënua 🏠');
        }
        else if (act === 'optimizeBudget') {
          const prev = state.plan.shopTotal;
          state.plan = optimizePlanForBudget(state.plan, state.cfg, state.pantry, state.overrides);
          const savedDiff = roundCur(prev - state.plan.shopTotal, state.plan.cur);
          flash(savedDiff > 0
            ? `⚡ U optimizua! U ulën ${fmtMoney(savedDiff, state.plan.cur)} → ${fmtMoney(state.plan.shopTotal, state.plan.cur)}`
            : `Plani është tashmë në koston më të ulët (${fmtMoney(state.plan.shopTotal, state.plan.cur)})`);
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
          state.step = 5; state.weekIdx = 0; state.todayDayIdx = 0; state.scheduleView = 'today';
          state.tab = 'receipts'; state.groceryScope = state.cfg.days > 7 ? 'week' : 'all';
          state.plan = generatePlan(state.cfg, state.seed, null, null, state.pantry, state.overrides);
          window.scrollTo({ top: 0, behavior: 'smooth' });
          const nSt = getActiveStores(state.cfg).length;
          flash(`Gati! ${nSt} ${nSt === 1 ? 'faturë' : 'fatura'} · ${state.plan.avgKcal} kcal/ditë`);
        }
        else if (act === 'regen') { recompute(true, null); flash(`U gjenerua plan i ri (${state.plan.avgKcal} kcal/d)`); }
        else if (act === 'regenWeek') { recompute(true, state.weekIdx); flash(`U përzie Java ${state.weekIdx + 1}`); }
        else if (act === 'resetGroceries') { state.pantry = new Set(); state.overrides = {}; state.plan = finalizeMetrics(state.cfg, state.plan.loc, state.plan.cur, state.plan.days, state.plan.eligibleCount, state.pantry, state.overrides); render(); }
        else if (act === 'closeModals') { state.recipeModal = null; state.swapModal = null; render(); }
        else if (act === 'shareWa' || act === 'notesList' || act === 'csvList') {
          const effScope = state.plan.days.length <= 7 ? 'all' : state.groceryScope;
          const groceries = buildGroceries(state.plan.days, state.plan.loc, state.plan.cur, state.cfg.household, effScope === 'week' ? state.weekIdx : null, state.pantry, state.overrides, state.plan.bestStoreId, state.cfg.consolidate);
          const scopeLbl = effScope === 'week' ? `Java ${state.weekIdx + 1}` : `${state.plan.days.length} ditë`;
          if (act === 'shareWa') {
            const text = buildShareText(state.plan, groceries, scopeLbl);
            window.open(`https://wa.me/?text=${encodeURIComponent(text)}`, '_blank', 'noopener');
          } else if (act === 'notesList') {
            const text = buildShareText(state.plan, groceries, scopeLbl).replace(/\*/g, '');
            exportToNotes(`Terroir Lista e Pazarit (${scopeLbl})`, text, `Terroir-Pazari-${state.cfg.days}d.txt`);
          } else {
            const rows = [['Kategoria', 'Artikulli', 'Sasia (kg/L)', 'Skadenca (d)', 'Çmimi', 'Monedha', 'Në shtëpi'], ...groceries.map(i => [AISLES[i.aisle].label, i.name, i.qty, i.shelf, i.eff.toFixed(state.plan.cur.dec), state.plan.cur.code, i.inPantry ? 'Po' : 'Jo'])];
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
        .replace("__TRADITIONS_JSON__", TRADITIONS_JSON_STR)
        .replace("__COUNTRIES_JSON__", COUNTRIES_JSON_STR)
        .replace("__INGREDIENTS_JSON__", INGREDIENTS_JSON_STR)
        .replace("__RECIPES_JSON__", RECIPES_JSON_STR)
    )

web_html = assemble(True)
with open(os.path.join(ROOT_DIR, "index.html"), "w", encoding="utf-8") as f:
    f.write(web_html)

art_dir = "/home/antigravity/.gemini/jetski/brain/v1/default/jetski_remote_agents_3p_devbox/34ecb9e2-bea2-4bd6-b0f0-5398e99177ad"
if os.path.isdir(art_dir):
    art_html = assemble(False)
    with open(os.path.join(art_dir, "terroir-meal-planner.html"), "w", encoding="utf-8") as f:
        f.write(art_html)

print(f"Built Terroir 3.0 cleanly! Size: {len(web_html)//1024} KB (recipes: {len(CATALOG['RECIPES'])}, ingredients: {len(CATALOG['INGREDIENTS'])}, prices: {PRICES['version']})")
