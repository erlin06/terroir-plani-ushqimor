const fs = require('fs');
const path = require('path');

const SQ_MONTHS = [
  'Janar', 'Shkurt', 'Mars', 'Prill', 'Maj', 'Qershor',
  'Korrik', 'Gusht', 'Shtator', 'Tetor', 'Nëntor', 'Dhjetor',
];

const PRODUCE_SEASON_FACTOR = {
  1: 1.03, 2: 1.03, 3: 1.01, 4: 0.97, 5: 0.92, 6: 0.88,
  7: 0.86, 8: 0.88, 9: 0.92, 10: 0.96, 11: 1.00, 12: 1.02,
};

const SEASONAL_PRODUCE_KEYS = new Set([
  'tomato', 'cucumber', 'bell_pepper', 'zucchini', 'eggplant',
  'spinach', 'green_beans', 'lettuce', 'broccoli', 'berries',
]);

async function fetchLiveEurToAll() {
  try {
    const controller = new AbortController();
    const t = setTimeout(() => controller.abort(), 3000);
    const resp = await fetch('https://open.er-api.com/v6/latest/EUR', {
      signal: controller.signal,
      headers: { 'User-Agent': 'Terroir-Prices-API/2.1' },
    });
    clearTimeout(t);
    if (!resp.ok) return null;
    const json = await resp.json();
    const rate = json && json.rates && Number(json.rates.ALL);
    if (rate && rate >= 80 && rate <= 130) {
      return Math.round(rate * 100) / 100;
    }
  } catch (_) {}
  return null;
}

module.exports = async function handler(req, res) {
  try {
    const raw = fs.readFileSync(path.join(process.cwd(), 'prices.json'), 'utf8');
    const base = JSON.parse(raw);

    // Current date in Tirana (Europe/Tirane) so prices roll over on the 1st of each month local time
    const parts = new Intl.DateTimeFormat('en-CA', {
      timeZone: 'Europe/Tirane',
      year: 'numeric',
      month: '2-digit',
      day: '2-digit',
    }).formatToParts(new Date());
    const year = Number(parts.find((p) => p.type === 'year').value);
    const month = Number(parts.find((p) => p.type === 'month').value);

    const mm = String(month).padStart(2, '0');
    const baseMonth = Number(String(base.version || `${year}-${mm}`).split('-')[1]) || month;

    const unitPricesALL = {};
    const ratio = (PRODUCE_SEASON_FACTOR[month] || 1) / (PRODUCE_SEASON_FACTOR[baseMonth] || 1);
    for (const [k, arr] of Object.entries(base.unitPricesALL || {})) {
      if (month !== baseMonth && SEASONAL_PRODUCE_KEYS.has(k)) {
        unitPricesALL[k] = arr.map((p) => Math.round((p * ratio) / 5) * 5);
      } else {
        unitPricesALL[k] = arr;
      }
    }

    const liveEurAll = await fetchLiveEurToAll();
    const payload = {
      ...base,
      version: `${year}-${mm}`,
      updatedAt: `${year}-${mm}-01`,
      monthLabel: `${SQ_MONTHS[month - 1]} ${year}`,
      eurToAll: liveEurAll || base.eurToAll || 98.5,
      autoUpdatedOnFirst: true,
      unitPricesALL,
    };

    res.setHeader('Content-Type', 'application/json; charset=utf-8');
    res.setHeader('Cache-Control', 'public, s-maxage=86400, stale-while-revalidate=43200');
    res.status(200).json(payload);
  } catch (err) {
    res.status(500).json({ error: 'Nuk u ngarkuan çmimet aktuale.' });
  }
};
