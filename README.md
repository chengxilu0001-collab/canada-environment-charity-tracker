# Canadian Charity Fundraising Tracker

Compares tax-receipted gifts and fundraising costs of 7 Canadian environmental charities, using CRA T3010 open data (open.canada.ca).

Runs locally for now; not yet deployed to PythonAnywhere.

## Run it on your own computer
In this folder, with a Python that has Flask (for example, Anaconda base):

1. `python migrate.py` (once: builds charities.sqlite3 from charitydata/; prints "7 charities in the database")
2. `flask run`, then open http://127.0.0.1:5000
3. Click through the pages:
   - **Growth** (home page): charities ranked by gifts in 2022-24 vs 2017-19, each marked growing, stalled or declining
   - **Cost per dollar**: charities ranked by fundraising cost per $1 of gifts in 2024
   - Click any charity's name: its year-by-year gifts and fundraising costs

## What lives where
- `app.py`: the routes (controller)
- `charitydb.py`: the model; every SQL statement lives in `CharityDB` (Pattern: Facade)
- `charities.py`: growth and cost rules; `Ranking` takes a rule (Pattern: Strategy)
- `templates/`: the pages (views)
- `build_data.py`: built charitydata/ from the raw CRA files (about 115 MB, not in the repo); you don't need to run it
- `milestone1.ipynb`: Milestone 1's data layer, three questions and self-checks

Years: 2017-2019 and 2022-2024, because CRA removed the 2020 and 2021 datasets.
