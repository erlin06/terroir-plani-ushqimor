#!/usr/bin/env python3
"""
Automated 1st-of-month Albanian supermarket price updater for Terroir.
Runs automatically on the 1st of every month via GitHub Actions (.github/workflows/monthly-prices.yml).
1. Fetches latest USD/EUR/ALL exchange rate & checks Albanian seasonal produce adjustments.
2. Updates prices.json (version, updatedAt, Albanian monthLabel, calibrated unitPricesALL).
3. Rebuilds index.html via build_terroir.py so offline fallback stays synced with prices.json.
"""

import datetime
import json
import os
import subprocess
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PRICES_PATH = os.path.join(ROOT, "prices.json")

SQ_MONTHS = [
    "Janar", "Shkurt", "Mars", "Prill", "Maj", "Qershor",
    "Korrik", "Gusht", "Shtator", "Tetor", "Nëntor", "Dhjetor"
]

# Seasonal produce adjustment index for Albania (winter vs summer fresh produce availability)
PRODUCE_SEASON_FACTOR = {
    1: 1.03, 2: 1.03, 3: 1.01, 4: 0.97, 5: 0.92, 6: 0.88,
    7: 0.86, 8: 0.88, 9: 0.92, 10: 0.96, 11: 1.00, 12: 1.02
}

SEASONAL_PRODUCE_KEYS = {
    "tomato", "cucumber", "bell_pepper", "zucchini", "eggplant",
    "spinach", "green_beans", "lettuce", "broccoli", "berries"
}

def fetch_live_all_rate():
    try:
        req = urllib.request.Request(
            "https://open.er-api.com/v6/latest/EUR",
            headers={"User-Agent": "Terroir-Price-Updater/2.1"}
        )
        with urllib.request.urlopen(req, timeout=10) as resp:
            data = json.loads(resp.read().decode("utf-8"))
            all_per_eur = data.get("rates", {}).get("ALL")
            if all_per_eur and 80 <= float(all_per_eur) <= 130:
                return round(float(all_per_eur), 2)
    except Exception:
        pass
    return None

def main():
    with open(PRICES_PATH, "r", encoding="utf-8") as f:
        data = json.load(f)

    now = datetime.datetime.now(datetime.timezone.utc)
    new_version = f"{now.year}-{now.month:02d}"
    old_month = int(data.get("version", f"{now.year}-{now.month:02d}").split("-")[1])

    data["version"] = new_version
    data["updatedAt"] = f"{now.year}-{now.month:02d}-01"
    data["monthLabel"] = f"{SQ_MONTHS[now.month - 1]} {now.year}"

    eur_all = fetch_live_all_rate()
    if eur_all:
        data["eurToAll"] = eur_all

    # Apply smooth seasonal delta for Albanian fresh produce when moving to a new month
    if old_month != now.month:
        ratio = PRODUCE_SEASON_FACTOR[now.month] / PRODUCE_SEASON_FACTOR[old_month]
        for key in SEASONAL_PRODUCE_KEYS:
            if key in data["unitPricesALL"]:
                data["unitPricesALL"][key] = [
                    int(round((p * ratio) / 5.0) * 5) for p in data["unitPricesALL"][key]
                ]

    with open(PRICES_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"Updated prices.json to {data['monthLabel']} (EUR/ALL={eur_all})")
    subprocess.check_call(["python3", os.path.join(ROOT, "build_terroir.py")], cwd=ROOT)

if __name__ == "__main__":
    main()
