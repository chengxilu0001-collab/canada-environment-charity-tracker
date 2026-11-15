# Canadian Charity Fundraising Tracker
Compares tax-receipted gifts and fundraising costs of 7 Canadian environmental charities, using CRA T3010 open data.
Run: open milestone1.ipynb and choose Restart and Run All (Python 3, no extra packages).
It prints the library size, "All SELF-CHECKs passed", and the answers to three questions.
charities.py reads charitydata/ (one file per charity, named by its CRA registration number).
build_data.py built charitydata/ from the raw CRA files (about 115 MB, not in the repo); you don't need to run it.
Years: 2017–2019 and 2022–2024, because CRA removed the 2020 and 2021 datasets.