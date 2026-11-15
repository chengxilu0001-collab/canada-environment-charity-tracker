import os
import csv

BASE = os.path.dirname(os.path.abspath(__file__))

CHARITIES = {
    "119304954RR0001": "WWF-Canada",
    "119246544RR0001": "Nature Conservancy of Canada",
    "127756716RR0001": "David Suzuki Foundation",
    "118888957RR0001": "Ducks Unlimited Canada",
    "118834704RR0001": "Nature Canada",
    "134748474RR0001": "Ecojustice",
    "106865272RR0001": "CPAWS",
}

YEARS = [2017, 2018, 2019, 2022, 2023, 2024]


def read_year(year):
    path = os.path.join(BASE, "raw", "fin_" + str(year) + ".csv")
    found = {}
    with open(path, encoding="latin-1", newline="") as file:
        reader = csv.reader(file)
        header = next(reader)
        i_bn = header.index("BN")
        i_gifts = header.index("4500")
        i_fund = header.index("5020")
        for parts in reader:
            bn = parts[i_bn]
            if bn in CHARITIES:
                found[bn] = (parts[i_gifts], parts[i_fund])
    return found


def write_files():
    rows = {}
    for bn in CHARITIES:
        rows[bn] = []
    for year in YEARS:
        found = read_year(year)
        for bn in found:
            gifts, fund = found[bn]
            rows[bn].append(str(year) + "," + gifts + "," + fund)
    for bn in CHARITIES:
        path = os.path.join(BASE, "charitydata", bn + ".txt")
        with open(path, "w") as out:
            out.write(CHARITIES[bn] + "\n")
            for row in rows[bn]:
                out.write(row + "\n")
        print(CHARITIES[bn], len(rows[bn]), "years")


if __name__ == "__main__":
    write_files()
