# Financial Data Download Pipeline

One-command pipeline to download 62 financial datasets for stock trading bot research.

## Quick start

```bash
make install        # create venv + install deps
make download-all   # download all datasets (~30-60 min depending on network)
make verify         # integrity check (requires >= 30 valid datasets)
```

## What you get

Each dataset lives in `datasets/<name>/`:

```
datasets/sp500-sample-ohlcv/
├── README.md      # columns, size, how to read
├── eda.ipynb      # exploratory analysis notebook
├── manifest.json  # machine-readable metadata
└── data/
    └── data.parquet
```

## Dataset categories (62 total)

| Category | Count | Sources |
|----------|-------|---------|
| Stocks | 14 | Yahoo Finance, yfinance bulk fallback |
| Forex | 5 | Yahoo Finance, Frankfurter/ECB API |
| Crypto | 6 | Yahoo Finance, Binance, yfinance fallback |
| Macro / Sector | 21 | FRED, World Bank, Yahoo Finance |
| News / Sentiment | 8 | HuggingFace, RSS feeds, finance-alpaca |
| Polymarket | 2 | Polymarket Gamma API |
| Company Info | 4 | Wikipedia, SEC EDGAR, Yahoo Finance |
| Order Book (L2/L3) | 2 | Binance API, HuggingFace crypto-lob-stream |

### Additional FRED indicators

These datasets use public FRED CSV endpoints and require no API key. Each has a
`date` column and the indicated numeric value column. Observation frequency,
units, seasonal adjustment, release schedules, and usage terms are described on
the linked series pages. Data may be revised, so it is not necessarily suitable
for point-in-time backtests without vintage data.

| Dataset | FRED series | Value column |
|---------|-------------|--------------|
| `us-30-year-mortgage-rate` | [MORTGAGE30US](https://fred.stlouisfed.org/series/MORTGAGE30US) | `mortgage_rate_pct` |
| `us-house-price-index` | [CSUSHPINSA](https://fred.stlouisfed.org/series/CSUSHPINSA) | `house_price_index` |
| `us-housing-starts` | [HOUST](https://fred.stlouisfed.org/series/HOUST) | `housing_starts_thousands` |
| `us-retail-sales` | [RSAFS](https://fred.stlouisfed.org/series/RSAFS) | `retail_sales_millions` |
| `us-consumer-sentiment` | [UMCSENT](https://fred.stlouisfed.org/series/UMCSENT) | `consumer_sentiment` |
| `us-initial-jobless-claims` | [ICSA](https://fred.stlouisfed.org/series/ICSA) | `initial_claims` |
| `us-job-openings` | [JTSJOL](https://fred.stlouisfed.org/series/JTSJOL) | `job_openings_thousands` |
| `us-labor-force-participation` | [CIVPART](https://fred.stlouisfed.org/series/CIVPART) | `participation_rate_pct` |
| `us-average-hourly-earnings` | [CES0500000003](https://fred.stlouisfed.org/series/CES0500000003) | `hourly_earnings_dollars` |
| `us-pce-price-index` | [PCEPI](https://fred.stlouisfed.org/series/PCEPI) | `pce_price_index` |
| `us-producer-price-index` | [PPIACO](https://fred.stlouisfed.org/series/PPIACO) | `producer_price_index` |
| `us-10-year-breakeven-inflation` | [T10YIE](https://fred.stlouisfed.org/series/T10YIE) | `breakeven_inflation_pct` |
| `us-treasury-10y-2y-spread` | [T10Y2Y](https://fred.stlouisfed.org/series/T10Y2Y) | `treasury_spread_pct_points` |
| `us-high-yield-credit-spread` | [BAMLH0A0HYM2](https://fred.stlouisfed.org/series/BAMLH0A0HYM2) | `high_yield_spread_pct_points` |
| `chicago-financial-conditions-index` | [NFCI](https://fred.stlouisfed.org/series/NFCI) | `financial_conditions_index` |

## Environment

Create `.env` in the project root:

```env
KAGGLE_TOKEN=your_kaggle_token
HUGGINGFACE_TOKEN=your_hf_token
```

Kaggle and HuggingFace datasets are optional but recommended — the pipeline continues if individual downloads fail.

## L3 order book note

True L3 (individual order-level) equity data requires licensed feeds (LOBSTER, Databento, Kraken L3). This repo includes:
- **binance-btc-orderbook-l2** — live L2 snapshot from Binance public API
- **hf-crypto-lob-sample** — crypto L2/L3 microstructure sample from HuggingFace

## License

Scripts are MIT. Each dataset has its own license — see per-dataset README files.
