# What drives deal success in a B2B sales pipeline?

Final project — Python for Data Science, Master 1 (2026–2027).

**Team:** Jemni Kacem, Maddouri Med Amine

## Research question
Which factors are associated with winning a deal and with the revenue it generates: the sales team, the product, or the client account?

## Dataset
- **Name:** CRM Sales Opportunities (fictitious B2B sales data of a company selling computer hardware)
- **Source:** Maven Analytics Data Playground — https://mavenanalytics.io/data-playground/crm-sales-opportunities (originally from data.world)
- **License:** Public Domain (as stated on the Maven Analytics dataset page)
- **Version used:** downloaded on 2026-12-03
- **Period covered:** deals engaged from October 2016, closed between March and December 2017
- **Files:** `sales_pipeline.csv` (8,800 opportunities), `accounts.csv` (85), `products.csv` (7), `sales_teams.csv` (35), `data_dictionary.csv`

## Project structure
```
python-ds-project/
├── README.md
├── project.ipynb          # the analysis notebook (entry point)
├── requirements.txt
├── src/
│   ├── __init__.py
│   ├── cleaning.py        # loading and cleaning functions
│   └── transformation.py  # merging, derived variables, win-rate aggregation
├── data/
│   └── raw/               # original CSV files, never modified (not in Git)
└── figures/               # charts saved by the notebook
```

## Setup
Requires **Python 3.13**.
```bash
python -m venv .venv
# Windows
.venv\Scripts\activate
# macOS / Linux
source .venv/bin/activate
pip install -r requirements.txt
```

## Getting the data
The raw data is not stored in the repository.
1. Download the dataset archive from the Maven Analytics page above.
2. Extract it and place the five CSV files in `data/raw/`:
   `accounts.csv`, `data_dictionary.csv`, `products.csv`, `sales_pipeline.csv`, `sales_teams.csv`.

## Running the notebook
1. Open `project.ipynb` (Jupyter Lab or VS Code) from the project root, with the `.venv` kernel.
2. Run **Restart Kernel → Run All**. The notebook runs top to bottom without manual steps and saves the charts in `figures/`.
