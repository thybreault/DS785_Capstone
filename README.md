# Agricultural Soybean Segmentation & Export-Demand Forecasting (DS 785 - Capstone)

## Project layout

```
DS785_Capstone/
├── .venv/              # Python virtual environment (not in Git)
├── .env                # API keys (not in Git)
├── data/
│   ├── raw/            # source files (not in Git)
│   ├── interim/        # cleaned data from notebooks 01–05 (not in Git)
│   └── processed/      # model-ready data and results (notebooks 06–10)
├── notebooks/          # Jupyter notebooks 01–10, run in order
├── reports/            # presentations, speaker scripts, figures/
├── src/                # config.py (paths, timeframes) and utils.py (helpers)
├── requirements.txt    # Python packages the project needs
├── README.md
└── AI_USE.md
```

## Setup

Run these from a terminal:

```bash
cd ~/"School/DS 785 - Capstone/DS785_Capstone"
python3 -m venv .venv            # only the first time
source .venv/bin/activate
pip install -r requirements.txt  # only the first time
jupyter lab
```

In Jupyter, use the **Python 3 (ipykernel)** kernel from `.venv` for every notebook.
Stop Jupyter with `Ctrl+C` in the terminal. Leave the venv with `deactivate`.

Create a `.env` file in the project folder with two free API keys:

```
NASS_API_KEY=your_key    # https://quickstats.nass.usda.gov/api
EIA_API_KEY=your_key     # https://www.eia.gov/opendata/
```

## Data

| Source | What | How it is collected |
|---|---|---|
| USDA NASS Quick Stats | state acres, production, yield, other crops | API (notebook 01, needs `NASS_API_KEY`) |
| USDA FAS GATS | monthly U.S. soybean exports by destination | manual CSV export into `data/raw/gats/` |
| USDA FSA payment files | Market Facilitation Program (MFP) payments 2018–2019 | manual Excel download into `data/raw/fsa_mfp/` |
| NOAA nClimDiv | monthly state weather | download in notebook 04 (no key) |
| U.S. EIA | monthly diesel prices | API (notebook 05, needs `EIA_API_KEY`) |

The source pages and download details are written at the top of each ingest notebook (01–05).

## Run order

| Notebook | What it does | Main output |
|---|---|---|
| 01–05 | load and clean each source | `data/interim/*.parquet` |
| 06 | join the sources, profile them, set the time split | `data/processed/` state-year and monthly tables |
| 07 | EDA, feature engineering, K-means segments (Track A) | segment features and clusters |
| 08 | forecasting models with rolling-origin validation (Track B) | `forecast_results` |
| 09 | boundary states (silhouette, Ward, bootstrap stability) | `segmentation_boundary_states` |
| 10 | MFP check, export-condition signal, exposure matrix | `data/processed/csv/*`, `reports/figures/final_*.png` |

Notebooks 06–10 read only files written by earlier notebooks. To rerun only the results, run 07–10 (they need `data/processed/` from 06).
